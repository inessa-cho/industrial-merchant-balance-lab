# Storage and Retention (store schema 1)

## 1. Layout

```
runs/<experiment_id>/v<version>/          git-ignored working state
  state.sqlite                             authoritative store (WAL mode; -wal/-shm files are transient)
  state.<k>-of-<n>.sqlite                  partition shards (Flip-2 workers), merged into state.sqlite
  export/                                  regenerated on demand by `export`; safe to delete
    runs.jsonl manifest.json aggregate.json evaluation.json failures.json agents.csv sets.csv report.md
experiments/round-NNN/                     committed, immutable round records (EXPERIMENT_RECORD_FORMAT)
reports/<experiment>/                      committed summaries of non-round experiments (e.g. smoke-001)
```

## 2. SQLite schema

| Table | Contents |
|---|---|
| `meta` | `store_schema_version`, `plan_id`, the full `spec`, `deps` (commits, versions, fingerprints), `seeds`, `agents`, `rejected_sets`, `created` |
| `parameter_sets` | name, order, registry values and raw overrides, resolved engine overrides, engine config fingerprint |
| `runs` | `run_id` (primary key), `idx` (unique plan order), kind (`agent` / `economy_probe`), set, agent label, name and config, engine and agent seeds, repetition, `status`, `attempts`, `last_error`, timestamps, runtime, net worth, `record_json` (the Agent Lab record), `metrics_json` (the instrumentation); indexed on (set, agent) and on status |
| `failures` | one row per failed attempt: run, attempt, time, kind (`agent_failure` / `harness_error`), error |

| Status | Meaning | Retried |
|---|---|---|
| `planned` | not yet run | – |
| `running` | claimed by a process; reset to `planned` on reopen if that process died | – |
| `completed` | Day 60 ended; net worth present | no |
| `incomplete` | Agent Lab action budget exhausted; no net worth | no (deterministic) |
| `failed` | agent raised an exception; no net worth | no (deterministic) |
| `error` | harness exception (I/O, interruption inside a game, bug) | up to `retry.max_attempts`, then kept as `error` |

- Every change is one `BEGIN IMMEDIATE` transaction. A run is claimed atomically, so two processes never run the same game.
- A completed run can't be completed again, which is checked inside the transaction.
- `status` runs `PRAGMA integrity_check` plus consistency checks: completed runs have a record and a net worth, and other outcomes have no net worth.
- Exports are written atomically (temporary file, fsync, rename).

## 3. Retention policy

| Item | Default | Option |
|---|---|---|
| Agent Lab run record (about 2.2 KB) | stored | `retention.store_records: false` keeps a minimal stub (about 0.2 KB) |
| Instrumentation metrics with the daily trajectory (about 3.8 KB) | stored | `retention.store_daily: false` gives about 2.1 KB |
| Economy probe (about 2.6 KB per set and seed) | on | `instrumentation.economy_probe: false` |
| Full per-day traces | **off** | `instrumentation.trace_run_indices: [...]` with `retention.keep_traces: true`, for chosen runs only (40-120 KB each) |
| Engine save files | never written | – |
| `export/` | regenerated | delete freely; `export` rebuilds it byte-for-byte (apart from timestamps) |
| Shards | kept until merged | after `merge` and a clean `status`, the shard files may be deleted |

- Round directories commit summaries: params, manifest, summary, report, and the `results/` export.
- For large rounds, commit `results/` without `runs.jsonl` and archive the SQLite store outside git, recording its SHA-256 in the round README.
- Storage growth is bounded by `limits.max_games`, which is enforced at plan time.

## 4. Storage estimates

The basis is measured smoke-001 data (360 games, all 14 agents plus economy probes, about 1 probe per 14 agent games): **7.1 KB per game** in SQLite (records, metrics, indexes and page overhead) and **6.0 KB per game** in a JSONL export. The rest of an export (aggregate JSON about 150 KB for 4 sets × 14 agents, manifest about 5 KB, CSVs about 10 KB, report about 15 KB) grows with sets × agents, not with games.

| Games | SQLite, default retention | + JSONL export | SQLite, `store_daily: false` | SQLite, minimal records, no daily |
|---|---|---|---|---|
| 10,000 | 71 MB | +60 MB = 131 MB | about 53 MB | about 31 MB |
| 100,000 | 0.71 GB | +0.60 GB = 1.3 GB | about 0.53 GB | about 0.31 GB |
| 1,000,000 | 7.1 GB | +6.0 GB = 13 GB | about 5.3 GB | about 3.1 GB |

- Add 0.2 to 1 MB per experiment for aggregates and manifests, and a transient WAL of a few MB.
- The compressed estimate is not implemented: zlib reaches about 42% of the record size, so compressing stored JSON would cut these figures by roughly half.
- **Recommendations:**
  - Up to 100k games: default retention.
  - Above that: `store_daily: false`, no JSONL export (aggregate from SQLite), and shard files of 100k games or fewer each (about 0.5-0.7 GB) on Flip-2.
