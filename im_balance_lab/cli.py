"""Balance Lab command line (python3 -m im_balance_lab <command>).

  check-deps [--run-suites]             verify pins (commits, versions, clean trees); optionally run both dependency test suites
  experiments                           list experiment specs in specs/
  validate SPEC                         validate a spec and every parameter set through the pinned engine (no simulation)
  plan SPEC [--show N]                  dry run: build the deterministic plan, print counts and run ids (no simulation)
  run SPEC [--max-runs N] [--max-seconds S] [--partition K/N] [--state DIR]   execute or resume (bounded)
  status SPEC [--state DIR]             progress and failure counts
  failures SPEC [--state DIR]           failure records
  aggregate SPEC [--state DIR]          statistics -> <state>/export/aggregate.json
  compare SPEC [--state DIR]            candidate evaluation (provisional thresholds) and Pareto front
  export SPEC [--state DIR] [--out DIR] runs.jsonl, aggregate/evaluation JSON, CSVs, report.md, manifest.json
  reproduce SPEC RUN_ID [--state DIR]   rerun one stored game and compare with its stored record
  merge SPEC SHARD.sqlite... [--state DIR]   merge partition shards into the main store
  round SPEC ROUND_DIR --hypothesis TEXT [--previous ID]   write an immutable experiments/round-NNN directory
"""
import argparse, json, subprocess, sys
from pathlib import Path

from .deps import ROOT, LOCK, load
from .spec import build_plan, load_spec
from .store import Store


def state_dir(spec, override=None):
    return Path(override) if override else ROOT / "runs" / spec["experiment_id"] / f"v{spec['version']}"


def open_store(spec, args, partition=None):
    d = state_dir(spec, getattr(args, "state", None))
    name = f"state.{partition[0]}-of-{partition[1]}.sqlite" if partition else "state.sqlite"
    st = Store(d / name)
    if st.get_meta("plan_id") is None:
        st.init_plan(spec, build_plan(spec))
    return st


def main(argv=None):
    ap = argparse.ArgumentParser(prog="im_balance_lab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check-deps")
    c.add_argument("--run-suites", action="store_true")
    sub.add_parser("experiments")
    for name in ("validate", "plan", "run", "status", "failures", "aggregate", "compare", "export", "reproduce", "merge", "round"):
        p = sub.add_parser(name)
        p.add_argument("spec")
        p.add_argument("--state")
        if name == "plan":
            p.add_argument("--show", type=int, default=5)
        if name == "run":
            p.add_argument("--max-runs", type=int)
            p.add_argument("--max-seconds", type=float)
            p.add_argument("--partition")
            p.add_argument("--quiet", action="store_true")
        if name == "export":
            p.add_argument("--out")
        if name == "reproduce":
            p.add_argument("run_id")
        if name == "merge":
            p.add_argument("shards", nargs="+")
        if name == "round":
            p.add_argument("round_dir")
            p.add_argument("--hypothesis", required=True)
            p.add_argument("--previous", default="none")
    a = ap.parse_args(argv)

    if a.cmd == "check-deps":
        im, al, meta = load()
        print(json.dumps({"ok": True, **meta}, indent=1))
        if a.run_suites:
            e = ROOT / LOCK["engine"]["checkout"]
            l = ROOT / LOCK["agent_lab"]["checkout"]
            # Agent Lab 0.1.0's own tests read <agent-lab>/vendor/industrial-merchant directly (they ignore IM_ENGINE_PATH):
            # give it its own git-ignored checkout of the same pinned commit, from our engine checkout (offline).
            if not (l / "vendor/industrial-merchant/.git").exists():
                subprocess.run([str(l / "scripts/fetch_engine.sh"), str(e)], cwd=l, check=True, capture_output=True)
            res = {"engine_tests": subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "tests"], cwd=e, capture_output=True, text=True),
                   "content_validation": subprocess.run([sys.executable, "-I", "scripts/validate/validate_data.py"], cwd=e, capture_output=True, text=True),
                   "agent_lab_tests": subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "tests"], cwd=l, capture_output=True, text=True,
                                                     env={**__import__("os").environ, "IM_ENGINE_PATH": str(e)})}
            ok = True
            for k, r in res.items():
                tail = (r.stdout + r.stderr).strip().splitlines()[-1:]
                print(f"{k}: exit {r.returncode} {tail}")
                ok &= r.returncode == 0
            return 0 if ok else 1
        return 0
    if a.cmd == "experiments":
        for p in sorted((ROOT / "specs").glob("*.json")):
            s = json.loads(p.read_text())
            print(f"{p.name:44s} {s['experiment_id']:36s} {s['kind']:14s} {','.join(s['question']['refs'])}")
        return 0
    spec = load_spec(a.spec)
    if a.cmd == "validate":
        plan = build_plan(spec)
        print(json.dumps({"valid": True, "experiment_id": spec["experiment_id"], "plan_id": plan["plan_id"],
                          "parameter_sets": [s["name"] for s in plan["parameter_sets"]], "rejected": plan["rejected"],
                          "games": len(plan["runs"]), "max_games": spec["limits"]["max_games"]}, indent=1))
        return 0
    if a.cmd == "plan":
        plan = build_plan(spec)
        kinds = {}
        for r in plan["runs"]:
            kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        print(json.dumps({"dry_run": True, "plan_id": plan["plan_id"], "games": len(plan["runs"]), "by_kind": kinds,
                          "parameter_sets": len(plan["parameter_sets"]), "agents": len(plan["agents"]), "seeds": len(plan["seeds"]),
                          "repetitions": spec.get("repetitions", 1), "rejected_sets": plan["rejected"],
                          "first_runs": plan["runs"][:a.show]}, indent=1))
        return 0
    part = tuple(int(x) for x in a.partition.split("/")) if getattr(a, "partition", None) else None
    st = open_store(spec, a, part)
    if a.cmd == "run":
        from .execute import execute
        prog = None if a.quiet else (lambda row, rec: print(f"{row['idx']:6d} {row['set_name'][:28]:28s} {row['agent_label']:20s} seed {row['engine_seed']:6d} "
                                                             f"{rec['status']:10s} {rec.get('net_worth')}", file=sys.stderr))
        res = execute(st, a.max_runs, a.max_seconds, part, progress=prog)
        print(json.dumps(res, indent=1))
        return 3 if res["interrupted"] else 0
    if a.cmd == "status":
        print(json.dumps({"plan_id": st.get_meta("plan_id"), "counts": st.counts(), "integrity": st.integrity() or "ok"}, indent=1))
        return 0
    if a.cmd == "failures":
        print(json.dumps(st.failures(), indent=1))
        return 0
    if a.cmd == "merge":
        print(json.dumps({s: st.merge_from(s) for s in a.shards}))
        return 0
    from .analysis import aggregate, evaluate
    if a.cmd == "reproduce":
        return reproduce(st, a.run_id)
    agg = aggregate(st)
    ev = evaluate(agg, (spec.get("evaluation") or {}).get("thresholds"))
    if a.cmd == "aggregate":
        from .report import atomic_write
        out = state_dir(spec, a.state) / "export/aggregate.json"
        atomic_write(out, json.dumps(agg, indent=1, sort_keys=True))
        print(out)
    elif a.cmd == "compare":
        print(json.dumps(ev, indent=1))
    elif a.cmd == "export":
        from .report import export
        print(export(st, agg, ev, a.out or state_dir(spec, a.state) / "export"))
    elif a.cmd == "round":
        from .report import write_round
        print(write_round(st, agg, ev, a.round_dir, a.hypothesis, a.previous))
    return 0


