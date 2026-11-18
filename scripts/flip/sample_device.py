#!/usr/bin/env python3
"""Read-only device sampler for benchmarks and sustained-operation tests (writes only its own JSONL file).

    python sample_device.py --out samples.jsonl --interval 10 [--state DIR] [--until-file STOP] [--max-seconds S]

Per sample: battery and SoC temperature, charging state and thermal policy mode from the farm's health.json
(written by farm-monitor every 10 s; never re-read from sensors here), total CPU utilisation and per-core
busy share from /proc/stat, cpufreq cur/max (throttling indicator), load average, total RSS of Industrial
Merchant processes, free storage and the experiment store size.
"""
import argparse, json, os, shutil, time
from pathlib import Path

HEALTH = Path.home() / "farm" / "state" / "health.json"
THERMAL = Path.home() / "farm" / "state" / "thermal.json"


def cpu_times():
    out = {}
    for line in open("/proc/stat"):
        if line.startswith("cpu"):
            parts = line.split()
            vals = list(map(int, parts[1:8]))
            out[parts[0]] = (sum(vals), vals[3] + vals[4])     # total, idle+iowait
    return out


def im_rss_mb():
    total = 0
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue
        try:
            cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\0", b" ")
            if b"im_farm_job.py" in cmd or b"im_balance_lab" in cmd:
                for line in open(f"/proc/{pid}/status"):
                    if line.startswith("VmRSS:"):
                        total += int(line.split()[1])
        except OSError:
            continue
    return round(total / 1024, 1)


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
    prev = cpu_times()
    t0 = time.time()
    with open(a.out, "a") as f:
        while time.time() - t0 < a.max_seconds and not (a.until_file and os.path.exists(a.until_file)):
            time.sleep(a.interval)
            cur = cpu_times()
            busy = {k: round(1 - (cur[k][1] - prev[k][1]) / max(1, cur[k][0] - prev[k][0]), 3) for k in cur if k in prev}
            prev = cur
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
                   "throttling": h.get("cpu", {}).get("throttling"), "cpu_busy_total": busy.get("cpu"),
                   "cpu_busy_0_3": [busy.get(f"cpu{i}") for i in range(4)], "freq_mhz": freqs(),
                   "load": open("/proc/loadavg").read().split()[:3], "im_rss_mb": im_rss_mb(),
                   "free_gb": round(shutil.disk_usage(Path.home()).free / 1e9, 2), "state_bytes": st,
                   "mem_avail_mb": h.get("mem_mb", {}).get("MemAvailable")}
            f.write(json.dumps(rec) + "\n")
            f.flush()


if __name__ == "__main__":
    main()
