# Balance Lab Guide (0.1.0)

## 1. Architecture

```
specs/*.json ──validate──► plan (deterministic) ──► SQLite store ──execute (bounded, resumable)──► runs
     │                        │                         │                    │
 registry/parameters.json  pinned engine validates   runs/<exp>/v<ver>/    Agent Lab run_game(agent, seed, ctx,
 registry/seed_sets.json   every candidate config    state[.k-of-n].sqlite   instrument=<privileged, harness only>)
                                                          │
                                         aggregate ─► evaluate (provisional) ─► export / round directory
```

| Module | Role |
|---|---|
| `deps.py` | Pin verification and import of the engine and Agent Lab (`deps.lock.json`). |
| `params.py` | Parameter registry: baselines checked against the engine, ranges, sampling, translation to engine overrides, engine validation. |
| `spec.py` | Experiment spec schema, parameter-set generation, deterministic plan, run IDs, register text lookup. |
| `instrument.py` | Privileged per-run and per-seed economy instrumentation, called by Agent Lab's runner after each day. |
| `store.py` | SQLite store: plan, run states, results, failures, integrity checks, shard merge. |
| `execute.py` | Bounded sequential executor: resume, partitions, retries, graceful SIGINT/SIGTERM. |
| `stats.py` | Descriptive statistics, deterministic bootstrap CIs, paired differences, sign test, HHI. |
| `analysis.py` | Aggregation per parameter set and agent, provisional evaluation, Pareto front. |
| `report.py` | Atomic exports (JSONL, JSON, CSV, Markdown) and immutable round directories. |
| `cli.py` | Command line (§9). |

Engine and agent logic are never re-implemented. Games run only through `im_agent_lab.runner.run_game`.

## 2. Parameter registry (`registry/parameters.json`)

There are 38 parameters, each with: stable ID, engine config path, baseline (checked against the pinned engine by tests), type, unit, valid range, candidate values, sampling distribution, group, constraints and open-parameter references.

| Group | Parameters |
|---|---|
| start | `start.cash` |
| ship | `ship.t1..t4.capacity`, `ship.t2..t4.price`, `ship.t1..t4.value`, `ship.depreciation.rate`/`floor` |
| bank | `bank.interest`, `bank.loan_limit` |
| insurance and accidents | `insurance.premium`, `insurance.compensation`, `insurance.accident_p`, `insurance.loss_rate` |
| house and car | `house.t1..t3.price`, `house.spread` (symmetric ±, at most 0.2), `car.t1..t3.price`, `car.depreciation.rate`/`floor` |
| prices | `price.bound_L`, `price.bound_U`, `price.drift_sd`, `price.drift_bound`, `k.step_sd`, `k.max_dev`, `inventory.u_bound` |
| derived content scales | `supply_chain.weight_scale` (all 45 approved weights; topology and signs unchanged; the allowed weight range widens with it), `news.effect_scale` (all approved direct-effect rates and their tier ranges; targets and directions unchanged) |

- **Not runtime parameters:** content-generation and validation limits such as `direct_rate_range_by_tier`, `min_effects_per_direction_by_tier`, `max_outgoing_edges`, `sanity_threshold` and the dataset-build validator limits. Individual base prices, `base_k`, `base_stock`, effect rates and edge weights are supported by the engine's `content_overrides` but are not enumerated. Use a parameter set's `raw_overrides` for targeted studies.
- **Validation order:** registry type and range checks first, then engine `Config.load` and `Content.load`. Invalid candidates are rejected before scheduling. Random-search draws are recorded in `rejected_sets`, and other designs fail the plan. A candidate identical to an earlier set is recorded as an alias and run once.

## 3. Experiment specifications (`schemas/experiment_spec.schema.json`, version 1.0)

| Field | Meaning |
|---|---|
| `experiment_id`, `version`, `kind` | Identity; `kind` is smoke, characterization, sensitivity, interaction, search, refinement, confirmation or ablation. |
| `question` | `refs` (register IDs; the exact register text is copied into every report) and `text`. |
| `dependencies` | Optional; must equal `deps.lock.json`. |
| `baseline` | `{name, values, raw_overrides}`; empty values mean the engine baseline. |
| `design` | `baseline`, `one_factor` (`parameter` or `group`, plus `values`), `grid` (`factors`), `random` (`parameters`, `n`, `seed`) or `candidates` (`sets`). |
| `agents` | `"all"` (the 14 built-in Agent Lab agents) or `[{name, label, config}]`; labels allow ablations of one strategy. |
| `seeds` | `{set: smoke|exploratory|heldout, count, offset}`. The sets are fixed and disjoint (`registry/seed_sets.json`). |
| `agent_seed_policy`, `repetitions` | Agent seed = SHA-256(label, engine seed, repetition), identical in every parameter set (paired). Repetitions vary only agent seeds. |
| `metrics`, `instrumentation` | Metric families. `run` = per-run instrument; `economy_probe` = one passive game per (set, seed) with the economy instrument; `trace_run_indices` lists runs that get a full trace. |
| `limits` | `max_games` (hard bound; the plan is refused above it), `max_seconds`, Agent Lab action limits. |
| `retry`, `retention`, `completion`, `evaluation`, `comparisons` | Retry bound for harness errors, what to store, required completion rate, threshold overrides, and agent pairs to compare in each set. |

