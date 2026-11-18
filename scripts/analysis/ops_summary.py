#!/usr/bin/env python3
"""Summarize Flip-2 job operations from a run_chain.sh log directory.

    python3 scripts/analysis/ops_summary.py LOGDIR [--out ops.json]

Per job: farm events (launches, pauses, completion), games added by the merge, job seconds, games/min,
device samples (battery, SoC, thermal mode, throttling, cores, RSS, free space, store size) and the
collected result sizes and sha256 values. Read-only.
"""
import argparse, json, re, sys
from pathlib import Path
from statistics import mean

RESULTS = Path.home() / "HuggingFaceFarm/results"


def job_summary(logdir, job):
    merge = json.loads((logdir / f"{job}.merge.json").read_text())
    res = merge["results"][0]
    show = (logdir / f"{job}.show.txt").read_text()
    events = re.findall(r"^\s+(\d\d-\d\d \d\d:\d\d:\d\d) (\S+)(.*)$", show, re.M)
    out = {"job": job, "state_line": show.splitlines()[0], "events": [" ".join(e).strip() for e in events],
           "launches": sum(e[1] == "launch" for e in events), "added": res["added"], "job_seconds": res["job_seconds"],
           "games_per_min": round(res["added"] / res["job_seconds"] * 60, 1) if res["job_seconds"] else None,
           "device_counts_at_snapshot": res["device_counts_at_snapshot"], "mac_counts_after": merge["mac_counts"],
           "integrity": merge["integrity"], "complete": merge["device_cleanup_safe"]}
    rj = RESULTS / job / "result.json"
    if rj.exists():
        r = json.loads(rj.read_text())
        out["collected_files"] = {k: v for k, v in (r.get("files") or {}).items()} if isinstance(r.get("files"), dict) else r.get("files")
    summ = RESULTS / job / "out/im_job_summary.json"
    if not summ.exists():
        summ = RESULTS / job / "im_job_summary.json"
    if summ.exists():
        s = json.loads(summ.read_text())
        out["snapshot"] = {k: s.get("snapshot", {}).get(k) for k in ("sha256", "bytes")} if isinstance(s.get("snapshot"), dict) else s.get("snapshot")
        out["worker_stats"] = s.get("worker_stats")
    sp = logdir / f"samples-{job}.jsonl"
    if sp.exists():
        xs = [json.loads(l) for l in sp.read_text().splitlines() if l.strip()]
        act = [x for x in xs if (x.get("im_processes") or 0) > 0] or xs
        g = lambda k: [x[k] for x in act if x.get(k) is not None]
        out["samples"] = {"n": len(xs), "active_n": len(act),
                          "battery_c": {"min": min(g("battery_c")), "max": max(g("battery_c")), "last": act[-1].get("battery_c")} if g("battery_c") else None,
                          "soc_c": {"mean": round(mean(g("soc_c")), 1), "max": max(g("soc_c"))} if g("soc_c") else None,
                          "thermal_modes": sorted(set(g("thermal_mode"))), "throttling_samples": sum(x.get("throttling") not in (None, "no") for x in act),
                          "battery_pct": sorted(set(g("battery_pct"))), "charging": sorted(set(g("charging"))),
                          "im_cpu_cores_mean": round(mean(g("im_cpu_cores")), 2) if g("im_cpu_cores") else None,
                          "im_rss_mb_max": max(g("im_rss_mb")) if g("im_rss_mb") else None,
                          "mem_avail_mb_min": min(g("mem_avail_mb")) if g("mem_avail_mb") else None,
                          "free_gb_min": min(g("free_gb")) if g("free_gb") else None,
                          "state_bytes_last": act[-1].get("state_bytes"),
                          "cpufreq_capped_samples": sum(any(v[1] < v[2] for v in (x.get("freq_mhz") or {}).values() if len(v) == 3) for x in act)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("logdir")
    ap.add_argument("--out")
    a = ap.parse_args()
    d = Path(a.logdir)
    jobs = sorted({p.name[:-len(".merge.json")] for p in d.glob("*.merge.json")}, key=lambda j: (d / f"{j}.merge.json").stat().st_mtime)
    out = {"jobs": [job_summary(d, j) for j in jobs]}
    tot_g = sum(j["added"] for j in out["jobs"])
    tot_s = sum(j["job_seconds"] or 0 for j in out["jobs"])
    out["total"] = {"jobs": len(jobs), "games": tot_g, "job_seconds": round(tot_s, 1), "games_per_min": round(tot_g / tot_s * 60, 1) if tot_s else None}
    s = json.dumps(out, indent=1, default=str)
    if a.out:
        Path(a.out).write_text(s + "\n")
    print(s)


if __name__ == "__main__":
    sys.exit(main())
