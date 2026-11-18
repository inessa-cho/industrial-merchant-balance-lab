# Smoke Experiment smoke-001 (lab validation)

| | |
|---|---|
| Date | 2026-11-18 |
| Spec | `specs/smoke-001.json` v1, plan `p-b746ceca5cdfa354936d6bb7` |
| Balance Lab | 0.1.0, final export at commit `6ad47d4` |
| Engine | `6cecf127` (0.3.0, content 1.0.3) |
| Agent Lab | `55dc337` (0.1.0) |
| Hard bound | **360 games**, declared in `limits.max_games` and enforced by the planner: 4 parameter sets × 6 smoke seeds (1-6) × (14 agents + 1 economy probe) |
| Data | `reports/smoke-001/` (aggregate, evaluation, manifest, CSVs, report). `runs.jsonl` (2.1 MB) is not committed; `export` regenerates it from the store. |

**Purpose:** validate Balance Lab itself. This is **not** a balancing round, so it has no round number. Six seeds are far too few for conclusions, and no candidate is adopted.

## Parameter sets

| Set | Values |
|---|---|
| baseline | engine 0.3.0 defaults |
| ship_prices_x2 | tiers 2-4 price and value doubled (18,000 / 52,000 / 140,000) |
| start_cash_2500 | starting cash 2,500 |
| risky_transport | accident probability 0.12, loss rate 0.40 |

## What was demonstrated

| Capability | Evidence |
|---|---|
| Bounded, resumable execution | Pass 1 used `--max-runs 150`. Pass 2 was interrupted with SIGINT after 58 games: exit code 3, 0 runs left `running`. Pass 3 resumed with the remaining 152. 360/360 completed, each run attempted once. |
| Reproducibility | A fresh uninterrupted run of the same spec gave identical results for all 360 games (records excluding runtime, plus metrics). `reproduce` on 5 sampled runs (probe, random, arbitrage, inventory optimizer, trend) was identical. |
| Correct parameter application | `start_cash_2500`: passive ends at 4,780, against 7,280 at baseline (−2,500 on all 6 seeds). `risky_transport`: 21.3 accidents per game against 9.0. |
| Candidate isolation | In `ship_prices_x2`, every agent that never upgrades (arbitrage, conservative, diversified, inventory optimizer, lifestyle, local, news, passive, route, trend) is identical to baseline on every seed (paired difference 0, 0–0). Only the three upgrading agents and random change. |
| Paired comparisons | Every set is paired against the baseline per agent, plus spec comparisons (hybrid–local, growth–arbitrage, news–arbitrage) with sign tests and bootstrap CIs. |
| Diagnostic instrumentation | Daily net worth, upgrade payback, per-commodity volume and profit per slot, tier-split volume, country and route counts, loss value. The economy probe adds bound saturation, price dispersion, direct, chain and residual moves, inventory, and news-reader quality. |
| Candidate comparison | `evaluation.json`: indicators, provisional checks and a Pareto front (`ship_prices_x2`, `start_cash_2500`, `risky_transport`). |
| Partitioned execution and merge | A separate dry run of the Flip-2 workflow from git bundles: 2 partitions, resumed, merged; the 15 merged runs are identical to this store. |

## Median final net worth (6 seeds each; descriptive only)

| Agent | baseline | risky_transport | ship_prices_x2 | start_cash_2500 |
|---|---|---|---|---|
| hybrid | 1,526,896 | 1,365,053 | 1,389,722 | 1,410,803 |
| growth | 1,161,504 | 985,875 | 1,075,787 | 1,120,314 |
| aggressive | 1,034,303 | 898,637 | 993,722 | 1,024,149 |
| inventory_optimizer | 467,552 | 378,666 | 467,552 | 460,021 |
| route_optimizer | 293,566 | 257,837 | 293,566 | 290,379 |
| arbitrage | 260,685 | 222,876 | 260,685 | 258,434 |
| trend | 257,459 | 225,508 | 257,459 | 259,199 |
| lifestyle | 253,138 | 227,314 | 253,138 | 251,497 |
| news | 251,514 | 219,550 | 251,514 | 253,240 |
| conservative | 236,639 | 223,884 | 236,639 | 233,061 |
| diversified | 179,374 | 141,117 | 179,374 | 177,977 |
| local | 9,020 | 6,985 | 9,020 | 6,327 |
| passive | 7,280 | 7,280 | 7,280 | 4,780 |
| random | 235 | −1,930 | 686 | −1,313 |

## Exploratory observations

These come from 6 seeds and are only pointers for the investigation templates. They are not conclusions.

- **Ship upgrades (OP-BAL-07, A).**
  - At baseline the upgrading agents reach tier 2 on Day 1 and tier 4 by days 7-8.5.
  - Median upgrade payback is 7-12 days, and buy volume rises 1.25-1.7× in the 3 days after an upgrade.
  - Doubling ship prices delays tier 4 to days 15-16.5 and the first upgrade to days 1-3, and lowers the medians of aggressive, growth and hybrid by 4%, 7% and 9%.
  - These three still finish 2-3.3× above the best non-upgrading agent (inventory optimizer) in every set. Whether this dominance is a problem is for `op-bal-07-ship-upgrades` to measure on many seeds.
- **Late-tier goods (OP-BAL-03).** Tier-4 goods earn the most per cargo slot (power transformers 219, chipmaking equipment 204 credits per unit, against 7.8 for logic chips). But in days 51-60, 71% of buy volume still goes to tier-1 goods and 22% to tier-4. The smoke data shows no crowding-out of earlier goods; availability and agent heuristics may limit late-good use.
- **Risk.**
  - Under `risky_transport`, conservative's compensation (24,240) exceeds its premiums (12,973), whereas at baseline premiums (12,801) exceed compensation (6,028).
  - The insurance decision flips with risk, as intended by the parameters.
  - Diversified (20% caps, about 8 units at capacity 40) is still above the floor-rounding threshold. OP-BAL-06 needs the 1-3-unit caps in `op-bal-06-small-positions`.
- **Provisional checks** (thresholds not approved; BALANCING_PROTOCOL §6). Every set passes 6 of 9 and fails three:
  - viable strategies: 3, against a provisional minimum of 4;
  - first upgrade day: Day 1, against a provisional minimum of Day 5;
  - experienced/inexperienced ratio: 154-223, against a provisional maximum of 100. This reflects how weak `local` is as much as the economy.
- **News (D).**
  - The generic reader detects 38% of hidden direct effects with 72% direction accuracy, and produces 1.8 spurious signals per episode.
  - news − arbitrage is 3–3 at baseline.
  - This measures the heuristic, not the news system. See the news-value templates.
- **Economy probe:**
  - no bound saturation in 60 days;
  - country price CV 0.145;
  - mean absolute direct effect 0.067, supply-chain effect 0.0067, residual daily move 0.0093;
  - zero-inventory share 0.