- **Run ID:** `"r-" + SHA-256(engine and Agent Lab commits, both source fingerprints, run kind, resolved engine config fingerprint, agent name, version and full config, engine seed, agent seed)[:24]`. It identifies one game regardless of experiment.
- **Plan ID:** a hash of the spec and the ordered run IDs.
- Identical specs give identical plans. This is tested.

## 4. Methods and templates (`specs/`)

| Template | Method | Investigates |
|---|---|---|
| `smoke-001` | candidates | Lab validation, bounded at 360 games. |
| `baseline-characterization` | baseline | All 14 agents, 200 exploratory seeds. |
| `op-bal-01-copper-steel-bias` | one-factor drift sd | OP-BAL-01 (profit and volume per commodity, `final_ref_price_ratio`). |
| `op-bal-02-profit-per-slot` | one-factor start cash | OP-BAL-02 (`profit_per_slot_by_commodity`). |
| `op-bal-03-late-game-dominance` | baseline | OP-BAL-03 (`buy_volume_share_by_unlock_tier_in_game_tier`). |
| `op-bal-04-supply-chain-strength` | one-factor weight scale | OP-BAL-04 (economy probe direct vs chain moves; agents). |
| `op-bal-05-op-eval-04-day60-valuation` | ablation | OP-BAL-05 / OP-EVAL-04 (Day-60 hold, sell and buy-below-mean policies; `held_value_gain`). |
| `op-bal-06-small-positions` | grid accident × loss | OP-BAL-06 (position caps 1/3 units vs concentrated; loss value, premiums, net worth). |
| `op-bal-07-ship-upgrades` | grid cash × ship price | OP-BAL-07 and investigation A (time to tier, payback, volume before and after, no-upgrade ablation). |
| `a-ship-capacity-x-price`, `b-loan-x-interest`, `c-accident-x-premium`, `d-loss-x-compensation`, `e-volatility-x-inventory` | grid | The six requested interactions (cash × ship price is in op-bal-07). |
| `news-value-effect-scale`, `news-value-noise`, `news-value-staleness` | sensitivity and ablation | Investigation D: news on vs off at several effect strengths, noise levels and observation half-lives. Reader quality is measured separately in the economy probe. |
| `diversity-commodity-country` | baseline | Investigation E. |
| `ablations-strategy-components` | ablation | News, upgrades, insurance and diversification on vs off. |
| `search-001-random` | random | Reproducible search on exploratory seeds. |
| `refinement-template` | candidates | More exploratory seeds (offset 2000). |
| `confirmation-template` | candidates | **Held-out** seeds, only for a fixed shortlist. |

**Seed discipline:** search and sensitivity use the `exploratory` set. Refinement uses more exploratory seeds at another offset. Only a final shortlist is run on the `heldout` set, and reports state the set used. Smoke seeds validate the lab only.

## 5. Metrics

| Level | Metrics (aggregate.json) |
|---|---|
| Final | Net worth: n, mean, median, sd, quantiles p05-p95, min, max, bootstrap 95% CIs for mean and median. Mean components. Completion, failed and incomplete counts. Severe-setback share (net worth below starting cash). Constrained days (no cargo and cash below the cheapest local price). |
| Progression | Median net worth on days 5-60 (privileged daily estimate valued at the open-market mean). Realized-profit share by tier. First upgrade day, median day reaching tiers 2-4, final tier. Upgrade payback days and volume after/before each upgrade. House and car shares. |
| Strategy | Best agent, best/second median ratio, how often the best beats the second on the same seeds, viable-strategy count, experienced/inexperienced ratio (hybrid/local), paired comparisons (spec `comparisons`), and paired differences against the baseline set for every agent. |
| Diversity | Commodity buy-volume shares and effective number (1/HHI), profit per cargo slot by commodity, volume share by unlock tier overall and per game tier, country visits and effective number, route effective number, top-route share. |
| Risk | Max debt, interest, premiums, compensation, accident count, units lost, loss value at purchase cost. |
| Economy (probe) | Upper/lower price-bound saturation, country price dispersion (CV), best spread by tier, mean absolute direct, supply-chain and residual daily moves, inventory ratio and zero-inventory share, final reference-price ratios, and generic news-reader detection rate and direction accuracy against the hidden effects. |

