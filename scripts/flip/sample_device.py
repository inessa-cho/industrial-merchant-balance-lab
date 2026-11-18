#!/usr/bin/env python3
"""Read-only device sampler for benchmarks and sustained-operation tests (writes only its own JSONL file).

    python sample_device.py --out samples.jsonl --interval 10 [--state DIR] [--until-file STOP] [--max-seconds S]

Per sample: battery and SoC temperature, charging state and thermal policy mode from the farm's health.json
(written by farm-monitor every 10 s; never re-read from sensors here), total CPU utilisation and per-core
use of Industrial Merchant processes (core-equivalents), cpufreq cur/max (throttling indicator), load average, total RSS of Industrial
Merchant processes, free storage and the experiment store size. CPU use is per Industrial Merchant process
(/proc/<pid>/stat): Android denies apps the system-wide /proc/stat.
"""
import argparse, json, os, shutil, time
from pathlib import Path

HEALTH = Path.home() / "farm" / "state" / "health.json"
THERMAL = Path.home() / "farm" / "state" / "thermal.json"


CLK = os.sysconf("SC_CLK_TCK")


def im_procs():
    """Industrial Merchant processes of this app user: {pid: (cpu_ticks, rss_kb)}. Android denies /proc/stat to
    apps (SELinux), so CPU use is measured per process from /proc/<pid>/stat (utime + stime)."""
    out = {}
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue
        try:
            cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\0", b" ")
            if not (b"im_farm_job.py" in cmd or b"im_balance_lab" in cmd or b"benchmark.py" in cmd):
                continue
            f = open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()
            rss = next((int(l.split()[1]) for l in open(f"/proc/{pid}/status") if l.startswith("VmRSS:")), 0)
            out[pid] = (int(f[11]) + int(f[12]), rss)
        except (OSError, ValueError, IndexError):
            continue
    return out


def read(path):
    try:
        return open(path).read()
    except OSError:
        return None


def freqs():
    out = {}
    base = Path("/sys/devices/system/cpu/cpufreq")
    for pol in sorted(base.glob("policy*")):
        try:
            out[pol.name] = [int((pol / "scaling_cur_freq").read_text()) // 1000, int((pol / "scaling_max_freq").read_text()) // 1000,
                             int((pol / "cpuinfo_max_freq").read_text()) // 1000]
        except OSError:
            pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--interval", type=float, default=10)
    ap.add_argument("--state")
    ap.add_argument("--until-file")
    ap.add_argument("--max-seconds", type=float, default=7200)
    a = ap.parse_args()
    prev, tprev = im_procs(), time.time()
    t0 = time.time()
    with open(a.out, "a") as f:
        while time.time() - t0 < a.max_seconds and not (a.until_file and os.path.exists(a.until_file)):
            time.sleep(a.interval)
            cur, tnow = im_procs(), time.time()
            ticks = sum(c[0] - prev.get(p, (c[0], 0))[0] if p in prev else 0 for p, c in cur.items())
            im_cores = round(ticks / CLK / max(1e-6, tnow - tprev), 3)          # core-equivalents used by IM processes
            prev, tprev = cur, tnow
            try:
                h = json.loads(HEALTH.read_text())
            except (OSError, ValueError):
                h = {}
            try:
                th = json.loads(THERMAL.read_text()).get("mode")
            except (OSError, ValueError):
                th = None
            st = sum(p.stat().st_size for p in Path(a.state).glob("**/*") if p.is_file()) if a.state and Path(a.state).exists() else None
            rec = {"t": round(time.time() - t0, 1), "epoch": int(time.time()), "battery_c": h.get("battery", {}).get("temp_c"),
                   "battery_pct": h.get("battery", {}).get("percentage"), "charging": h.get("battery", {}).get("status"),
                   "plugged": h.get("battery", {}).get("plugged"), "soc_c": h.get("soc", {}).get("temp_c"), "thermal_mode": th,
                   "throttling": h.get("cpu", {}).get("throttling"), "im_cpu_cores": im_cores, "im_processes": len(cur),
                   "freq_mhz": freqs(), "load": (read("/proc/loadavg") or "").split()[:3],
                   "im_rss_mb": round(sum(c[1] for c in cur.values()) / 1024, 1),
                   "free_gb": round(shutil.disk_usage(Path.home()).free / 1e9, 2), "state_bytes": st,
                   "mem_avail_mb": h.get("mem_mb", {}).get("MemAvailable")}
            f.write(json.dumps(rec) + "\n")
            f.flush()


if __name__ == "__main__":
    main()
