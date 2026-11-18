# Balance Lab Benchmark 001

`python3 bench/benchmark.py --games 80` (raw data: `benchmark-001.json`). Run on 2026-11-18 on an Apple M1, Python 3.15.2, single process, against engine `6cecf127` and Agent Lab `55dc337`. Flip-2 has not been measured.

| Measure | Value |
|---|---|
| Dependency verification and import (git checks, both packages, Agent Lab engine load) | 110 ms per process |
| Plan building, including engine validation of every candidate | smoke-001 (360 games, 4 sets) 0.05 s; baseline characterization (3,000 games) 0.07 s; op-bal-07 (4,320 games, 9 sets) 0.18 s; random search (8,610 games, 41 sets) 0.51 s |
| Store initialization (plan insert) | 0.014 s for 80 runs |
| Per game: Agent Lab only (arbitrage, growth, hybrid, conservative mix) | 0.132 s |
| Per game: with the Balance Lab run instrument | 0.135 s (**+2.6%**) |
| Per game: full executor (claim, run, instrument, SQLite commit) | 0.133 s (**−1.1%**, within noise: harness overhead is negligible) |
| Economy probe (passive game plus economy instrument and news-reader scoring) | 0.04 s |
| SQLite transaction commit (WAL, synchronous=NORMAL) | about 0.004 ms |
| Aggregation and evaluation (80 runs) | 0.15 s; smoke-001 export (360 runs) 1.4 s |
| Peak process memory (RSS) | 37 MiB |
| Storage | 7.1 KB per game in SQLite (smoke-001, all agents and probes), 6.0 KB per game in JSONL; see STORAGE_AND_RETENTION.md |
| Throughput, smoke-001 (14 agents plus probes) | 360 games in 33.8 s, about **640 games per minute** sequentially |

- Cost is dominated by the engine and the agents. Route-planning agents are the slowest at about 0.3 s per game (Agent Lab BENCHMARK_001).
- The executor holds only one engine context per parameter set and streams results to SQLite, so memory does not grow with the number of games.
- Aggregation reads all completed rows of a store in one pass. For stores of several hundred thousand games, aggregate per parameter set, or use `store_daily: false` to keep rows small.