def reproduce(st, run_id):
    from .execute import compact_metrics
    from .instrument import RunInstrument, EconomyInstrument
    im, al, _ = load()
    row = st.run_row(run_id)
    if not row or row["status"] not in ("completed", "incomplete", "failed"):
        print(json.dumps({"run_id": run_id, "error": "no finished run with this id"}))
        return 2
    spec = st.get_meta("spec")
    ps = next(p for p in st.parameter_sets() if p["name"] == row["set_name"])
    ctx = al.runner.EngineContext(overrides=ps["overrides"] or None)
    agent = al.registry.create(row["agent_name"], json.loads(row["agent_config_json"]), row["agent_seed"])
    if row["kind"] == "economy_probe":
        from im_agent_lab.utils.news import NewsReader
        public = im.PlayerInterface(im.Game(row["engine_seed"], ctx.config, ctx.content)).public_info()
        instr = EconomyInstrument(public, NewsReader if "news_reader" in spec["metrics"] else None)
    else:
        instr = RunInstrument(store_daily=spec["retention"].get("store_daily", True)) if spec["instrumentation"].get("run", True) else None
    limits = {k: v for k, v in spec["limits"].items() if k.startswith("max_") and k not in ("max_games", "max_seconds")}
    rec = al.runner.run_game(agent, row["engine_seed"], ctx, limits=limits or None, instrument=instr, run_id=run_id)
    rec["agent_label"] = row["agent_label"]
    out = rec.pop("instrumentation")[-1] if "instrumentation" in rec else None
    rec.pop("trace", None)
    rec["balance_lab"] = {"set_name": row["set_name"], "kind": row["kind"], "rep": row["rep"]}
    stored = json.loads(row["record_json"])
    strip = lambda r: {k: v for k, v in r.items() if k != "runtime"}
    same_rec = strip(rec) == strip(stored) if spec["retention"].get("store_records", True) or row["kind"] != "agent" else rec["net_worth"] == stored["net_worth"]
    same_met = compact_metrics(rec, out, row["kind"]) == json.loads(row["metrics_json"])
    print(json.dumps({"run_id": run_id, "identical_record": same_rec, "identical_metrics": same_met, "net_worth": rec["net_worth"]}))
    return 0 if same_rec and same_met else 1


if __name__ == "__main__":
    sys.exit(main())
