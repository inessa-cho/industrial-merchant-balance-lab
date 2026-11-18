#!/usr/bin/env python3
"""Merge Flip Farm job results (collected by `farm queue collect`) into a Mac-side Balance Lab store.

    python3 scripts/flip/merge_collected.py SPEC RESULT_DIR [RESULT_DIR ...] [--state DIR] [--export]

RESULT_DIR is ~/HuggingFaceFarm/results/<job id>/ (farm-verified: result.json sha256 per file).
For each result: re-verify the farm sha256 and the adapter's own snapshot sha256, check SQLite integrity and
the plan id, then merge (duplicate-safe; conflicting results are refused). Prints whether the device-side
store is fully represented on the Mac. It never deletes anything; device cleanup is a separate, manual step.
"""
import argparse, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("results", nargs="+")
    ap.add_argument("--state")
    ap.add_argument("--export", action="store_true")
    a = ap.parse_args()
    from im_balance_lab.cli import open_store, state_dir
    from im_balance_lab.spec import load_spec
    from im_balance_lab.store import Store
    spec = load_spec(a.spec)
    st = open_store(spec, a)
    plan = st.get_meta("plan_id")
    report = []
    for rd in map(Path, a.results):
        res = json.loads((rd / "result.json").read_text())
        out = rd / "out"
        bad = [f["path"] for f in res["files"] if sha(out / f["path"]) != f["sha256"]]
        summ = json.loads((out / "im_job_summary.json").read_text())
        snap = out / summ["snapshot"]["file"]
        problems = bad + ([] if sha(snap) == summ["snapshot"]["sha256"] else ["adapter snapshot sha256 mismatch"])
        if summ["plan_id"] != plan:
            problems.append(f"plan {summ['plan_id']} != {plan}")
        if problems:                      # never open a file that failed verification
            report.append({"result": str(rd), "merged": False, "problems": problems})
            continue
        shard = Store(snap, readonly=True)
        problems += shard.integrity()
        shard_counts = shard.counts()
        shard.close()
        if problems:
            report.append({"result": str(rd), "merged": False, "problems": problems})
            continue
        before = sha(snap)
        added = st.merge_from(snap)
        assert sha(snap) == before, "merge modified the collected snapshot"
        report.append({"result": str(rd), "merged": True, "added": added, "shard_terminal": shard_counts["completed"] + shard_counts["incomplete"] + shard_counts["failed"],
                       "device_counts_at_snapshot": summ["counts"], "job_seconds": summ["seconds"], "workers": summ["workers"]})
    c = st.counts()
    terminal = c["completed"] + c["incomplete"] + c["failed"]
    newest = max((r.get("shard_terminal", 0) for r in report if r.get("merged")), default=0)
    out = {"plan_id": plan, "mac_counts": c, "integrity": st.integrity() or "ok", "results": report,
           "mac_has_every_run_of_newest_snapshot": terminal >= newest,
           "device_cleanup_safe": all(r.get("merged") for r in report) and c["planned"] == 0 and c["running"] == 0 and c["error"] == 0,
           "note": "device cleanup is never automatic; see docs/FLIP2_OPERATIONS.md section 8"}
    if a.export:
        from im_balance_lab.analysis import aggregate, evaluate
        from im_balance_lab.report import export
        agg = aggregate(st)
        out["export"] = str(export(st, agg, evaluate(agg), state_dir(spec, a.state) / "export"))
    print(json.dumps(out, indent=1))
    return 0 if all(r.get("merged") for r in report) else 1


if __name__ == "__main__":
    sys.exit(main())
