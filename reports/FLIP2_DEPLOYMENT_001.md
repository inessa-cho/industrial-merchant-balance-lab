# Flip-2 Deployment 001 (2026-11-18)

**Phase 4: Flip-2 deployment and worker integration.** This covers deployment, bounded operational verification and the round-001 plan. No balancing round was started.

Pinned dependencies (unchanged):

| Component | Version | Commit |
|---|---|---|
| Engine | 0.3.0 (content 1.0.3) | `6cecf127da334d58f899dff865d5860c98337513` |
| Agent Lab | 0.1.0 | `55dc337d7c9519cc33bf4ce57a581a681e560e38` |
| Balance Lab | 0.1.0 | `ab78ffa` plus the Flip-2 integration commits listed in §17 |

Operating details are in [docs/FLIP2_OPERATIONS.md](../docs/FLIP2_OPERATIONS.md).

## 1. Pre-deployment condition

### Device

| Item | Value |
|---|---|
| Model | SM-F721N (`b4q`), SSH `flip2` |
| OS | Android 16 (SDK 36), kernel 5.10.236 aarch64 |
| Runtime | Termux 0.118.3, Python 3.14.8 (farm base venv), git 2.56, SQLite 3.54.1, termux-api present |
| CPU | 4 cores available to apps (`/moderate` cpuset), max 2016 MHz |
| Memory | 7.1 GB (about 3.5 GB available), 8 GB swap |
| Storage | about 208 GB free |
| Battery | 21.1 °C, 79%, AC plugged, not charging (the farm's charge limit) |

### Farm state

- **Services:** farm-monitor, farm-agent, sshd and ssh-agent, all under runit.
- **Scheduler:** Secondary mode, idle, thermal `normal`, 0 sensor failures.
- **Jobs:** Flip-2 had no running or queued jobs. `worker.lock` was free; a stale `worker.json` named a dead PID.
- **Thermal interfaces:**
  - battery from termux-api through farm-monitor `health.json`;
  - SoC from `/sys/class/thermal`;
  - `thermal.json` policy;
  - cpufreq readable;
  - `/proc/stat` denied by SELinux (per-process stat works).
- **Flip-1:** running its own job. Untouched throughout.
- **Previous deployment:** none for Industrial Merchant.

Nothing was upgraded. No Android, Termux, package or Python change was needed.

## 2. Backups

- **Archive:** `~/Backups/hugging-face-farm/2026-11-18-142430/flip2.tgz` on the Mac (2.3 MB). It contains the farm ops, config, state and scheduler files; SHA256SUMS verified.
- **Hash list:** `flip2-predeploy-hashes.txt` holds 28 farm files plus `scheduler.json`, hashed before deployment.
- **Farm untouched:** the hugging-face-farm repository and Flip-2's farm files were not changed by this phase. No scheduler change was needed.

## 3. Versions and paths

| Item | Path or value |
|---|---|
| Workspace | `~/im/` (mode 700), isolated from `~/farm/` |
| Bundles | `~/im/bundles/2026-11-18/` (full-history git bundles, `COMMITS`, `SHA256SUMS`, all verified) |
| Releases | `~/im/releases/bl-<commit>/`, immutable, each with `vendor/` engine and Agent Lab at the pinned commits |
| Active release | `~/im/current` → the release at the final Balance Lab commit |
| Stores | `~/im/state/<experiment>/v<version>/state.sqlite` |
| Copied to the device | Git bundles only. No credentials, keys, tokens or local development files. |
| Network | The worker runs offline. |

## 4. Termux compatibility

- **Portability test:** 4/4 on the device. The golden seed-0 hash and the PCG64 variate bits are identical to the Mac.
- **No platform workarounds** were needed: pure Python, standard library only, SQLite from Python.
- **Two environment details** were handled in the Balance Lab adapter, not in the farm:
  - Farm jobs run without a shell, so `~` is not expanded. `submit.sh` uses absolute paths and the adapter expands `~`.
  - Android denies `/proc/stat`, so the read-only sampler measures CPU per process.

## 5. Test results on Flip-2

| Suite | Result |
|---|---|
| Engine | 106 tests OK (183.5 s, run after the workload) |
| Content validation | 79/79 |
| Agent Lab | 34 tests OK (1 opt-in skipped), via `check-deps --run-suites`; see the note below |
| Balance Lab | 39 tests OK (1 opt-in skipped), 334 s. This includes 5 adapter tests against the device's own `farmjob.py`. |
| Dependency verification | Commits, versions, clean trees, content manifest 1.0.3 and source fingerprints (engine `9e03a269…`, Agent Lab `cad0ccba…`) all identical to the Mac |
| Replay, save and resume | Covered by the engine suite, and in practice by every pause and resume below |

**Agent Lab note.** Running Agent Lab's tests straight from `vendor/industrial-merchant-agent-lab` produces 3 errors. Those tests ignore `IM_ENGINE_PATH` and expect `vendor/industrial-merchant` nested inside Agent Lab. This is the known defect in `docs/KNOWN_ISSUES.md`, not a device problem. The supported route, `check-deps --run-suites`, passes on the device (engine OK, content 79/79, Agent Lab OK, skipped 1). Afterwards a direct run with `IM_ENGINE_PATH` also passed: `Ran 34 tests … OK (skipped=1)`, with the checkout still clean.

## 6. Mac versus Flip-2

| Comparison | Result |
|---|---|
| Plan IDs | Identical on both machines |
| Operational smoke (270 complete games: 14 agents plus probes, two parameter sets) | All 270 result records identical |
| Sustained test (4,500 complete games) | All 4,500 identical to a Mac reference run of the same spec (4,500 games in 442 s) |
| Divergences | None found. No golden values were changed. |

## 7. Single and multi-worker performance

| Measure | Flip-2 | Mac M1 |
|---|---|---|
| Engine-only game | 0.48 s | 0.03 s |
| Scripted complete game | 2.50 s | 0.17 s |
| Economy probe | 0.62 s | – |
| Agent cost per game (1 worker) | from 0.51 s (passive) to 4.52 s (hybrid) | – |
| Instrumentation overhead | +3.2% | – |
| Executor and SQLite overhead | +0.1% (commit 0.063 ms) | – |
| Initialization | dependency load 0.23 s; plan of 8,610 games 7.9 s | – |
| Memory | 36 MiB per process | – |
| 1 worker | 37.6 games/min, about 1.0 core | – |
| 2 workers | 73.5 games/min (1.96×), about 2.0 cores | – |
| Sustained, 2 workers, 14-agent mix | **80.5 games/min** (model predicted 80.6) | – |

## 8. Thermal and battery

| Run | Battery | SoC | Throttling |
|---|---|---|---|
| Benchmark | max 23.8 °C | max 39.9 °C | none |
| Operational smoke | max 25.0 °C | max 39.5 °C | none |
| Sustained, 55 minutes | 22.1 → 25.2 °C, plateau after about 30 minutes | mean 39.7 °C, max 41.8 °C | none |

- **Thermal state:** all 219 sustained samples were `normal`, with no farm throttling and no cpufreq caps.
- **Margin:** the battery stayed 10 °C below the 35 °C throttle threshold.
- **Battery:** held at 80%, AC plugged, not charging, with no drain.
- **Responsiveness:** SSH and farm commands responded throughout.
- **Policy:** the farm's existing battery-based policy was reused unchanged. No gap was found for this load.
- **Possible future gap:** a SoC-temperature guard would be a new farm policy decision. It was not added.

## 9. Recommended configuration

- **Workers:** 2 (`--workers 2`).
  - Near-linear scaling, about 2 of 4 cores, battery about 25 °C.
  - The other 2 cores stay free for the system and other farm work.
- **Job length:** bounded jobs of about 55 minutes (`--max-seconds 3300 --timeout 4200`), resuming the same device store.
- **Between jobs:** `farm queue collect` and `merge_collected.py`.
- **Throughput:** about 80 games/min (about 4,800 games per job) for the full 14-agent mix.
- **Fewer, longer jobs:** each job's `out/` holds a full cumulative snapshot, so short jobs multiply device storage (§15).
- **3-4 workers:** untested. Thermal headroom suggests they may be possible, but that needs its own bounded trial and an owner decision. This is not a recommendation.
- **Not tested:** 24-hour operation.

## 10. Scheduler integration

Industrial Merchant runs as an ordinary secondary-class Flip Farm job. No daemon, scheduler, lock or lease of its own was added.

| Need | Mechanism |
|---|---|
| Start, assign a partition, pass limits | `scripts/flip/submit.sh` → `farm queue submit`, with `--partition K/N`, `--max-runs`, `--max-seconds` and `--cpu-workers` |
| Duplicate prevention | Refused job IDs, the farm-run name lock, the node worker lock, and atomic SQLite claims between workers |
| Heartbeat and monitoring | `farmjob.report()` → `progress.json` (units done/total, games/min, battery, throttle time); `farm queue show` |
| Graceful interrupt | Pause, SIGTERM or drain: the current game finishes and commits, then exit 143 or 86 |
| Resume | Relaunch continues from the store; the parent recovers in-flight games once |
| Completion and failure | Exit 0 with a snapshot and summary; storage guard exit 3; other failures exit 1 and use the farm's retries |
| Result transfer | `farmjob.output()`, then `result.json` sha256, then `farm queue collect` |

Simulation stays in Balance Lab. Scheduling stays in the farm. Adapter tests run against the real `farmjob.py`.

## 11. Smoke test

`im-ops-smoke-01`: 270 games planned (announced before execution), 2 workers.

| Step | Observed |
|---|---|
| Submission and launch | Added at 15:05:27; launched at 15:05:32 as class secondary, `cpu_workers=2`, worker lock held |
| Heartbeat | `progress.json` updated with units done and games/min |
| Pause after more than 100 games | Exit 143: 112 completed, 0 running, every attempt count 1 |
| Resume | Launch #2: the remaining 158 games in 121.7 s, rc 0 |
| Snapshot | `out/state.sqlite` plus `im_job_summary.json`, integrity ok |
| Collect | sha256 verified |
| Merge | 270 added, integrity ok, `device_cleanup_safe` true |
| Determinism | All 270 games identical to the Mac |
| Resources | Battery max 25.0 °C, SoC max 39.5 °C, 1.97 cores, 105 MB RSS, no throttling; store 2.0 MB |

## 12. Interruption and resume

| Case | Result |
|---|---|
| Manual pause in the smoke test | 112 games committed, none duplicated |
| Pause in `im-sustain-02` | Pause latency 5-6 s; store at 4,454 completed and 46 planned, every attempt count 1; relaunched 8 s after resume; finished all 4,500, rc 0 |
| Drain (86), SIGTERM (143), cooperative throttle, storage guard (3) | Exercised by the adapter tests on the device |

## 13. Transfer and merge

| Step | Result |
|---|---|
| Merge job 1 (`im-sustain-01`) | +4,428 games, `device_cleanup_safe` false (work remaining) |
| Merge job 2 (`im-sustain-02`) | +72 games, total 4,500, `device_cleanup_safe` true |
| Re-merge job 1 | +0 (duplicate-safe) |
| Tamper check | A modified snapshot is refused before it is opened (test) |
| Mac exports | Regenerated on the Mac from the merged store |

Merge sources are opened read-only, so their sha256 is unchanged after a merge.

## 14. Sustained test

`im-sustain-01`: 2 workers, `--max-seconds 3300`.

- **Output:** 4,428 games in 3,301.7 s, which is 80.5 games/min.
- **Throughput by 5-minute window:** 674, 484, 324, 354, 131, 130, 514, 664, 624, 191, 338. The variation follows the agent block: hybrid and route are slow.
- **Resources:**
  - about 1.98 cores;
  - RSS 107 → 112 MB, flat after about 15 minutes;
  - about 3.4 GB memory available throughout;
  - about 0.7 MB of storage per minute.
- **Temperatures:** see §8.
- **Graceful stop and resume:** demonstrated with `im-sustain-02` (§12).
- No 24-hour run was attempted.

## 15. Storage

- **Device store:** 7.6-7.7 KB per game, so the 4,500-game store is 33.5 MB. There are no per-game exports or traces on the device.
- **Farm job directories:** each completed job keeps a full cumulative snapshot in `~/farm/jobs/<job>/out/`. Currently: `im-ops-smoke-01` 2.1 MB, `im-sustain-01` 32 MB, `im-sustain-02` 33 MB. These follow the farm's own retention.
- **Cleanup:** after verified transfer, the ops-smoke and sustain stores were moved to `~/im/state/.trash-2026-11-18/` (35 MB, not deleted). The benchmark stores remain.
- **Free space:** 208 GB, so a full round (about 275 MB of stores, plus snapshots) is not a constraint.

## 16. Risks

- **Snapshot multiplication:** each farm job's `out/` holds a cumulative snapshot. Many short jobs multiply storage until farm retention runs.
- **SoC temperature:** reached 41.8 °C at 2 workers and is not covered by the farm's battery-based policy. More workers or a hotter environment may need a SoC guard (a farm policy decision).
- **Untested:** 3-4 workers and runs longer than about 1 hour.
- **Shared node:** Industrial Merchant jobs are secondary class and drain when the node goes Primary, so throughput depends on other farm work.
- **Agent Lab test layout:** the known defect makes direct test runs report false errors; use `check-deps --run-suites`.
- **Missing agents and thresholds:**
  - Deferred agents: delayed upgrade, house-resale cycling, oracle, and a stronger news reader.
  - Acceptance thresholds are undefined, so results stay provisional (`docs/KNOWN_ISSUES.md`).

## 17. Commits

- **Balance Lab** (`ab78ffa..`):
  - `47f4c71` adapter and merge helper (committed with a failing test; fixed in `a4cc758` without rewriting history);
  - `a4cc758`, `326d004`, `2c97f32`, `c8e9ee8`, `507ea01`, `8e430e0`;
  - this report together with `docs/FLIP2_OPERATIONS.md` and `reports/ROUND_001_PLAN_PROPOSAL.md`.
- **Unchanged:** the engine, Agent Lab and hugging-face-farm repositories.

## 18. Round-001 plan

[ROUND_001_PLAN_PROPOSAL.md](ROUND_001_PLAN_PROPOSAL.md) lists four priority experiments:

1. baseline characterization;
2. OP-BAL-07;
3. OP-BAL-06;
4. OP-EVAL-04 / OP-BAL-05.

Together they are 10,040 games, about 2.3 hours and about 77 MB on Flip-2 with 2 workers. All 18 templates are 36,380 games, about 9.1 hours.

The round is **not started**. It waits for owner approval and for the `BL-ACC-01` acceptance thresholds.

## 19. Readiness

Flip-2 is deployed and verified as a bounded, interruptible, deterministic Balance Lab worker, with results identical to the Mac. It is ready for round-001 once the owner approves.
