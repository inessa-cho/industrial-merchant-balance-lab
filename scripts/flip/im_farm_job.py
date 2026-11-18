#!/usr/bin/env python3
"""Industrial Merchant job adapter for the Flip Farm (hugging-face-farm farm-agent / farm-run).

The farm owns scheduling, worker locks, thermal stop/resume, retries and result collection. This adapter
only maps one bounded Balance Lab execution onto the farm's job contract (docs/FLIP2_OPERATIONS.md):

  farm queue submit --class secondary --project industrial-merchant --node flip2 --cpu-workers W \
      --name im-<exp>-<n> --retries 1 --timeout <s> -- \
      python ~/im/current/scripts/flip/im_farm_job.py --spec specs/<exp>.json --state ~/im/state/<exp>/v<ver> \
      --workers W --max-runs N --max-seconds S

Contract (farmjob.py):
  - drain flag (mode switch)      -> finish the current game, stop, exit 86 (farm-run: "drained", resumed later)
  - SIGTERM (thermal stop, cancel, pause) -> the current game finishes and is committed, exit 143
  - thermal throttle (farmjob.throttled()) -> cooperative slow-down: sleep about one game duration per game
  - free storage below --min-free-gb       -> stop before the next game, exit 3 (operator action needed)
  - progress.json after every game (heartbeat): units_done / units_total, games/min, battery temperature
  - success -> consistent SQLite snapshot of the store + manifest (sha256) in FARM_OUTPUT_DIR; farm-run promotes
    it to out/ and `farm queue collect` copies and sha256-verifies it on the Mac; Balance Lab `merge` is
    duplicate-safe, so successive bounded jobs can each deliver a cumulative snapshot.
Several workers (--workers) share one device-side store; SQLite claims prevent duplicate execution. Crash
recovery runs once in the parent before workers start. Nothing here changes farm code or policies.
"""
import argparse, json, math, os, shutil, signal, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
FARM_OPS = Path(os.environ.get("FARM_OPS_DIR", Path.home() / "farm" / "ops"))
HEALTH = Path(os.environ.get("IM_FARM_HEALTH", Path.home() / "farm" / "state" / "health.json"))
EXIT_DRAINED, EXIT_STOPPED, EXIT_STORAGE, EXIT_DEPS = 86, 143, 3, 2

if (FARM_OPS / "farmjob.py").exists():
    sys.path.insert(0, str(FARM_OPS))
import farmjob  # noqa: E402  (the farm's own helper; tests point FARM_OPS_DIR at the hugging-face-farm checkout)

if os.environ.get("IM_FARM_THERMAL"):          # tests only: read a fake thermal.json (the farm path is fixed in farmjob)
    farmjob.THERMAL = os.environ["IM_FARM_THERMAL"]


def battery_c():
    try:
        h = json.loads(HEALTH.read_text())
        return h.get("battery", {}).get("temp_c")
    except (OSError, ValueError):
        return None


def free_gb(path):
    return shutil.disk_usage(path).free / 1e9


def store_path(state, partition):
    return Path(state) / (f"state.{partition[0]}-of-{partition[1]}.sqlite" if partition else "state.sqlite")


def open_store(args):
    from im_balance_lab import spec as S
    from im_balance_lab.store import Store
    sp = S.load_spec(ROOT / args.spec)
    st = Store(store_path(args.state, args.partition))
    if st.get_meta("plan_id") is None:
        st.init_plan(sp, S.build_plan(sp))
    return sp, st


def terminal(st, partition):
    q = "SELECT idx FROM runs WHERE status IN ('completed','incomplete','failed')"
    rows = [r[0] for r in st.db.execute(q)]
    return sum(1 for i in rows if not partition or i % partition[1] == partition[0])


def planned_total(st, partition):
    rows = [r[0] for r in st.db.execute("SELECT idx FROM runs")]
    return sum(1 for i in rows if not partition or i % partition[1] == partition[0])


