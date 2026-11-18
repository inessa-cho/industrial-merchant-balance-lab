#!/usr/bin/env python3
"""Compare two stores of the same plan run by run (determinism check, e.g. Flip-2 vs Mac). Read-only.

    python3 scripts/analysis/compare_stores.py A.sqlite B.sqlite

Compares plan id, run ids, status, net worth, the Agent Lab record (minus wall-clock runtime) and the
instrumentation metrics for every run. Prints the first divergence, if any; exit 0 only if all identical.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from im_balance_lab.store import Store  # noqa: E402


def rows(path):
    st = Store(path, readonly=True)
    out = {}
    for r in st.db.execute("select run_id, status, net_worth, record_json, metrics_json from runs order by idx"):
        rec = json.loads(r[3]) if r[3] else None
        if rec:
            rec.pop("runtime", None)
        out[r[0]] = (r[1], r[2], rec, json.loads(r[4]) if r[4] else None)
    return st.get_meta("plan_id"), out


def main():
    pa, a = rows(sys.argv[1])
    pb, b = rows(sys.argv[2])
    res = {"plan_a": pa, "plan_b": pb, "runs_a": len(a), "runs_b": len(b), "identical": 0, "first_divergence": None}
    if pa != pb or set(a) != set(b):
        res["first_divergence"] = "plan or run-id sets differ"
    else:
        for rid in a:
            if a[rid] == b[rid]:
                res["identical"] += 1
            elif res["first_divergence"] is None:
                fields = [n for n, x, y in zip(("status", "net_worth", "record", "metrics"), a[rid], b[rid]) if x != y]
                res["first_divergence"] = {"run_id": rid, "fields": fields}
    res["all_identical"] = res["identical"] == len(a) and res["first_divergence"] is None
    print(json.dumps(res, indent=1))
    return 0 if res["all_identical"] else 1


if __name__ == "__main__":
    sys.exit(main())
