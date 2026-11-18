#!/usr/bin/env python3
"""Balance Lab benchmark: plan building, per-game harness overhead, instrumentation and storage cost,
aggregation time, memory and output size. python3 bench/benchmark.py [--games 60] [--json out.json]"""
import argparse, json, os, platform, resource, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from im_balance_lab import deps, spec as S, store as ST, execute as E, analysis as A, BALANCE_LAB_VERSION  # noqa: E402
from im_balance_lab.instrument import RunInstrument, EconomyInstrument  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--games", type=int, default=60)
    ap.add_argument("--json")
    a = ap.parse_args()
    t = time.perf_counter()
    im, al, meta = deps.load()
    res = {"balance_lab_version": BALANCE_LAB_VERSION, "python": platform.python_version(), "machine": platform.machine(),
           "deps_load_and_verify_ms": round((time.perf_counter() - t) * 1e3, 1)}
    for f in ("smoke-001.json", "baseline-characterization.json", "op-bal-07-ship-upgrades.json", "search-001-random.json"):
        t = time.perf_counter()
        p = S.build_plan(S.load_spec(ROOT / "specs" / f))
        res.setdefault("plan_build", {})[f] = {"games": len(p["runs"]), "sets": len(p["parameter_sets"]), "seconds": round(time.perf_counter() - t, 3)}
    ctx = al.runner.EngineContext()
    agents = ["arbitrage", "growth", "hybrid", "conservative"]
    n = a.games // len(agents)

    def raw(instr):
        t0 = time.perf_counter()
        for i in range(n):
            for name in agents:
                al.runner.run_game(al.registry.create(name, seed=i), 500 + i, ctx, instrument=instr() if instr else None)
        return (time.perf_counter() - t0) / (n * len(agents))
    base = raw(None)
    with_instr = raw(lambda: RunInstrument())
    res["per_game_seconds"] = {"agent_lab_only": round(base, 4), "with_run_instrument": round(with_instr, 4),
                               "instrument_overhead_pct": round(100 * (with_instr / base - 1), 1)}
    public = im.PlayerInterface(im.Game(1, ctx.config, ctx.content)).public_info()
    from im_agent_lab.utils.news import NewsReader
    t0 = time.perf_counter()
    for i in range(10):
        al.runner.run_game(al.registry.create("passive"), 600 + i, ctx, instrument=EconomyInstrument(public, NewsReader))
    res["economy_probe_seconds"] = round((time.perf_counter() - t0) / 10, 4)
    with tempfile.TemporaryDirectory() as d:
        sp = S.load_spec({"spec_schema_version": "1.0", "experiment_id": "bench", "version": 1, "kind": "smoke",
                          "question": {"refs": [], "text": "benchmark of the harness"}, "baseline": {"name": "baseline"},
                          "design": {"method": "baseline"}, "agents": agents, "seeds": {"set": "exploratory", "count": n, "offset": 8000}, "limits": {"max_games": 10000},
                          "instrumentation": {"run": True, "economy_probe": False}})
        st = ST.Store(Path(d) / "state.sqlite")
        t0 = time.perf_counter()
        st.init_plan(sp, S.build_plan(sp))
        init = time.perf_counter() - t0
        t0 = time.perf_counter()
        r = E.execute(st)
        ex = time.perf_counter() - t0
        t0 = time.perf_counter()
        agg = A.aggregate(st)
        A.evaluate(agg)
        aggt = time.perf_counter() - t0
        t0 = time.perf_counter()
        for _ in range(200):
            st.counts()
        st.db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        size = sum(f.stat().st_size for f in Path(d).glob("state.sqlite*"))
        games = r["counts"]["completed"]
        res["executor"] = {"games": games, "store_init_s": round(init, 3), "seconds_per_game": round(ex / games, 4),
                           "harness_overhead_vs_instrumented_pct": round(100 * ((ex / games) / with_instr - 1), 1),
                           "aggregate_and_evaluate_s": round(aggt, 3), "sqlite_bytes_per_game": round(size / games)}
        t0 = time.perf_counter()
        for i in range(200):
            st.db.execute("BEGIN IMMEDIATE")
            st.db.execute("UPDATE meta SET value=value WHERE key='plan_id'")
            st.db.execute("COMMIT")
        res["executor"]["sqlite_commit_ms"] = round((time.perf_counter() - t0) / 200 * 1e3, 3)
    res["process_max_rss_mib"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if sys.platform == "darwin" else 1024), 1)
    print(json.dumps(res, indent=1))
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
