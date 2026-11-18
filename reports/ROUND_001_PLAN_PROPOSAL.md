# First Balancing Round (round-001): Plan Proposal

Status: **approved and executed** for the priority subset (§1, experiments 1-4) on 2026-11-18; see `experiments/round-001/README.md`. §2-§4 below are unchanged from the proposal (nothing else was scheduled). It uses only the approved templates in `specs/`, unchanged. Every number is computed from the exact plans (`python3 -m im_balance_lab plan`) and from Flip-2 throughput measured on 2026-11-18.

**Runtime model:**

- per-agent Flip-2 seconds per game, measured with 1 worker and +3.2% instrumentation;
- divided by the measured 2-worker speed-up of 1.96×;
- economy probes 0.62 s.

The model predicts 80.6 games per minute for the 14-agent mix, against **80.5 measured** over the 55-minute sustained test. **Storage:** 7.7 KB per game in the device store (measured).

**Prerequisites before results count as evidence:**

- **Acceptance thresholds:** the owner must define the BALANCING_PROTOCOL §6 acceptance thresholds (proposed lab-local ID `BL-ACC-01`). Until then every evaluation is labelled provisional.
- **Seed discipline:** all experiments below use **exploratory** seeds only. Held-out confirmation is a separate, later step, run only on a fixed shortlist (§3).

## 1. Priority experiments

| # | Template | Parameter sets | Agents | Exploratory seeds | Held-out seeds | Games | Flip-2 time (2 workers) | Device storage | Agent capabilities | Methodological limitations |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `baseline-characterization` | 1 (baseline) | 14 | 200 | 0 | 3,000 (incl. 200 probes) | 0.62 h | 23 MB | all available | `local` is a weak stand-in for an inexperienced player, so the skill-gap ratio is inflated. |
| 2 | `op-bal-07-ship-upgrades` (OP-BAL-07, investigation A) | 9 (start cash 2.5k/5k/10k × tier-2 price 9k/18k/36k; baseline grid point aliased) | 7 (growth, growth no-upgrade, growth slow-payback, aggressive, hybrid, arbitrage, route) | 60 | 0 | 4,320 | 1.11 h | 33 MB | available; **no delayed-upgrade agent** | Early-mistake cost is only approximated (payback threshold, no-upgrade ablation). Payback can't be measured for Day-1 upgrades (no "before" window). Only the tier-2 price is in the grid (tier 3/4 prices are a follow-up one-factor). |
| 3 | `op-bal-06-small-positions` (OP-BAL-06, investigation B) | 4 (accident 0.04/0.15 × loss 0.25/0.5; baseline aliased) | 7 (arbitrage, inventory optimizer, diversified 20%, diversified ≤3 units, ≤1 unit, conservative, conservative uninsured) | 60 | 0 | 1,920 | 0.38 h | 14 MB | available | Capped positions also cut profit in general. The opportunity cost of diversification is confounded with loss avoidance; read loss value and units lost alongside net worth. |
| 4 | `op-bal-05-op-eval-04-day60-valuation` (OP-BAL-05 / OP-EVAL-04, investigation C) | 1 | 7 (arbitrage Day-60 variants: hold, sell all, buy 5% / 15% below known mean; hybrid ± buy 5%) | 100 | 0 | 800 | 0.21 h | 6 MB | available | Agents use their own public "known mean", not the true scoring mean. This measures the gap for a public-information player. The upper bound needs an **oracle** agent (missing); the true gain per held line is in instrumentation (`held_value_gain`). |
| | **Subtotal 1-4** | | | | | **10,040** | **≈ 2.3 h** | **≈ 77 MB** | | |

## 2. Other existing investigations (lower priority, same round or round-002)

| Template | Sets | Agents | Seeds | Games | Flip-2 time | Storage | Limitation |
|---|---|---|---|---|---|---|---|
| `op-bal-01-copper-steel-bias` | 3 (drift sd ×0.5 / ×2) | 5 | 100 | 1,800 | 0.40 h | 14 MB | Per-commodity profit only, from instrumentation; no oracle. |
| `op-bal-02-profit-per-slot` | 3 (start cash 2.5k / 20k) | 4 | 100 | 1,500 | 0.33 h | 11 MB | – |
| `op-bal-03-late-game-dominance` | 1 | 11 | 100 | 1,200 | 0.27 h | 9 MB | Availability and agent heuristics also limit late-good use. |
| `op-bal-04-supply-chain-strength` | 4 (weights ×0 / 0.5 / 2) | 4 | 100 | 2,000 | 0.47 h | 15 MB | – |
| `news-value-effect-scale` | 3 (×0.5 / ×1.5) | 5 | 100 | 1,800 | 0.55 h | 14 MB | **Weak news reader** (about 38% detection); measures system value through on/off ablations, not reader quality. |
| `news-value-noise` | 3 (drift sd 0 / 0.024) | 4 | 100 | 1,500 | 0.51 h | 11 MB | Same. |
| `news-value-staleness` | 1 | 5 | 100 | 600 | 0.08 h | 5 MB | Same. |
| `diversity-commodity-country` | 1 | 11 | 100 | 1,200 | 0.27 h | 9 MB | – |
| `ablations-strategy-components` | 1 | 6 | 100 | 700 | 0.33 h | 5 MB | – |
| `a-ship-capacity-x-price` | 9 | 4 | 60 | 2,700 | 0.66 h | 20 MB | – |
| `b-loan-x-interest` | 9 | 4 | 60 | 2,700 | 0.69 h | 20 MB | – |
| `c-accident-x-premium` | 9 | 4 | 60 | 2,700 | 0.97 h | 20 MB | – |
| `d-loss-x-compensation` | 9 | 4 | 60 | 2,700 | 0.47 h | 20 MB | – |
| `e-volatility-x-inventory` | 9 | 5 | 60 | 3,240 | 0.73 h | 24 MB | – |
| **All 18 templates** | | | | **36,380** | **≈ 9.1 h** | **≈ 275 MB** | |

- OP-HOUSE-06 (house resale cycling) is **not schedulable**: the agent is missing (docs/KNOWN_ISSUES.md).
- Oracle upper bounds are not schedulable either.

## 3. Held-out confirmation (after review of the exploratory results)

Use `specs/confirmation-template.json` with the reviewed shortlist, on the **held-out** seed set only. An example scale: baseline plus 2 candidates × 14 agents × 300 held-out seeds, plus probes, is 13,500 games, about **2.8 h** and about 104 MB. The shortlist and seed count are fixed before running and never tuned afterwards.

## 4. Proposed execution on Flip-2 (after approval)

- **Jobs:** one experiment at a time, as a chain of bounded jobs: `scripts/flip/submit.sh specs/<t>.json r001-<t>-<n> --workers 2 --max-seconds 3300 --timeout 4200`.
- **Between jobs:** `farm queue collect` and `scripts/flip/merge_collected.py`, which is duplicate-safe; the next job resumes the same device store.
- **Job count:** priority experiments 1-4 need about 3 jobs; all 18 templates about 11 jobs.
- **Round record:** written on the Mac with `python3 -m im_balance_lab round <spec> experiments/round-001 --hypothesis ...`, immutable.
- **Not started.** Waiting for owner approval of this plan and of the acceptance thresholds.
