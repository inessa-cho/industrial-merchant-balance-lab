# Flip-2 Operations (Industrial Merchant on the Flip Farm)

Deployed and verified on 2026-11-18. Industrial Merchant runs as an ordinary **secondary-class Flip Farm job**. farm-agent and farm-run own scheduling, the node worker lock, the Primary/Secondary mode, thermal and battery protection, retries and result collection; there is no separate daemon or scheduler. The adapter (`scripts/flip/im_farm_job.py`) only maps a bounded Balance Lab execution onto the farm's `farmjob.py` contract.

## 1. Device and paths

| | |
|---|---|
| Device | Galaxy Z Flip4 `SM-F721N` (`b4q`), SSH host `flip2` (Termux sshd, port 8022), user `u0_a325` |
| OS / runtime | Android 16 (SDK 36), kernel 5.10 aarch64, Termux 0.118.3, Python 3.14.8 (`~/farm/venvs/base/bin/python`, the farm's "python"), git 2.56, SQLite 3.54 |
| CPU available to apps | 4 cores (0-3, `/moderate` cpuset, the farm's normal operating condition, up to 2.0 GHz) |
| Memory / storage | 7.1 GB RAM (about 3.5 GB available), 8 GB swap; about 208 GB free |
| Workspace | `~/im/` (mode 700, separate from `~/farm/`) |
| Bundles | `~/im/bundles/2026-11-18/` (`*.bundle`, `COMMITS`, `SHA256SUMS`) |
| Releases | `~/im/releases/bl-<commit>/`, each a Balance Lab clone with `vendor/industrial-merchant` and `vendor/industrial-merchant-agent-lab` at the pinned commits |
| Active release | `~/im/current` → `~/im/releases/bl-<commit>` (symlink) |
| Experiment stores | `~/im/state/<experiment_id>/v<version>/state.sqlite` (persistent across jobs; authoritative) |
| Logs | farm-run logs `~/farm/logs/jobs/<job>-<time>.log`; job progress `~/farm/jobs/<job>/progress.json`; samplers and benchmarks `~/im/logs/` |

Pinned versions: engine `6cecf127da334d58f899dff865d5860c98337513` (0.3.0, content 1.0.3), Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` (0.1.0), Balance Lab: the active release commit (see `~/im/bundles/2026-11-18/COMMITS`).

## 2. Install or update a release (from the Mac)

```bash
D=~/Development/flip-bundle/im-$(date +%F); mkdir -p $D
```

```bash
for r in industrial-merchant industrial-merchant-agent-lab industrial-merchant-balance-lab; do git -C ~/Development/$r bundle create $D/$r.bundle --all; done
```

```bash
(cd $D && printf 'engine 6cecf127da334d58f899dff865d5860c98337513\nagent_lab 55dc337d7c9519cc33bf4ce57a581a681e560e38\nbalance_lab %s\n' $(git -C ~/Development/industrial-merchant-balance-lab rev-parse HEAD) > COMMITS && shasum -a 256 *.bundle COMMITS > SHA256SUMS)
```

```bash
ssh flip2 'mkdir -p ~/im/bundles/NEW' && scp $D/* flip2:im/bundles/NEW/
```

On Flip-2, with `BL` set to the Balance Lab commit:

```bash
cd ~/im/bundles/NEW && sha256sum -c SHA256SUMS && R=~/im/releases/bl-${BL:0:7} && git clone -q industrial-merchant-balance-lab.bundle $R && cd $R && git checkout -q $BL && scripts/fetch_deps.sh ~/im/bundles/NEW/industrial-merchant.bundle ~/im/bundles/NEW/industrial-merchant-agent-lab.bundle && ln -sfn $R ~/im/current
```

- Switch `~/im/current` only while no Industrial Merchant job is running: check `farm queue ls`. A running job keeps the release it started with, because its path resolves at launch.
- **Rollback:** point `~/im/current` back at the previous `~/im/releases/bl-*` directory. Releases are never modified in place, and stores are independent of releases.
- Everything runs offline after deployment. Bundles carry the full history, so `c76fcfd` and the other commits that tests check out are present.

## 3. Verify (run through farm-run so the worker lock is respected)

```bash
cd ~/im/current/vendor/industrial-merchant && farm-run --name im-verify-portability --worker-lock --retries 0 -- ~/farm/venvs/base/bin/python -m unittest discover -s tests -t tests -p test_portability.py
```

```bash
cd ~/im/current && farm-run --name im-verify-suites --worker-lock --retries 0 -- ~/farm/venvs/base/bin/python -m im_balance_lab check-deps --run-suites
```

```bash
cd ~/im/current && IM_TEST_FARM_OPS=~/farm/ops farm-run --name im-verify-bl --worker-lock --retries 0 -- ~/farm/venvs/base/bin/python -m unittest discover -s tests -t tests
```

Results on 2026-11-18:

| Check | Result |
|---|---|
| Golden seed-0 hash and variate bits | identical to the Mac |
| Engine suite | OK |
| Content checks | 79/79 |
| Agent Lab suite | OK (1 opt-in test skipped) |
| Balance Lab suite (39 tests, incl. 5 adapter tests against the device's own `farmjob.py`) | OK (1 opt-in skipped), 334 s |
| Checkouts | clean, at their pinned commits |

## 4. Submit, monitor, pause, resume, cancel (Mac)

```bash
cd ~/Development/industrial-merchant-balance-lab && scripts/flip/submit.sh specs/<spec>.json <job-name> --workers 2 [--max-runs N] [--max-seconds S] --timeout <s>
```

```bash
~/Development/hugging-face-farm/scripts/farm queue show <job-name>        # events, state, log tail
```

```bash
ssh flip2 'cat ~/farm/jobs/<job-name>/progress.json'                      # heartbeat: units_done/units_total, games/min, battery
```

```bash
~/Development/hugging-face-farm/scripts/farm queue pause <job-name>       # graceful: the current game finishes and commits, exit 143
```

```bash
~/Development/hugging-face-farm/scripts/farm queue resume <job-name>      # relaunches; continues from the SQLite store
```

```bash
~/Development/hugging-face-farm/scripts/farm queue cancel <job-name>
```

| Detail | Behaviour |
|---|---|
| Job settings | Class `secondary` (interruptible), project `industrial-merchant`, node `flip2`, `--cpu-workers` = worker processes (capped by farm-agent at `max_cpu_workers` 4), retries 1 (backoff 60 s), `--min-mem-mb 600`. |
| Duplicate submission | `farm queue submit` refuses an existing job id. Within a job, workers claim games atomically in SQLite, and the farm-run name lock plus the worker lock prevent two instances. |
| Mode switch (Primary) | farm-agent sets the drain flag: the adapter finishes the current game and exits 86 (`drained`); the job resumes automatically in Secondary mode. |
| Thermal | 35 °C battery: farm throttle, and the adapter slows itself (sleeps about one game time per game, 50%, matching Flip-2's duty policy). 40 °C: farm-agent sends SIGTERM; the current game finishes within its 20 s grace and is committed; the farm resumes at 33 °C after 30 min. Two consecutive sensor failures: stop and cooldown. Android thermal protection is untouched. |
| Storage | The adapter stops before a game when free space is below `--min-free-gb` (default 2 GB) and exits 3; the farm records a failure for the operator. |
| Crash or kill -9 | On the next launch the parent resets at most one in-flight game per worker to `planned`; no game is counted twice. |

### 4a. Chained bounded jobs (one experiment, several jobs)

```bash
scripts/flip/run_chain.sh specs/<spec>.json <tag> <max_jobs> runs/<logdir>
```

- **What it does.** It submits `r001-<tag>-<n>` with the approved settings (`--workers 2 --max-seconds 3300 --timeout 4200`) and starts the read-only device sampler. It waits for the farm job to end, then collects and merges it into `runs/<experiment_id>-flip2`. It repeats until the plan is complete, stopping at `max_jobs`.
- **When it stops.** At the first job that is not rc 0, at any merge that is not clean, or at any integrity failure.
- **What it never does.** It doesn't delete anything or change farm configuration.
- **Round-001** used it for all four priority experiments (5 jobs).

## 5. Results: transfer, verify, merge, clean up

| Step | What happens |
|---|---|
| 1. Device job ends (exit 0) | A consistent SQLite snapshot (online backup API) and `im_job_summary.json` (counts, plan id, snapshot sha256, worker stats, dependency fingerprints) are written to `out/`. farm-run promotes them and records `result.json` with sha256 values. |
| 2. Collect | `farm queue collect <job>` copies them to `~/HuggingFaceFarm/results/<job>/` and verifies every sha256. |
| 3. Merge | `python3 scripts/flip/merge_collected.py specs/<spec>.json ~/HuggingFaceFarm/results/<job> [--state runs/<dir>] --export` re-verifies the farm sha256 values, the snapshot sha256, plan id and integrity, opens snapshots read-only, and merges (identical runs skipped, conflicts refused). It regenerates exports on the Mac and prints `device_cleanup_safe`. |
| 4. Incremental | Each bounded job delivers a cumulative snapshot of the device store. Merging several is duplicate-safe. |
| 5. Cleanup | Never automatic. Only when `merge_collected` reports `device_cleanup_safe: true` for the final snapshot: `ssh flip2 'mv ~/im/state/<exp> ~/im/state/.trash-<exp>'`, and delete the trash after the Mac export is archived. The farm's job directories follow the farm's own retention. |
| Device exports | None. No JSONL or CSV is produced on the device, and no traces unless a spec asks for them. |

## 6. Resource policy (existing Flip Farm policy, reused unchanged)

| Item | Value | Source |
|---|---|---|
| Throttle / stop / resume | battery 35 °C (50% duty, cooperative for this job) / 40 °C / 33 °C after ≥ 30 min | `node.json`, `farm_sensors.THERMAL_POLICY` |
| Start conditions | battery ≤ 42 °C, memory free, battery ≥ 30% or charging | farm-agent |
| Session | unlimited, no scheduled cooldown (Flip-2 override) | `node/config/flip2.json` |
| CPU workers | requested ≤ `max_cpu_workers` 4 | farm-agent |
| Worker lock | one job class at a time per node | farm-run `--worker-lock` |

- No policy gap was found for this workload: battery temperature never left `normal` (see §7).
- The SoC (CPU zone) temperature reached about 41 °C under 2 workers. The farm's policy is battery-based, and no cpufreq caps were observed.
- If a future workload heats the SoC more, a SoC-based guard would be a new farm policy decision. It is not added here.

## 7. Measured performance (2026-11-18)

| Measure | Flip-2 | Mac M1 |
|---|---|---|
| Engine-only 60-day game | 0.48 s | 0.03 s |
| Scripted complete game (about 780 actions) | 2.50 s | 0.17 s |
| Agents (1 worker, s per game) | passive 0.51, local 0.58, arbitrage 0.96, news 1.00, trend 1.00, lifestyle 0.99, aggressive 1.03, inventory_optimizer 1.12, growth 1.27, random 1.27, conservative 1.30, diversified 1.81, route_optimizer 3.06, hybrid 4.52 | 0.03-0.29 |
| Economy probe | 0.62 s | 0.04 s |
| Balance Lab instrumentation overhead | +3.2% | +2.6% |
| Executor and SQLite overhead | +0.1% (commit 0.06 ms) | ≈ 0 |
| Dependency verification / plan of 8,610 games | 0.23 s / 7.9 s | 0.11 s / 0.51 s |
| 1 worker vs 2 workers (56 games, 6 agents plus probes) | 37.6 vs 73.5 games/min (**1.96×**), about 1.0 vs 2.0 cores | – |
| Operational smoke (270 games, all 14 agents plus probes, 2 workers) | about 75-78 games/min | 640 games/min |
| Peak memory | 36 MiB per process; about 105-108 MB for a 2-worker job | 37 MiB |
| Storage | 7.7 KB per game (smoke store 2.0 MB for 270 games) | 7.1 KB |
| Temperatures | see §7a | – |

### 7a. Sustained operation

55-minute test (`im-sustain-01`, 2 workers, 14-agent mix): 4,428 games in 3,302 s = **80.5 games/min**. Battery 22.1 → 25.2 °C (plateau), SoC mean 39.7 / max 41.8 °C, thermal `normal` in all 219 samples, no throttling, no cpufreq caps, battery held at 80%. About 1.98 cores, RSS 107-112 MB (flat), about 3.4 GB memory free, store growth about 0.7 MB/min (7.6 KB per game). Graceful pause took 5-6 s, and resume continued to completion with no duplicates. All 4,500 games of the spec are identical to the Mac. Details: `reports/FLIP2_DEPLOYMENT_001.md`.

## 8. Recommended operating configuration

- **2 workers**, bounded jobs of about 55 min: `submit.sh ... --workers 2 --max-seconds 3300 --timeout 4200`. That gives about 80 games/min, about 4,800 games per job.
- Collect and merge between jobs. The next job resumes the same store.
- Prefer fewer, longer jobs: each job's `out/` holds a full cumulative snapshot.
- 3-4 workers and runs longer than an hour are untested. Each needs its own bounded trial and an owner decision.

Rationale: `reports/FLIP2_DEPLOYMENT_001.md` §9.
