# Industrial Merchant — Balance Lab

Monte Carlo experiments for the numerical economic balance of **Industrial Merchant**, a 60-day industrial commodity trading game.

> **Status:** Balance Lab 0.1.0 is implemented: a reproducible experiment framework, the parameter registry, investigation templates for every open balancing item, and a validated smoke experiment (`reports/SMOKE_001.md`). No balancing round has been run. No candidate has been adopted, and no configuration changes without human approval.

## What it does

- **Evidence, not decisions.** It runs Agent Lab agents against the pinned engine under candidate numeric configurations and reports outcome, progression, diversity, risk and economy metrics. Comparisons are paired on shared seeds, with provisional thresholds and a Pareto view. Humans decide; recommended parameters go to `industrial-merchant` by a reviewed change citing a round ID (BALANCING_PROTOCOL §7).
- **No structural changes.** Only approved numeric parameters are varied, through the engine's own override interface, and every candidate is validated by the pinned engine before scheduling.
- **Reproducible.** Dependencies are pinned, seed sets are fixed and disjoint, and plans are deterministic with content-addressed run IDs. A resumed experiment equals an uninterrupted one.

## Pinned dependencies (`deps.lock.json`)

| | Commit | Version |
|---|---|---|
| Engine `industrial-merchant` | `6cecf127da334d58f899dff865d5860c98337513` | 0.3.0, content 1.0.3, RNG `im-rng-1` |
| Agent Lab `industrial-merchant-agent-lab` | `55dc337d7c9519cc33bf4ce57a581a681e560e38` | 0.1.0, record schema 1.0 |

`scripts/fetch_deps.sh` checks both commits out into the git-ignored `vendor/` directory. `im_balance_lab.deps` refuses to run unless:

- both checkouts are at their pinned commits with clean tracked files;
- the reported versions match;
- Agent Lab's own engine pin equals this lab's engine pin.

Neither dependency is copied or modified.

## Quick start

Python 3.9 or newer, git and SQLite (standard library). No pip packages, network, GPU, Docker or Ray.

```bash
scripts/fetch_deps.sh                                  # or: scripts/fetch_deps.sh /path/to/industrial-merchant /path/to/agent-lab
```

```bash
python3 -m im_balance_lab check-deps --run-suites      # verify pins and run the engine (106), content (79) and Agent Lab suites
```

```bash
python3 -m im_balance_lab experiments                  # the investigation templates in specs/
```

```bash
python3 -m im_balance_lab plan specs/smoke-001.json    # dry run: counts and run ids, no simulation
```

```bash
python3 -m im_balance_lab run specs/smoke-001.json --max-runs 100    # bounded; run again to resume
```

```bash
python3 -m im_balance_lab status specs/smoke-001.json
```

```bash
python3 -m im_balance_lab export specs/smoke-001.json  # runs.jsonl, aggregate/evaluation JSON, CSVs, report.md
```

```bash
python3 -m unittest discover -s tests -t tests         # 34 tests (IM_RUN_DEP_SUITES=1 adds the dependency suites)
```

## Documentation

| Document | Contents |
|---|---|
| [docs/GUIDE.md](docs/GUIDE.md) | Architecture, parameter registry, experiment specs, methods, metrics, statistics, evaluation, information boundaries, CLI, known gaps |
| [docs/STORAGE_AND_RETENTION.md](docs/STORAGE_AND_RETENTION.md) | SQLite schema, run states, retention options, storage estimates for 10k, 100k and 1M games |
| [docs/FLIP2_OPERATIONS.md](docs/FLIP2_OPERATIONS.md) | Flip-2 deployment, Flip Farm job integration, operations (deployed 2026-11-18) |
| [reports/FLIP2_DEPLOYMENT_001.md](reports/FLIP2_DEPLOYMENT_001.md) | Deployment verification, performance, recommended configuration |
| [reports/ROUND_001_PLAN_PROPOSAL.md](reports/ROUND_001_PLAN_PROPOSAL.md) | Proposed first balancing round (not started) |
| [docs/FLIP2_DEPLOYMENT_HANDOFF.md](docs/FLIP2_DEPLOYMENT_HANDOFF.md) | Original pre-deployment handoff (superseded by FLIP2_OPERATIONS) |
| [BALANCING_PROTOCOL.md](docs/BALANCING_PROTOCOL.md) | Validation areas and round procedure (approved) |
| [EXPERIMENT_RECORD_FORMAT.md](docs/EXPERIMENT_RECORD_FORMAT.md) | Required round contents (approved). `python3 -m im_balance_lab round` writes them. |
| [ROADMAP.md](docs/ROADMAP.md) | Phases |
| [reports/SMOKE_001.md](reports/SMOKE_001.md), [reports/BENCHMARK_001.md](reports/BENCHMARK_001.md) | Lab validation and performance |

## Open issue: ID collision

`BALANCING_PROTOCOL.md` §6 calls the undefined acceptance criteria **OP-BAL-01**. The engine's open-parameter register uses OP-BAL-01 for the copper/steel directional bias. This lab follows the engine register for every OP-BAL ID. The acceptance criteria are implemented as provisional, configurable thresholds (`registry/acceptance_provisional.json`). Renaming the protocol's item, for example to `OP-ACC-01`, is a spec decision left to the owner.

## License

[MIT](LICENSE). Experiment records and reports in `experiments/` and `reports/` are released under the same terms. The engine and game content are licensed separately in `industrial-merchant` (code MIT; game content and artwork all rights reserved).