def worker(args):
    """One worker process: execute games until done, budget, drain, stop or storage limit."""
    from im_balance_lab.execute import execute, _STOP
    sp, st = open_store(args)
    stopping = lambda: _STOP["flag"] or farmjob.stop_requested()
    total = planned_total(st, args.partition)
    target = args.budget_target
    state = {"last": 1.0, "t": time.time(), "done": 0, "t0": time.time(), "throttle_s": 0.0}

    def before_game():
        if farmjob.drain_requested():
            return "drain"
        if free_gb(args.state) < args.min_free_gb:
            return "storage_low"
        if target is not None and terminal(st, args.partition) >= target:
            return "budget"
        if farmjob.throttled():
            pause = state["last"] * args.throttle_factor
            farmjob.report(phase="throttled", throttle_sleep_s=round(pause, 2))
            end = time.time() + pause
            while time.time() < end and not stopping():
                time.sleep(min(0.25, end - time.time()))
            state["throttle_s"] += pause
        state["t"] = time.time()
        return None

    def progress(row, rec):
        now = time.time()
        state["last"] = max(0.05, now - state["t"])
        state["done"] += 1
        farmjob.report(phase="running", project="industrial-merchant", experiment=sp["experiment_id"],
                       unit=f"{row['set_name']}/{row['agent_label']}/{row['engine_seed']}",
                       units_done=terminal(st, args.partition), units_total=total,
                       worker=args.worker_index, worker_games=state["done"],
                       worker_games_per_min=round(60 * state["done"] / max(1e-6, now - state["t0"]), 2),
                       battery_c=battery_c(), throttle_sleep_total_s=round(state["throttle_s"], 1))
    res = execute(st, max_runs=None, max_seconds=args.max_seconds, partition=args.partition, progress=progress,
                  before_game=before_game, recover=False)
    st.close()
    wdir = Path(args.state) / "workers"
    wdir.mkdir(exist_ok=True)
    (wdir / f"worker-{args.worker_index}.json").write_text(json.dumps({
        "worker": args.worker_index, "pid": os.getpid(), "games": state["done"], "seconds": round(time.time() - state["t0"], 2),
        "throttle_sleep_s": round(state["throttle_s"], 2), "stop_reason": res["stop_reason"], "interrupted": res["interrupted"],
        "harness_errors": res["harness_errors"], "ended": int(time.time())}))
    if res["stop_reason"] == "drain":
        return EXIT_DRAINED
    if res["interrupted"]:
        return EXIT_STOPPED
    if res["stop_reason"] == "storage_low":
        print(f"stopping: free storage below {args.min_free_gb} GB", file=sys.stderr)
        return EXIT_STORAGE
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True, help="spec path relative to the Balance Lab checkout")
    ap.add_argument("--state", required=True, help="device-side experiment directory (persistent across jobs)")
    ap.add_argument("--workers", type=int, default=None, help="worker processes (default: FARM_CPU_WORKERS capped at 1)")
    ap.add_argument("--max-runs", type=int, help="games to finish in this job (all workers together)")
    ap.add_argument("--max-seconds", type=float, help="wall-time budget per worker")
    ap.add_argument("--partition", help="K/N device partition of the plan")
    ap.add_argument("--min-free-gb", type=float, default=2.0)
    ap.add_argument("--throttle-factor", type=float, default=1.0, help="sleep factor x last game time while throttled")
    ap.add_argument("--no-snapshot", action="store_true")
    ap.add_argument("--child", type=int, default=None, help=argparse.SUPPRESS)
    ap.add_argument("--budget-target", type=int, default=None, help=argparse.SUPPRESS)
    args = ap.parse_args()
    args.state = os.path.expanduser(args.state)          # farm-agent passes arguments without a shell
    args.spec = os.path.expanduser(args.spec)
    args.partition = tuple(int(x) for x in args.partition.split("/")) if args.partition else None
    Path(args.state).mkdir(parents=True, exist_ok=True)
    if args.child is not None:
        args.worker_index = args.child
        sys.exit(worker(args))

    farmjob.report(phase="starting", project="industrial-merchant")
    try:
        from im_balance_lab import deps
        im, al, meta = deps.load()
    except Exception as e:
        print(f"dependency verification failed: {e}", file=sys.stderr)
        sys.exit(EXIT_DEPS)
    sp, st = open_store(args)
    recovered = st.recover()                      # once, before any worker runs
    start_done = terminal(st, args.partition)
    total = planned_total(st, args.partition)
    farmjob.report(phase="running", project="industrial-merchant", experiment=sp["experiment_id"], units_done=start_done,
                   units_total=total, recovered_running=recovered, plan_id=st.get_meta("plan_id"))
    budget_target = start_done + args.max_runs if args.max_runs is not None else None
    workers = args.workers or 1
    workers = max(1, min(workers, int(os.environ.get("FARM_CPU_WORKERS", workers))))
    t0 = time.time()
    st.close()
    base = [sys.executable, str(Path(__file__).resolve()), "--spec", args.spec, "--state", args.state,
            "--min-free-gb", str(args.min_free_gb), "--throttle-factor", str(args.throttle_factor)]
    if args.max_seconds:
        base += ["--max-seconds", str(args.max_seconds)]
    if args.partition:
        base += ["--partition", f"{args.partition[0]}/{args.partition[1]}"]
    if budget_target is not None:
        base += ["--budget-target", str(budget_target)]
    procs = [subprocess.Popen(base + ["--child", str(i)]) for i in range(workers)]

    def forward(sig, frame):
        for p in procs:
            if p.poll() is None:
                p.send_signal(signal.SIGTERM)
    signal.signal(signal.SIGTERM, forward)
    signal.signal(signal.SIGINT, forward)
    codes = [p.wait() for p in procs]
    wstats = []
    for i in range(workers):
        f = Path(args.state) / "workers" / f"worker-{i}.json"
        try:
            w = json.loads(f.read_text())
            if w.get("pid") == procs[i].pid:
                wstats.append(w)
        except (OSError, ValueError):
            pass
    _, st = open_store(args)
    done = terminal(st, args.partition)
    summary = {"experiment_id": sp["experiment_id"], "plan_id": st.get_meta("plan_id"), "workers": workers, "worker_exit_codes": codes,
               "games_this_job": done - start_done, "terminal_runs": done, "planned_runs": total, "counts": st.counts(),
               "seconds": round(time.time() - t0, 1), "deps": meta, "partition": args.partition, "worker_stats": wstats}
    if any(c == EXIT_STOPPED or c < 0 for c in codes):
        farmjob.report(phase="stopped", units_done=done)
        sys.exit(EXIT_STOPPED)
    if any(c == EXIT_DRAINED for c in codes):
        farmjob.report(phase="drained", units_done=done)
        sys.exit(EXIT_DRAINED)
    if any(c == EXIT_STORAGE for c in codes):
        sys.exit(EXIT_STORAGE)
    if any(c != 0 for c in codes):
        print(f"worker failure: exit codes {codes}", file=sys.stderr)
        sys.exit(1)
    if not args.no_snapshot:
        name = store_path(args.state, args.partition).name
        snap = st.snapshot(farmjob.output(name))
        summary["snapshot"] = {k: snap[k] for k in ("sha256", "bytes", "plan_id", "counts")} | {"file": name}
        problems = st.integrity()
        summary["integrity"] = problems or "ok"
        if problems:
            print(f"integrity problems: {problems}", file=sys.stderr)
            sys.exit(1)
    with open(farmjob.output("im_job_summary.json"), "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
    farmjob.report(phase="completed", units_done=done, units_total=total, games_this_job=done - start_done)
    print(json.dumps({k: summary[k] for k in ("games_this_job", "terminal_runs", "planned_runs", "seconds", "workers")}))


if __name__ == "__main__":
    main()
