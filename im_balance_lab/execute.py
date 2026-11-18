"""Resumable, bounded, sequential execution of a stored plan.

    execute(store, max_runs=..., max_seconds=..., partition=(k, n))

- Idempotent: only 'planned' runs (and 'error' runs below retry.max_attempts) are executed; completed work is
  never redone. Claiming is a transaction, so two processes on one store never run the same game twice.
- Graceful interruption: SIGINT/SIGTERM set a flag; the current game finishes and is committed, then execution
  stops with ``interrupted=True``. A hard kill leaves at most one row 'running', which recover() resets.
- Partitions: run i belongs to partition (i mod n); separate processes can use separate shard stores and merge.
- Several workers may share one store (claims are atomic), but only with recover=False: crash recovery resets
  'running' rows and must run once, before any worker starts (scripts/flip/im_farm_job.py does this).
- Failure classes: Agent Lab 'failed' (agent exception) and 'incomplete' (action budget) are terminal results;
  harness exceptions become 'error' and are retried up to the limit.
No game save files are written (Agent Lab attaches no RunSave).
"""
import json, signal, time, traceback

from .deps import load
from .instrument import EconomyInstrument, RunInstrument

_STOP = {"flag": False}


def _handler(signum, frame):
    _STOP["flag"] = True


def compact_metrics(record, instr_out, kind):
    """Small per-run metrics derived from the Agent Lab record and the instrumentation (stored next to it)."""
    if kind == "economy_probe":
        return {"economy": instr_out}
    if record["status"] != "completed":
        return {"status": record["status"]}
    return {"run": instr_out}


def execute(store, max_runs=None, max_seconds=None, partition=None, progress=None, fail_hook=None, before_game=None, recover=True):
    im, al, meta = load()
    spec = store.get_meta("spec")
    limits = {k: v for k, v in spec["limits"].items() if k.startswith("max_") and k not in ("max_games", "max_seconds")}
    max_attempts = spec["retry"]["max_attempts"]
    max_seconds = max_seconds or spec["limits"].get("max_seconds")
    sets = {ps["name"]: ps for ps in store.parameter_sets()}
    trace_idx = set(spec["instrumentation"].get("trace_run_indices", []))
    ctxs = {}
    recovered = store.recover() if recover else 0     # recover=False for workers sharing a store (the parent recovers once)
    _STOP["flag"] = False
    old = {s: signal.signal(s, _handler) for s in (signal.SIGINT, signal.SIGTERM)}
    done, errors, t0 = 0, 0, time.perf_counter()
    stop_reason = None
    try:
        for run_id in store.next_runs(max_attempts, partition):
            if _STOP["flag"] or (max_runs is not None and done >= max_runs) or (max_seconds and time.perf_counter() - t0 >= max_seconds):
                break
            if before_game:                     # host policy hook (e.g. Flip Farm drain / throttle / storage); may sleep
                stop_reason = before_game()
                if stop_reason or _STOP["flag"]:
                    break
            if not store.claim(run_id):
                continue
            row = store.run_row(run_id)
            started = time.perf_counter()
            try:
                if fail_hook:
                    fail_hook(row)
                ps = sets[row["set_name"]]
                ctx = ctxs.get(ps["name"])
                if ctx is None:
                    ctx = ctxs[ps["name"]] = al.runner.EngineContext(overrides=ps["overrides"] or None)
                    if ctx.config.fingerprint != ps["config_fingerprint"]:
                        raise RuntimeError(f"config fingerprint changed for {ps['name']}")
                agent = al.registry.create(row["agent_name"], json.loads(row["agent_config_json"]), row["agent_seed"])
                if row["kind"] == "economy_probe":
                    from im_agent_lab.utils.news import NewsReader
                    public = im.PlayerInterface(im.Game(row["engine_seed"], ctx.config, ctx.content)).public_info()
                    instr = EconomyInstrument(public, NewsReader if "news_reader" in spec["metrics"] else None)
                else:
                    instr = RunInstrument(store_daily=spec["retention"].get("store_daily", True)) if spec["instrumentation"].get("run", True) else None
                rec = al.runner.run_game(agent, row["engine_seed"], ctx, limits=limits or None, trace=row["idx"] in trace_idx,
                                         instrument=instr, run_id=run_id)
                rec["agent_label"] = row["agent_label"]
                out = None
                if "instrumentation" in rec:
                    out = rec.pop("instrumentation")[-1]
                if "trace" in rec and not spec["retention"].get("keep_traces"):
                    rec.pop("trace")
                rec["balance_lab"] = {"set_name": row["set_name"], "kind": row["kind"], "rep": row["rep"]}
                metrics = compact_metrics(rec, out, row["kind"])
                if not spec["retention"].get("store_records", True) and row["kind"] == "agent":
                    rec = {k: rec[k] for k in ("run_id", "status", "termination_reason", "net_worth", "components", "error")}
                store.finish(run_id, rec["status"], rec, metrics, time.perf_counter() - started)
                done += 1
                if progress:
                    progress(row, rec)
            except Exception as e:
                errors += 1
                store.error(run_id, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=5)}")
    finally:
        for s, h in old.items():
            signal.signal(s, h)
    return {"executed": done, "harness_errors": errors, "recovered_running": recovered, "interrupted": _STOP["flag"], "stop_reason": stop_reason,
            "seconds": round(time.perf_counter() - t0, 3), "counts": store.counts()}
