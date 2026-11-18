#!/usr/bin/env python3
"""Game-by-game regression of a new Agent Lab version against an archived store (read-only).

    python3 scripts/analysis/regress_agent_lab.py ARCHIVED_STORE.sqlite [--workers 6] [--out report.json]

Replays every finished run of the archived store with the Agent Lab now pinned in this checkout, using the
stored agent name, stored agent configuration, engine seed, agent seed, parameter set and instrumentation, and
compares the full Agent Lab record and the instrumentation metrics with what was stored. Allowed differences,
reported separately and nothing else:
  * record.agent.config gains new keys at their default values (new configuration keys of the new version);
  * record.agent.agent_lab_version (the version string itself);
  * record.runtime (wall clock).
Any other difference is a regression; the first ones are reported with their field paths.
"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

NEW_KEY_DEFAULTS = {"upgrade_not_before_day": 1, "upgrade_max_tier": 4}
_ST = None


def _init(path):
    global _ST
    from im_balance_lab.store import Store
    _ST = Store(path, readonly=True)


def diff(a, b, p=""):
    if type(a) != type(b):
        return [p or "/"]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{p}/{k}")
            else:
                out += diff(a[k], b[k], f"{p}/{k}")
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [p + "[len]"]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff(x, y, f"{p}[{i}]")
        return out
    return [] if a == b else [p]


def one(run_id):
    from im_balance_lab.deps import load
    from im_balance_lab.execute import compact_metrics
    from im_balance_lab.instrument import RunInstrument, EconomyInstrument
    im, al, _ = load()
    st = _ST
    row = st.run_row(run_id)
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
    allowed = []
    for r in (rec, stored):
        r.pop("runtime", None)
    cfg = rec["agent"]["config"]
    for k, v in NEW_KEY_DEFAULTS.items():
        if k in cfg and k not in stored["agent"]["config"]:
            allowed.append(f"NON-DEFAULT {k}={cfg[k]}" if cfg[k] != v else f"new_config_key_at_default:{k}")
            cfg.pop(k)
    if rec["agent"].get("agent_lab_version") != stored["agent"].get("agent_lab_version"):
        allowed.append("agent_lab_version")
        rec["agent"]["agent_lab_version"] = stored["agent"].get("agent_lab_version")
    d = diff(rec, stored)
    m = diff(compact_metrics(rec, out, row["kind"]), json.loads(row["metrics_json"]))
    return run_id, row["kind"], row["agent_label"], d, m, allowed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("store")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out")
    a = ap.parse_args()
    from im_balance_lab.deps import load
    from im_balance_lab.store import Store
    _, _, meta = load()
    st = Store(a.store, readonly=True)
    ids = [r[0] for r in st.db.execute("select run_id from runs where status in ('completed','incomplete','failed') order by idx")]
    with Pool(a.workers, initializer=_init, initargs=(a.store,)) as pool:
        res = pool.map(one, ids, chunksize=20)
    bad = [r for r in res if r[3] or r[4] or any(x.startswith("NON-DEFAULT") for x in r[5])]
    allowed = {}
    for r in res:
        for x in r[5]:
            allowed[x] = allowed.get(x, 0) + 1
    rep = {"store": str(a.store), "plan_id": st.get_meta("plan_id"), "archived_deps": st.get_meta("deps"),
           "replayed_with": {k: meta[k] for k in ("engine", "agent_lab")}, "runs": len(res),
           "identical_except_allowed": len(res) - len(bad), "regressions": len(bad),
           "allowed_differences": allowed, "by_kind": {k: sum(r[1] == k for r in res) for k in ("agent", "economy_probe")},
           "first_regressions": [{"run_id": r[0], "label": r[2], "record_fields": r[3][:8], "metric_fields": r[4][:8]} for r in bad[:10]]}
    s = json.dumps(rep, indent=1, sort_keys=True, default=str)
    if a.out:
        Path(a.out).write_text(s + "\n")
    print(s)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
