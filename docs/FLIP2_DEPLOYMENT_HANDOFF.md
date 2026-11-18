# Flip-2 Deployment Handoff (historical)

> **Superseded.** Flip-2 was deployed on 2026-11-18 as a Flip Farm job. Use [FLIP2_OPERATIONS.md](FLIP2_OPERATIONS.md) instead. The standalone commands below were the pre-deployment plan.

This is for the separate deployment phase on the Galaxy Z Flip4 ("Flip-2", Termux). Nothing in this document has been run on the device. The existing Flip Farm scheduler and other workloads must not be changed. Concurrency, thermal limits and scheduler integration are decided in that phase.

## 1. Requirements and compatibility

- Termux with Python ≥ 3.9 (tested here on 3.9, 3.11, 3.13 and 3.15), git and sqlite3 (Python's built-in module). No pip packages, compilers, GPU, network or LLM at run time.
- The engine and agents are pure Python. Engine RNG variates use portable math, and Balance Lab bootstrap resampling uses the same PCG64. Results are bit-identical on arm64 and x86_64; the engine's `tests/test_portability.py` is the acceptance check.
- Single-threaded per process. Parallelism comes from separate processes on partitions (`--partition k/n`), each with its own shard store.

## 2. Install, offline from Mac-made bundles

On the Mac:

```bash
cd ~/Development && mkdir -p flip-bundle
```

```bash
git -C industrial-merchant bundle create ~/Development/flip-bundle/engine.bundle --all
```

```bash
git -C industrial-merchant-agent-lab bundle create ~/Development/flip-bundle/agent-lab.bundle --all
```

```bash
git -C industrial-merchant-balance-lab bundle create ~/Development/flip-bundle/balance-lab.bundle --all
```

```bash
scp -r ~/Development/flip-bundle flip2:
```

On Flip-2 (Termux):

```bash
pkg install -y python git
```

```bash
git clone ~/flip-bundle/balance-lab.bundle ~/balance-lab && cd ~/balance-lab && git checkout <balance-lab commit>
```

```bash
scripts/fetch_deps.sh ~/flip-bundle/engine.bundle ~/flip-bundle/agent-lab.bundle
```

```bash
python3 -m im_balance_lab check-deps
```

## 3. Portability validation (before any experiment)

```bash
python3 -m im_balance_lab check-deps --run-suites      # engine suite incl. test_portability (golden hash), 79 content checks, Agent Lab suite
```

```bash
python3 -m unittest discover -s tests -t tests         # Balance Lab's own tests
```

```bash
python3 bench/benchmark.py --games 40 --json bench-flip2.json
```

Then cross-check one experiment against the Mac: run the same bounded spec on both and compare records.

```bash
python3 -m im_balance_lab run specs/smoke-001.json --max-runs 30 --state ~/bl/smoke-portability --quiet
```

```bash
python3 -m im_balance_lab export specs/smoke-001.json --state ~/bl/smoke-portability
```

Copy `~/bl/smoke-portability/export/runs.jsonl` to the Mac and compare it, ignoring `runtime`, with the first 30 runs of the Mac's `runs/smoke-001/v1` store. They must be identical. If they differ, stop: that platform is not reproducible.

## 4. Prepare and execute a bounded test batch

Each `--max-runs` / `--max-seconds` invocation is one bounded job, the unit a Flip Farm job would wrap. For example, two partitions (two processes) of `smoke-001`, 25 games each:

```bash
python3 -m im_balance_lab plan specs/smoke-001.json --show 0     # dry run: confirms 360 games, plan id
```

```bash
python3 -m im_balance_lab run specs/smoke-001.json --state ~/bl/smoke-001 --partition 0/2 --max-runs 25 --quiet
```

```bash
python3 -m im_balance_lab run specs/smoke-001.json --state ~/bl/smoke-001 --partition 1/2 --max-runs 25 --quiet
```

Partition `k/n` writes `~/bl/smoke-001/state.k-of-n.sqlite`. Each process needs its own partition number.

## 5. Interrupt and resume

- `Ctrl-C`, SIGINT or SIGTERM (for example from a scheduler's thermal pause) finishes the current game, commits it and exits with code **3**. A hard kill (SIGKILL or power loss) leaves at most one game `running`, which is reset on the next start.
- To resume, run exactly the same command again. Completed games are never re-run.

```bash
python3 -m im_balance_lab run specs/smoke-001.json --state ~/bl/smoke-001 --partition 0/2 --max-runs 25 --quiet
```

```bash
python3 -m im_balance_lab status specs/smoke-001.json --state ~/bl/smoke-001    # counts the main store; check shards with sqlite3 or after merge
```

```bash
python3 -m im_balance_lab failures specs/smoke-001.json --state ~/bl/smoke-001
```

## 6. Retrieve results on the Mac

On the Mac:

```bash
mkdir -p ~/Development/industrial-merchant-balance-lab/runs/flip2-smoke-001
```

```bash
scp 'flip2:bl/smoke-001/state.*-of-*.sqlite' ~/Development/industrial-merchant-balance-lab/runs/flip2-smoke-001/
```

```bash
cd ~/Development/industrial-merchant-balance-lab && python3 -m im_balance_lab merge specs/smoke-001.json runs/flip2-smoke-001/state.0-of-2.sqlite runs/flip2-smoke-001/state.1-of-2.sqlite --state runs/flip2-smoke-001
```

```bash
python3 -m im_balance_lab status specs/smoke-001.json --state runs/flip2-smoke-001
```

```bash
python3 -m im_balance_lab export specs/smoke-001.json --state runs/flip2-smoke-001
```

- Copy shards only while no process is writing them. A completed `run` closes the database cleanly; for an in-progress shard, interrupt it first.
- `merge` refuses shards from a different plan and runs with conflicting results.

## 7. Storage limits on the device

- Default retention is about 7 KB per game. Keep each shard at or below about 100k games (about 0.7 GB) and use `store_daily: false` for large rounds (docs/STORAGE_AND_RETENTION.md).
- Delete shard files only after a successful merge and a clean `status` on the Mac.

## 8. Scheduler integration (next phase)

- **Job command:** `python3 -m im_balance_lab run <spec> --state <dir> --partition k/n --max-seconds <budget> --quiet`.
- **Exit codes:** 0 means the batch finished (more may remain; check `status`), 3 means interrupted (resume later), anything else means a harness problem (inspect `failures`).
- **No daemon:** each invocation is short-lived and idempotent, so the existing scheduler can start, pause or kill it at any time.
- **Still open:** concurrency (number of partitions on the four little cores), thermal throttling thresholds, and the job wrapper. These are decided in the deployment phase, without modifying Flip Farm here.
- **Throughput:** about 0.12-0.13 s per game on the Mac M1; expect several times slower per little core. Measure with `bench/benchmark.py` on the device first.