Only compact per-run metrics are stored, about 3.8 KB with the daily trajectory. Full traces are opt-in per run.

## 6. Statistics

- **Pairing:** common engine seeds and identical agent seeds across parameter sets.
- **Paired results:** per-seed differences give n, the distribution, a bootstrap CI of the mean difference and a two-sided exact sign test.
- **Determinism:** bootstrap resampling uses the engine's portable PCG64 with a SHA-256 key, so CIs are identical everywhere.
- **Reporting:** reports state the sample size and say that the results are exploratory unless the experiment is `confirmation` on held-out seeds. Small samples are not claimed as general results.

## 7. Candidate evaluation (`registry/acceptance_provisional.json`)

- BALANCING_PROTOCOL §6 acceptance criteria are not yet defined, so every threshold is **provisional** and can be overridden in `spec.evaluation.thresholds`.
- Each parameter set gets indicator values, provisional pass/fail checks and a Pareto front over configurable objectives: viable strategies, best/second ratio, commodity diversity, severe setbacks, first-upgrade day.
- Nothing is adopted automatically. The output is a trade-off shortlist for human review.

## 8. Information boundaries

- **Agents:** they receive only Agent Lab `Turn` objects, built from the public `PlayerInterface`.
- **Instrumentation:** `instrument.py` is the only module that uses `DiagnosticAccess`, checked by an AST test. It runs inside Agent Lab's runner after each day ends, and its output goes only to the store. A test shows agents see identical observations with and without it.
- **No feedback during a game:** agents are built only from the stored agent name, the spec's agent config and the planned seed, so metrics can't reach a running game. Candidate selection happens between experiments.
- **Oracle agents** (EXPERIMENT_SPEC §2) are not implemented. They must be added to Agent Lab as `category: "oracle"` agents, reported separately, and must never weaken the standard interface. All plans are checked to contain standard agents only.

## 9. CLI

| Command | Purpose |
|---|---|
| `check-deps [--run-suites]` | Verify pins; optionally run the engine, content and Agent Lab suites at the pinned commits. |
| `experiments`, `validate SPEC`, `plan SPEC` | List templates; validate every parameter set through the engine; dry-run counts and run IDs (no simulation, no files). |
| `run SPEC [--max-runs N] [--max-seconds S] [--partition K/N] [--state DIR]` | Execute or resume. Exit code 3 means interrupted. |
| `status SPEC`, `failures SPEC` | Progress, integrity and failure records. |
| `aggregate SPEC`, `compare SPEC`, `export SPEC [--out DIR]` | Statistics; provisional evaluation and Pareto front; all exports. |
| `reproduce SPEC RUN_ID` | Rerun one stored game and compare its record and metrics. |
| `merge SPEC SHARD...` | Merge partition shards; identical runs are skipped and conflicts refused. |
| `round SPEC experiments/round-NNN --hypothesis TEXT [--previous ID]` | Write an immutable round directory (EXPERIMENT_RECORD_FORMAT). |

## 10. Known gaps and follow-ups (not implemented here)

| Gap | Effect | Proposed follow-up |
|---|---|---|
| Agent Lab 0.1.0 registry drops built-ins if anything registers first. | Workaround: `deps.load()` loads the registry first. | Agent Lab fix: `_ensure()` should load built-ins regardless. Reproduction: in a fresh process, `register(X)` and then `names()` returns `['x']`. |
| Agent Lab 0.1.0 tests read `<agent-lab>/vendor/industrial-merchant` and ignore `IM_ENGINE_PATH`. | Workaround: `check-deps --run-suites` creates that checkout from our pinned engine. | Agent Lab: have the tests use `engine_path()`. |
| No delayed-upgrade option in the planner (for example `upgrade_from_day`). | "Early mistakes" in investigation A can only be approximated with `upgrade_payback` and `upgrade_policy=never`. | Agent Lab planner option. |
| No house resale-cycling agent. | OP-HOUSE-06 cannot be probed directly. | Agent Lab strategy. |
| No oracle agents (news oracle, full-information router). | No upper bound on the value of news or information. | Agent Lab oracle category. |
| The generic news reader is weak (about 38% detection, 72% direction accuracy at baseline). | "News reading adds little" says little about the news system itself. | A stronger standard reader in Agent Lab; the news-system value comes from the effect-scale and noise templates. |
