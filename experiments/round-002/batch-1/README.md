# Round-002, Batch 1: Interim Report (A1, B1, B2, D1)

| | |
|---|---|
| Status | **Interim, exploratory evidence only.** Batch 1 of round-002 is complete. No parameter, rule, content, image or scheduler change was made or adopted. A2, C1 and D2 have **not** been run; they wait for owner approval. |
| Previous round | round-001 (`experiments/round-001/`, unchanged) |
| Date | 2026-11-18/19 |
| Seeds | Exploratory 2000–2099 (100 seeds, shared by every arm of every experiment; disjoint from round-001's 1000–1199). No held-out seeds. |
| Executed on | Flip-2 through the existing Flip Farm scheduler: 2 workers, bounded jobs of ≤ 3,300 s, run sequentially, with collection and merging between jobs. |
| Reproducibility | Every Flip-2 game is identical to a full Mac reference run (12,900 of 12,900 games: plan IDs, statuses, net worth, Agent Lab records and instrumentation; only wall-clock runtimes differ). |
| BL-ACC-01 | Provisional diagnostic flags only (§11). Nothing is accepted or rejected on thresholds. |

**Design objective (owner, 2026-11-18).** Upgrades should stay economically attractive, timing should be a real decision, working capital should matter, trading logic should matter independently of capacity, and different upgrade policies should win under different conditions. Artificial equality between upgrading and non-upgrading play is **not** a goal. The design-judgment paragraphs below are written against this objective. The empirical findings are stated separately.

| Execution summary | |
|---|---|
| Games | 12,900 planned, 12,900 completed, 0 failed, 0 incomplete |
| Flip-2 jobs | 6 bounded jobs, 3.65 h of job time (estimate 3.69 h), 59.0 games/min overall |
| Thermal | battery 21.7–25.0 °C, SoC mean 36.9–39.0 °C (one transient to 47.3 °C), thermal mode normal throughout, no throttling, no cpufreq caps |
| Agent Lab extension | 0.2.0 implemented on separate branches; 10,040/10,040 archived round-001 games replay identically; not deployed |

## 1. Experiment specifications and dependency versions

| Experiment | Spec (promoted unchanged from the reviewed drafts) | Spec sha256 | Plan ID | Sets × agents × seeds (+ probes) | Games |
|---|---|---|---|---|---|
| A1 upgrade policy | `specs/r002-a1-upgrade-policy.json` | `402be61abf43f7d02bc90235e85966d0ace21ed7d1eba639bad68133f03b3c34` | `p-5cc5c416b8c79574a792fca2` | 1 × 25 × 100 (+100) | 2,600 |
| B1 capacity curves | `specs/r002-b1-capacity-curves.json` | `08aa90c8af7d050cda93c6f3c0d48db101b562dc32126f36e82c1faa33fa3cdc` | `p-4b2073ed86848e520e7c7d4c` | 6 × 9 × 100 | 5,400 |
| B2 tier-3/4 price | `specs/r002-b2-tier34-price.json` | `a27121542221c3a7eb95ea8b7bd9a486fec98899ed628fc32dccad0ccd13c80b` | `p-1cb7c9c06f080b774d469f6a` | 4 × 9 × 100 | 3,600 |
| D1 exploration | `specs/r002-d1-unlock-exploration.json` | `3701b33eaecfa7f04afbc1a6a716de442e1fff307b261a430d537189e442b6c2` | `p-3b446156295d1d24f9ccc5be` | 1 × 12 × 100 (+100) | 1,300 |
| **Total** | | | | | **12,900** |

| Dependency | Version | Commit / source fingerprint |
|---|---|---|
| Engine | 0.3.0, content 1.0.3, RNG `im-rng-1` | `6cecf127da334d58f899dff865d5860c98337513` / `9e03a269c20a9dc7e9c6f4125cb7ff4b1e74a454765be986dc9a4ed7b98cb391` |
| Agent Lab (used for batch 1) | 0.1.0 | `55dc337d7c9519cc33bf4ce57a581a681e560e38` / `cad0ccbac8a00448417e1513c1480083cc834091a7132aeef915e7228f61c6e0` |
| Balance Lab | Flip-2 release `bl-4b366b2` | `4b366b2dbc33f9bc921fc85a31a764c980074309` |

**Pre-submission verification.**

- `scripts/analysis/verify_plan.py` produced byte-identical records on the Mac and on Flip-2: spec hashes, plan IDs, run counts by kind, per-set engine configuration fingerprints, seed ranges and dependency fingerprints.
- `bl-4b366b2` differs from the round-001 release `bl-8e430e0` only in specs, documentation and Mac-side scripts. The diff of `im_balance_lab/`, `deps.lock.json`, `registry/`, `schemas/`, `tests/`, `scripts/flip/im_farm_job.py`, `submit.sh` and `fetch_deps.sh` is empty.
- The engine and Agent Lab bundles on the device are the ones verified for round-001.

**Configuration fingerprints per set.**

| Set | Fingerprint |
|---|---|
| baseline | `773482c13097…` |
| moderate | `63184efbac37…` |
| linear | `dda49b42856b…` |
| diminishing | `9ddfd7d5e1cf…` |
| top_trimmed | `ff94fbc520de…` |
| geometric_1_5 | `81d705accb39…` |
| t34_price_x0.5 | `3c5cc0407ae0…` |
| t34_price_x2 | `a7d543665c41…` |
| t34_price_x4 | `efe7828c1d5d…` |

Full values are in each experiment's `params.json` and in `verify-plans.json`.

## 2. Planned, completed, failed and incomplete games

| Experiment | Planned | Completed | Incomplete | Failed | Harness errors | Integrity |
|---|---|---|---|---|---|---|
| A1 upgrade policy | 2,600 | 2,600 | 0 | 0 | 0 | ok |
| B1 capacity curves | 5,400 | 5,400 | 0 | 0 | 0 | ok |
| B2 tier-3/4 price | 3,600 | 3,600 | 0 | 0 | 0 | ok |
| D1 exploration | 1,300 | 1,300 | 0 | 0 | 0 | ok |
| **Total** | **12,900** | **12,900** | 0 | 0 | 0 | |

- No game failed, was incomplete or was retried: every run has 1 attempt, and the `failures` tables are empty.
- The never-upgrade identity check across experiments found 0 mismatches (§4).

## 3. Controlled comparison: trading logic × upgrade policy (A1)

Five trading logics × five upgrade policies, at the baseline configuration:

| Policy | Rule |
|---|---|
| `never` | No upgrades |
| `eager` | Immediate, keeping 20% of starting cash |
| `pb1` / `pb3` | Upgrade when the estimated gain ≥ 1× / 3× the net cost |
| `wc` | `pb1` while keeping the full starting cash as working capital |

All other configuration is each logic's own.

![A1 ratio](figures/a1_ratio_vs_never.svg)

![A1 net worth](figures/a1_net_worth.svg)

| Logic | Policy | Median NW | p10 – p90 | vs same logic `never` (median paired ratio [95% CI]) | First upgrade (median day; p10–p90) | Day reaching tier 4 (median) | Payback days (median) | Buy volume after / before upgrade | Mean buy volume | Median NW Day 10 / 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| arbitrage | never | 250 k | 208 k – 307 k | 1 (control) | – | – | – | – | 510 k | 52 k / 133 k |
| arbitrage | eager | 1,206 k | 1,123 k – 1,341 k | 4.971 [4.777, 5.137] | 1.0; 1.0–1.0 | 9.0 | 6.01 | 1.6545 | 2,827 k | 83 k / 548 k |
| arbitrage | pb1 | 1,206 k | 1,123 k – 1,341 k | 4.971 [4.777, 5.142] | 1.0; 1.0–1.0 | 9.0 | 6.01 | 1.6545 | 2,827 k | 83 k / 548 k |
| arbitrage | pb3 | 1,206 k | 1,123 k – 1,341 k | 4.971 [4.756, 5.130] | 1.0; 1.0–1.0 | 9.0 | 6.01 | 1.6545 | 2,827 k | 83 k / 548 k |
| arbitrage | wc | 1,230 k | 1,140 k – 1,383 k | 5.051 [4.839, 5.177] | 2.0; 2.0–2.0 | 9.0 | 5.29 | 1.906 | 2,888 k | 102 k / 574 k |
| news | never | 250 k | 211 k – 322 k | 1 (control) | – | – | – | – | 519 k | 52 k / 133 k |
| news | eager | 1,222 k | 1,103 k – 1,343 k | 4.806 [4.686, 5.031] | 1.0; 1.0–1.0 | 9.0 | 6.03 | 1.6085 | 2,814 k | 81 k / 542 k |
| news | pb1 | 1,222 k | 1,103 k – 1,343 k | 4.806 [4.686, 5.031] | 1.0; 1.0–1.0 | 9.0 | 6.03 | 1.6085 | 2,814 k | 81 k / 542 k |
| news | pb3 | 1,222 k | 1,103 k – 1,343 k | 4.806 [4.686, 5.013] | 1.0; 1.0–1.0 | 9.0 | 6.03 | 1.6085 | 2,814 k | 81 k / 542 k |
| news | wc | 1,242 k | 1,142 k – 1,367 k | 4.926 [4.739, 5.166] | 2.0; 2.0–2.0 | 9.0 | 5.31 | 1.9235 | 2,885 k | 99 k / 573 k |
| inventory_optimizer | never | 464 k | 403 k – 515 k | 1 (control) | – | – | – | – | 1,290 k | 80 k / 249 k |
| inventory_optimizer | eager | 1,599 k | 1,434 k – 1,793 k | 3.459 [3.381, 3.549] | 1.0; 1.0–1.0 | 9.0 | 7.195 | 1.3475 | 4,818 k | 83 k / 694 k |
| inventory_optimizer | pb1 | 1,599 k | 1,434 k – 1,793 k | 3.459 [3.385, 3.559] | 1.0; 1.0–1.0 | 9.0 | 7.195 | 1.3475 | 4,818 k | 83 k / 694 k |
| inventory_optimizer | pb3 | 1,599 k | 1,434 k – 1,793 k | 3.459 [3.381, 3.554] | 1.0; 1.0–1.0 | 9.0 | 7.195 | 1.3475 | 4,818 k | 83 k / 694 k |
| inventory_optimizer | wc | 1,658 k | 1,494 k – 1,822 k | 3.583 [3.515, 3.679] | 2.0; 2.0–2.0 | 8.0 | 5.37 | 1.738 | 4,999 k | 114 k / 777 k |
| route_optimizer | never | 302 k | 250 k – 360 k | 1 (control) | – | – | – | – | 725 k | 58 k / 163 k |
| route_optimizer | eager | 1,242 k | 1,127 k – 1,405 k | 4.033 [3.945, 4.206] | 1.0; 1.0–1.0 | 9.0 | 5.855 | 1.577 | 2,929 k | 82 k / 514 k |
| route_optimizer | pb1 | 1,242 k | 1,127 k – 1,405 k | 4.033 [3.945, 4.206] | 1.0; 1.0–1.0 | 9.0 | 5.855 | 1.577 | 2,929 k | 82 k / 514 k |
| route_optimizer | pb3 | 1,242 k | 1,127 k – 1,405 k | 4.033 [3.945, 4.189] | 1.0; 1.0–1.0 | 9.0 | 5.855 | 1.577 | 2,929 k | 82 k / 514 k |
| route_optimizer | wc | 1,273 k | 1,163 k – 1,421 k | 4.236 [4.034, 4.390] | 2.0; 2.0–2.0 | 9.0 | 5.21 | 1.884 | 3,014 k | 100 k / 553 k |
| hybrid | never | 382 k | 325 k – 426 k | 1 (control) | – | – | – | – | 1,436 k | 66 k / 186 k |
| hybrid | eager | 1,558 k | 1,389 k – 1,700 k | 4.092 [3.984, 4.187] | 1.0; 1.0–1.0 | 8.0 | 4.71 | 1.4775 | 5,176 k | 93 k / 721 k |
| hybrid | pb1 | 1,551 k | 1,404 k – 1,707 k | 4.071 [4.032, 4.205] | 1.0; 1.0–1.0 | 8.0 | 5.995 | 1.215 | 5,212 k | 93 k / 726 k |
| hybrid | pb3 | 1,551 k | 1,404 k – 1,707 k | 4.071 [4.032, 4.216] | 1.0; 1.0–1.0 | 8.0 | 5.995 | 1.215 | 5,212 k | 93 k / 726 k |
| hybrid | wc | 1,595 k | 1,482 k – 1,740 k | 4.196 [4.099, 4.315] | 1.0; 1.0–1.0 | 7.0 | 3.75 | 1.6525 | 5,359 k | 137 k / 754 k |

**Policy against policy, same logic, shared seeds:**

| Logic | Best policy (median) | pb1 vs eager | wc vs pb1 (wins / losses) | pb3 vs pb1 |
|---|---|---|---|---|
| arbitrage | wc | 1.000 [1.000, 1.000] | 1.017 [1.010, 1.023] (86 / 14) | 1.000 [1.000, 1.000] |
| hybrid | wc | 1.000 [0.993, 1.012] | 1.026 [1.012, 1.034] (70 / 26) | 1.000 [1.000, 1.000] |
| inventory_optimizer | wc | 1.000 [1.000, 1.000] | 1.040 [1.028, 1.049] (86 / 14) | 1.000 [1.000, 1.000] |
| news | wc | 1.000 [1.000, 1.000] | 1.016 [1.012, 1.022] (90 / 10) | 1.000 [1.000, 1.000] |
| route_optimizer | wc | 1.000 [1.000, 1.000] | 1.018 [1.011, 1.024] (78 / 22) | 1.000 [1.000, 1.000] |

### Empirical findings

1. **Upgrade dominance holds for every trading logic.**
   - Ship upgrades multiply final net worth by 3.46× (inventory optimizer) to 4.97× (arbitrage) against the same logic without upgrades.
   - Every upgrading arm beats its `never` arm on 100 of 100 seeds.
   - The ratio is **logic-dependent**. Logics that already use cargo slots well (the inventory optimizer, which allocates by credits per slot) gain least.
2. **At baseline, the payback rule is never binding.**
   - For every non-hybrid logic, `eager`, `pb1` and `pb3` play **identical games** on all 100 seeds.
   - Even a 3× payback requirement is met on Day 1, because the agent's gain estimate (extra capacity × own realized margin per unit × days left) exceeds 3× the net cost of every tier step.
   - Hybrid's `pb1` and `eager` differ in a few seeds without a net effect (ratio 1.000 [0.993, 1.012]).
3. **Working capital matters, modestly.**
   - `wc` keeps the full starting cash as trading capital. The four non-hybrid logics then wait one day (first upgrade Day 2 instead of Day 1); hybrid, which borrows, still upgrades on Day 1.
   - It is the best policy for **every** logic: +1.6% to +4.0% against `pb1`, winning on 70–90 of 100 seeds.
4. **Trading logic matters independently of upgrade policy.**
   - Under every policy the logic order is the same: inventory optimizer > hybrid > route optimizer > news ≈ arbitrage.
   - Under `pb1` the spread is 1.21 M (arbitrage) to 1.60 M (inventory optimizer), 1.33×. All 5 logics are within 0.5× of the best.

| Policy | Logic order (by median NW) | Viable logics (≥ 0.5 × best) | Leader margin (best / second) | Best logic's rank-1 share | Mean rank per logic |
|---|---|---|---|---|---|
| eager | inventory_optimizer > hybrid > route_optimizer > news > arbitrage | 5 / 5 | 1.026 | 0.73 | inventory_optimizer 1.28, hybrid 1.76, route_optimizer 3.68, news 4.18, arbitrage 4.10 |
| never | inventory_optimizer > hybrid > route_optimizer > news > arbitrage | 5 / 5 | 1.216 | 1.00 | inventory_optimizer 1.00, hybrid 2.03, route_optimizer 3.18, news 4.21, arbitrage 4.57 |
| pb1 | inventory_optimizer > hybrid > route_optimizer > news > arbitrage | 5 / 5 | 1.031 | 0.66 | inventory_optimizer 1.36, hybrid 1.69, route_optimizer 3.69, news 4.17, arbitrage 4.09 |
| pb3 | inventory_optimizer > hybrid > route_optimizer > news > arbitrage | 5 / 5 | 1.031 | 0.66 | inventory_optimizer 1.36, hybrid 1.69, route_optimizer 3.69, news 4.17, arbitrage 4.09 |
| wc | inventory_optimizer > hybrid > route_optimizer > news > arbitrage | 5 / 5 | 1.040 | 0.66 | inventory_optimizer 1.34, hybrid 1.67, route_optimizer 3.64, news 4.13, arbitrage 4.22 |

### Design judgment

- **Strategy diversity was a population artifact.** Round-001's low count (3 viable strategies, all upgraders) came from the agent population, not the economy. With the upgrade policy held equal, all five trading logics are viable and their ordering is stable. That meets the objective that trading logic matters independently of capacity.
- **Timing is not yet a strategic decision.** At baseline every sensible rule upgrades as soon as it can, and the only measurable trade-off is working capital, worth a few percent. Against the stated objective, this is the main gap: upgrades are attractive, but timing barely matters.

## 4. Capacity-curve comparisons (B1, baseline ship prices)

The curves are baseline `[40,80,160,320]`, moderate `[40,70,120,200]`, linear `[40,80,120,160]`, diminishing `[40,65,85,100]`, top-trimmed `[40,80,160,200]` and geometric 1.5 `[40,60,90,135]`.

**Method.** The upgrade advantage is each logic paired against **its own** `never` arm from A1.

- **Why this is valid.** Never-upgrade games depend only on tier-1 capacity and price, which no B1/B2 set changes.
- **Check.** The anchor `arbitrage__never` is identical across A1 and every B1/B2 set on all seeds (0 mismatches).

![B1 own-never](figures/b1_vs_own_never.svg)

![B1 vs baseline](figures/b1_vs_baseline.svg)

**Upgrade advantage per logic** (vs the same logic's `never` arm, median paired ratio [95% CI]; upgrades win on 100/100 seeds in every cell):

| Agent | baseline | diminishing | geometric_1_5 | linear | moderate | top_trimmed |
|---|---|---|---|---|---|---|
| arbitrage__eager | 4.971 [4.776, 5.142] | 2.012 [1.959, 2.073] | 2.489 [2.436, 2.558] | 2.900 [2.812, 2.998] | 3.490 [3.393, 3.586] | 3.496 [3.440, 3.609] |
| arbitrage__pb1 | 4.971 [4.777, 5.137] | 1.820 [1.773, 1.865] | 2.489 [2.442, 2.560] | 2.900 [2.814, 3.012] | 3.490 [3.374, 3.591] | 3.491 [3.430, 3.605] |
| hybrid | 4.071 [4.024, 4.213] | 1.755 [1.716, 1.820] | 2.346 [2.303, 2.426] | 2.672 [2.565, 2.761] | 3.078 [3.040, 3.145] | 3.124 [3.086, 3.167] |
| inventory_optimizer__eager | 3.459 [3.381, 3.549] | 1.670 [1.641, 1.696] | 2.038 [1.995, 2.065] | 2.246 [2.198, 2.281] | 2.566 [2.532, 2.613] | 2.553 [2.518, 2.626] |
| inventory_optimizer__pb1 | 3.459 [3.376, 3.554] | 1.605 [1.588, 1.633] | 2.038 [1.995, 2.066] | 2.246 [2.198, 2.281] | 2.566 [2.532, 2.622] | 2.553 [2.517, 2.628] |
| news__pb1 | 4.806 [4.696, 5.034] | 1.794 [1.760, 1.830] | 2.465 [2.425, 2.548] | 2.867 [2.818, 2.946] | 3.409 [3.316, 3.540] | 3.433 [3.375, 3.589] |
| route_optimizer__pb1 | 4.033 [3.920, 4.189] | 1.553 [1.512, 1.585] | 2.077 [2.029, 2.134] | 2.438 [2.371, 2.561] | 2.835 [2.762, 2.960] | 2.939 [2.859, 3.006] |

**Final net worth** (median; change vs the same agent in the baseline set, median paired):

| Agent | baseline | diminishing | geometric_1_5 | linear | moderate | top_trimmed |
|---|---|---|---|---|---|---|
| aggressive | 1,067 k | 509 k (-52.5%) | 639 k (-40.3%) | 726 k (-32.5%) | 831 k (-22.1%) | 836 k (-21.8%) |
| arbitrage__eager | 1,206 k | 515 k (-58.9%) | 637 k (-48.2%) | 729 k (-41.1%) | 854 k (-30.0%) | 868 k (-29.1%) |
| arbitrage__never | 250 k | 250 k (+0.0%) | 250 k (+0.0%) | 250 k (+0.0%) | 250 k (+0.0%) | 250 k (+0.0%) |
| arbitrage__pb1 | 1,206 k | 467 k (-62.7%) | 637 k (-48.2%) | 729 k (-41.1%) | 854 k (-30.0%) | 868 k (-29.1%) |
| hybrid | 1,551 k | 668 k (-57.0%) | 897 k (-42.7%) | 1,008 k (-34.2%) | 1,165 k (-24.8%) | 1,187 k (-23.4%) |
| inventory_optimizer__eager | 1,599 k | 787 k (-51.5%) | 928 k (-41.5%) | 1,020 k (-35.8%) | 1,187 k (-25.5%) | 1,188 k (-25.2%) |
| inventory_optimizer__pb1 | 1,599 k | 751 k (-52.8%) | 928 k (-41.5%) | 1,020 k (-35.8%) | 1,187 k (-25.5%) | 1,188 k (-25.2%) |
| news__pb1 | 1,222 k | 464 k (-62.6%) | 637 k (-48.2%) | 742 k (-40.4%) | 856 k (-29.7%) | 870 k (-28.6%) |
| route_optimizer__pb1 | 1,242 k | 471 k (-62.2%) | 642 k (-48.9%) | 750 k (-39.7%) | 869 k (-28.7%) | 896 k (-27.1%) |

**Timing and compounding** (median first-upgrade day / median day reaching tier 4 / median payback days / median NW on Day 10 and Day 30):

| Agent | baseline | diminishing | geometric_1_5 | linear | moderate | top_trimmed |
|---|---|---|---|---|---|---|
| aggressive | 1.0 / 7.0 / 13.855 / 97 k, 481 k | 1.0 / 9.0 / 25.66 / 76 k, 258 k | 1.0 / 9.0 / 13.42 / 78 k, 314 k | 1.0 / 8.0 / 18.385 / 87 k, 342 k | 1.0 / 8.0 / 14.13 / 88 k, 393 k | 1.0 / 7.0 / 23.42 / 95 k, 395 k |
| arbitrage__eager | 1.0 / 9.0 / 6.01 / 83 k, 548 k | 1.0 / 11.0 / 19.37 / 69 k, 248 k | 1.0 / 11.0 / 13.12 / 69 k, 299 k | 1.0 / 10.0 / 10.12 / 77 k, 343 k | 1.0 / 10.0 / 9.09 / 76 k, 393 k | 1.0 / 9.0 / 5.92 / 83 k, 404 k |
| arbitrage__pb1 | 1.0 / 9.0 / 6.01 / 83 k, 548 k | 1.0 / not reached / 12.225 / 69 k, 229 k | 1.0 / 11.0 / 13.12 / 69 k, 299 k | 1.0 / 10 / 10.01 / 77 k, 343 k | 1.0 / 10.0 / 9.09 / 76 k, 393 k | 1.0 / 9.0 / 5.895 / 83 k, 402 k |
| hybrid | 1.0 / 8.0 / 5.995 / 93 k, 726 k | 1.0 / 11 / 11.92 / 85 k, 319 k | 1.0 / 9.0 / 13.94 / 73 k, 400 k | 1.0 / 8.0 / 12.46 / 86 k, 468 k | 1.0 / 8.0 / 10.74 / 84 k, 532 k | 1.0 / 8.0 / 7.125 / 93 k, 567 k |
| inventory_optimizer__eager | 1.0 / 9.0 / 7.195 / 83 k, 694 k | 1.0 / 10.0 / 7.94 / 77 k, 378 k | 1.0 / 10.0 / 7.745 / 77 k, 434 k | 1.0 / 9.0 / 7.725 / 77 k, 463 k | 1.0 / 9.0 / 8.29 / 77 k, 527 k | 1.0 / 9.0 / 7.66 / 83 k, 535 k |
| inventory_optimizer__pb1 | 1.0 / 9.0 / 7.195 / 83 k, 694 k | 1.0 / 10.0 / 7.18 / 82 k, 376 k | 1.0 / 10.0 / 7.745 / 77 k, 434 k | 1.0 / 9.0 / 7.725 / 77 k, 463 k | 1.0 / 9.0 / 8.29 / 77 k, 527 k | 1.0 / 9.0 / 7.66 / 83 k, 535 k |
| news__pb1 | 1.0 / 9.0 / 6.03 / 81 k, 542 k | 1.0 / not reached / 12.78 / 69 k, 229 k | 1.0 / 11.0 / 13.49 / 69 k, 297 k | 1.0 / 10.0 / 9.975 / 77 k, 341 k | 1.0 / 10.0 / 9.51 / 76 k, 389 k | 1.0 / 9.0 / 5.95 / 81 k, 394 k |
| route_optimizer__pb1 | 1.0 / 9.0 / 5.855 / 82 k, 514 k | 1.0 / not reached / 12.58 / 69 k, 222 k | 1.0 / 11.0 / 15.19 / 68 k, 270 k | 1.0 / 10.0 / 9.8 / 77 k, 321 k | 1.0 / 10.0 / 9.67 / 75 k, 368 k | 1.0 / 9 / 5.98 / 82 k, 385 k |

**Set-level diversity** (commodity effective number / top commodity share / Days 1–30 profit share / mean buy volume per agent game / logic order vs baseline, Kendall τ):

| Agent | baseline | diminishing | geometric_1_5 | linear | moderate | top_trimmed |
|---|---|---|---|---|---|---|
| all agents | 9.05 / 22.6% / 0.4418 / 3,570 k / τ 1.0 | 7.52 / 22.7% / 0.4909 / 1,488 k / τ 0.5714 | 7.93 / 24.4% / 0.4596 / 1,940 k / τ 0.7857 | 8.29 / 23.9% / 0.4609 / 2,219 k / τ 1.0 | 8.49 / 24.2% / 0.4502 / 2,582 k / τ 1.0 | 8.63 / 23.7% / 0.4554 / 2,621 k / τ 1.0 |

![B1 hybrid trajectory](figures/b1_trajectory_hybrid.svg)

![B1 arbitrage trajectory](figures/b1_trajectory_arbitrage_pb1.svg)

### Empirical findings

1. **Capacity progression is the dominant lever on upgrade economics.** Per-logic upgrade advantage, lowest to highest logic:

   | Curve | Upgrade advantage |
   |---|---|
   | Baseline | 3.46–4.97× |
   | Top-trimmed | 2.55–3.50× |
   | Moderate | 2.57–3.49× |
   | Linear | 2.25–2.90× |
   | Geometric 1.5 | 2.04–2.49× |
   | Diminishing | 1.55–2.01× |

   Upgrades still win on 100/100 seeds for every logic under every curve.
2. **The tier-4 step carries the compounding.**
   - Top-trimmed (only tier 4 cut, 320 → 200) and moderate (tiers 2–4 cut) give final net worth within 1–4% of each other.
   - Upgraders that buy tier 4 reach it by Day 7–11 under every curve, so the late-game hold size decides the outcome.
3. **Upgrade policies only diverge where the last step is small.**
   - Under the diminishing curve, the payback rule declines the tier-4 step (85 → 100). Arbitrage, news and route `pb1` end at tier 3 in 100% of runs, and the inventory optimizer in 60%.
   - Declining it costs 5–9% against `eager` (arbitrage `pb1`/`eager` 0.907; inventory optimizer 0.954).
   - Under every other curve, `eager` and `pb1` are identical or nearly so.
4. **Trading-logic order is stable** under linear, moderate and top-trimmed (Kendall τ = 1.0 against baseline).
   - Diminishing (τ 0.57) and geometric 1.5 (τ 0.79) reshuffle the middle: aggressive, which borrows to upgrade, moves up.
   - Commodity diversity stays at or above 7.5 effective commodities, with the top share ≤ 25%.
5. **The cost of smaller ships falls on everyone.**
   - Final net worth falls 22–30% (moderate) to 53–63% (diminishing) for upgraders.
   - The Day 1–30 profit share rises slightly (0.44 → 0.46–0.49). Compounding is weaker, so the early game weighs more.

### Design judgment

- **Linear and moderate are the most promising.** They keep upgrades clearly attractive (about 2.3–3.5×, winning on every seed), preserve the trading-logic order, and leave commodity diversity intact.
- **Diminishing makes the decision interesting but weakens progression.** Policies diverge there, which shows how decisions can emerge, but the upgrade advantage falls toward 1.5–2×, close to the lower bound proposed in BL-ACC-01.1.
- **None of the curves alone creates a timing decision at tier 2:** every upgrader still buys tier 2 on Day 1.

## 5. Tier-3 and tier-4 ship-price sensitivity (B2, baseline capacity)

![B2 own-never](figures/b2_vs_own_never.svg)

![B2 vs baseline](figures/b2_vs_baseline.svg)

**Upgrade advantage per logic** (vs the same logic's `never` arm, median paired ratio [95% CI]; upgrades win on 100/100 seeds in every cell):

| Agent | baseline | t34_price_x0.5 | t34_price_x2 | t34_price_x4 |
|---|---|---|---|---|
| arbitrage__eager | 4.971 [4.777, 5.142] | 5.292 [5.138, 5.471] | 4.224 [4.116, 4.390] | 2.803 [2.691, 2.872] |
| arbitrage__pb1 | 4.971 [4.756, 5.137] | 5.292 [5.148, 5.468] | 4.224 [4.116, 4.372] | 2.512 [2.391, 2.576] |
| hybrid | 4.071 [4.018, 4.213] | 4.333 [4.275, 4.499] | 3.650 [3.564, 3.706] | 2.473 [2.385, 2.543] |
| inventory_optimizer__eager | 3.459 [3.377, 3.555] | 3.690 [3.608, 3.756] | 3.252 [3.183, 3.340] | 2.815 [2.737, 2.864] |
| inventory_optimizer__pb1 | 3.459 [3.385, 3.554] | 3.690 [3.610, 3.759] | 3.252 [3.172, 3.336] | 2.814 [2.724, 2.855] |
| news__pb1 | 4.806 [4.698, 5.031] | 5.263 [5.136, 5.468] | 4.292 [4.149, 4.392] | 2.473 [2.399, 2.559] |
| route_optimizer__pb1 | 4.033 [3.945, 4.205] | 4.339 [4.245, 4.481] | 3.461 [3.343, 3.586] | 2.041 [1.945, 2.115] |

**Final net worth** (median; change vs the same agent in the baseline set, median paired):

| Agent | baseline | t34_price_x0.5 | t34_price_x2 | t34_price_x4 |
|---|---|---|---|---|
| aggressive | 1,067 k | 1,178 k (+9.6%) | 958 k (-10.1%) | 638 k (-40.0%) |
| arbitrage__eager | 1,206 k | 1,311 k (+8.0%) | 1,055 k (-13.2%) | 703 k (-42.9%) |
| arbitrage__never | 250 k | 250 k (+0.0%) | 250 k (+0.0%) | 250 k (+0.0%) |
| arbitrage__pb1 | 1,206 k | 1,311 k (+8.0%) | 1,055 k (-13.2%) | 645 k (-48.2%) |
| hybrid | 1,551 k | 1,636 k (+6.3%) | 1,362 k (-11.8%) | 915 k (-40.3%) |
| inventory_optimizer__eager | 1,599 k | 1,697 k (+6.0%) | 1,523 k (-5.6%) | 1,298 k (-18.7%) |
| inventory_optimizer__pb1 | 1,599 k | 1,697 k (+6.0%) | 1,523 k (-5.6%) | 1,292 k (-19.0%) |
| news__pb1 | 1,222 k | 1,313 k (+8.1%) | 1,057 k (-12.2%) | 633 k (-48.3%) |
| route_optimizer__pb1 | 1,242 k | 1,349 k (+7.4%) | 1,058 k (-15.1%) | 626 k (-48.5%) |

**Timing and compounding** (median first-upgrade day / median day reaching tier 4 / median payback days / median NW on Day 10 and Day 30):

| Agent | baseline | t34_price_x0.5 | t34_price_x2 | t34_price_x4 |
|---|---|---|---|---|
| aggressive | 1.0 / 7.0 / 13.855 / 97 k, 481 k | 1.0 / 2.0 / None / 176 k, 589 k | 1.0 / 15.0 / 14.65 / 70 k, 367 k | 1.0 / 32.0 / 22.75 / 77 k, 218 k |
| arbitrage__eager | 1.0 / 9.0 / 6.01 / 83 k, 548 k | 1.0 / 4.0 / 1.715 / 165 k, 652 k | 1.0 / 17.0 / 12.525 / 52 k, 387 k | 1.0 / 34.0 / 24.5 / 74 k, 213 k |
| arbitrage__pb1 | 1.0 / 9.0 / 6.01 / 83 k, 548 k | 1.0 / 4.0 / 1.715 / 165 k, 652 k | 1.0 / 17.0 / 12.525 / 52 k, 387 k | 1.0 / not reached / 20.68 / 74 k, 241 k |
| hybrid | 1.0 / 8.0 / 5.995 / 93 k, 726 k | 1.0 / 3.0 / 2.095 / 191 k, 813 k | 1.0 / 15.0 / 19.31 / 67 k, 510 k | 1.0 / 24.0 / 32.475 / 85 k, 311 k |
| inventory_optimizer__eager | 1.0 / 9.0 / 7.195 / 83 k, 694 k | 1.0 / 5.0 / 1.42 / 137 k, 814 k | 1.0 / 15.0 / 11.435 / 68 k, 605 k | 1.0 / 23.5 / 22.41 / 96 k, 290 k |
| inventory_optimizer__pb1 | 1.0 / 9.0 / 7.195 / 83 k, 694 k | 1.0 / 5.0 / 1.42 / 137 k, 814 k | 1.0 / 15.0 / 11.435 / 68 k, 605 k | 1.0 / 23.0 / 22.39 / 96 k, 300 k |
| news__pb1 | 1.0 / 9.0 / 6.03 / 81 k, 542 k | 1.0 / 4.0 / 1.75 / 163 k, 645 k | 1.0 / 17.0 / 12.395 / 52 k, 392 k | 1.0 / 26.0 / 19.68 / 74 k, 238 k |
| route_optimizer__pb1 | 1.0 / 9.0 / 5.855 / 82 k, 514 k | 1.0 / 4.0 / 1.58 / 163 k, 623 k | 1.0 / 18.0 / 20.215 / 47 k, 312 k | 1.0 / not reached / 35.53 / 74 k, 209 k |

**Set-level diversity** (commodity effective number / top commodity share / Days 1–30 profit share / mean buy volume per agent game / logic order vs baseline, Kendall τ):

| Agent | baseline | t34_price_x0.5 | t34_price_x2 | t34_price_x4 |
|---|---|---|---|---|
| all agents | 9.05 / 22.6% / 0.4418 / 3,570 k / τ 1.0 | 8.79 / 23.2% / 0.4665 / 3,679 k / τ 1.0 | 8.66 / 23.9% / 0.415 / 3,404 k / τ 1.0 | 8.57 / 24.8% / 0.3982 / 2,678 k / τ 0.5 |

### Empirical findings

1. **Tier-3/4 prices act mainly on timing.**
   - ×0.5: tier 4 by Day 2–5 (baseline Day 7–9); final net worth +6–10%.
   - ×2: tier 4 by Day 15–18; −6 to −15%.
   - ×4: tier 4 by Day 23–34, or never under `pb1`; −19 to −49%.
   - The upgrade advantage stays 3.25–4.29× at ×2 and falls to 2.04–2.81× only at ×4.
2. **Price shifts policy outcomes where capacity curves did not.** At ×4, `pb1` declines tier 4 for most logics (arbitrage 89% end at tier 3, route 86%). That costs 8% for arbitrage against `eager`, while for the inventory optimizer it makes almost no difference (0.996).
3. **Logics respond differently to price.**
   - The inventory optimizer loses only 19% at ×4.
   - Arbitrage, news and route lose 48%.
   - At ×4, only 4 of the 8 upgrading agents remain within 0.5× of the best, and the logic order changes (τ 0.5). High prices favor the logic that earns most per cargo slot.
4. **Price moves timing more than it moves the overall advantage.** Quadrupling tier-3/4 prices lowers the upgrade advantage (2.0–2.8×) only somewhat more than the moderate capacity curve (2.6–3.5×), at a much larger and more uneven cost in final net worth. But price is the lever that moves **when** ships reach their final tier.

### Design judgment

- **Capacity and price play complementary roles.** Capacity sets *how much* upgrades are worth; price sets *when* they are reached and how much working capital they consume.
- **Combined lever.** Moderate tier-3/4 price increases (×2) on a flatter capacity curve are the natural candidate to make timing matter without weakening upgrades much (C1).

## 6. Upgrade timing and payback distributions

- **First upgrades.** First-upgrade day medians, p10–p90 and the day each tier is reached are in the A1 table (§3) and the B1/B2 timing tables (§4, §5).
- **Tier 2 on Day 1.** In batch 1, every upgrading arm reaches tier 2 on Day 1 (p10–p90: Day 1–1), except the non-hybrid `wc` arms (Day 2). No tested lever moved the first upgrade, because the tier-2 price was not varied in batch 1; round-001 showed it to be a weak lever.
- **Payback days**, measured as upgrade cost / change in daily net-worth gain over 3-day windows:
  - baseline: median 4.7–7.2 days (aggressive 13.9);
  - payback lengthens with flatter curves (geometric 7.7–15.2, diminishing 7.2–25.7) and with higher tier-3/4 prices (×2: 11.4–20.2; ×4: 20.7–35.5);
  - it shortens at price ×0.5 (1.4–2.1).
- **Unmeasured Day-1 upgrades.** Day-1 upgrades have no "before" window, so `upgrades_without_measurable_gain` counts them.

## 7. Trade volume and final net-worth distributions

- **Distributions.** Final net-worth medians, p10–p90 and 95% CIs per arm are in the A1 table and the per-set tables. The full quantile set (p05–p95, sd, min, max) is in `analysis.json`.
- **Buy volume follows capacity.** The mean buy volume per agent game falls from the baseline curve to diminishing roughly in proportion to final net worth (B1 set-level table).
- **Cargo utilization stays at 0.88–0.96** for all upgrading arms, so smaller ships are fully used rather than left idle. The exception is aggressive (0.62–0.64), which concentrates on a single good.
- **Dispersion is small.** The 10th–90th percentile span is within ±9–18% of the median for every upgrading arm except at tier-3/4 price ×4 (±28–33%, where the day of the tier-4 purchase varies by seed): seed luck rarely changes outcomes.

## 8. Strategy diversity under comparable upgrade policies

- **A1 (baseline):** 5 of 5 trading logics are viable (≥ 0.5 × best) under every policy.
  - Leader margin is 1.03–1.04 when all logics upgrade, and 1.22 when none do.
  - The best logic (inventory optimizer) ranks first on 66–73% of shared seeds when all logics upgrade, against 100% when none upgrade.
  - So upgrading makes outcomes between logics *closer*.
- **B1:** all 8 upgrading agents stay within 0.5× of the best under every curve. The order is fixed under linear, moderate and top-trimmed.
- **B2:** diversity holds up to ×2. At ×4 it narrows to 4 of 8 agents, the inventory optimizer leads and the order reshuffles.

## 9. Newly unlocked country exploration (D1)

Exploration variants:

| Variant | `explore_bonus_fraction` | `explore_age_days` |
|---|---|---|
| default | 0.01 | 4 |
| `explore_bonus` | 0.05 | 4 |
| `explore_fresh` | 0.05 | 2 |

These were applied to the arbitrage, inventory optimizer and route optimizer logics (all `pb1`) and to hybrid, on 100 shared seeds.

- **Window measures.** Visit shares after unlock and use/opportunity come from deterministic replays of all 1,200 D1 agent games (0 net-worth mismatches against the store).
- **Opportunity shares** come from replays of the 100 D1 probe seeds.

![D1 visits](figures/d1_def_visits.svg)

| Agent | Median NW | vs default exploration (median paired ratio [95% CI]; wins / losses) | D / E / F visits per game | Share of moves to D after Day 31 / E after Day 41 | D–F share of all visits | Use / opportunity, tier 2 / 3 / 4 | New-goods profit per game, tier 2 / 3 / 4 | Profit per move | Cargo utilization |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1__default | 1,206 k | reference | 8.26 / 5.02 / 3.79 | 9.2% / 8.4% | 9.5% | 0.17 / 0.28 / 0.93 | 11 k / 13 k / 22 k | 7,014 | 0.906 |
| arbitrage__pb1__explore_bonus | 1,231 k | 1.025 [1.016, 1.031]; 70 / 30 | 8.61 / 5.08 / 4.02 | 9.6% / 8.5% | 9.8% | 0.19 / 0.28 / 0.96 | 12 k / 13 k / 23 k | 7,140 | 0.936 |
| arbitrage__pb1__explore_fresh | 1,080 k | 0.882 [0.876, 0.890]; 1 / 99 | 15.02 / 9.72 / 5.17 | 16.7% / 16.2% | 16.6% | 0.33 / 0.29 / 1.41 | 17 k / 9 k / 26 k | 6,232 | 0.938 |
| hybrid__default | 1,551 k | reference | 10.6 / 5.69 / 3.79 | 11.8% / 9.5% | 11.2% | 0.33 / 0.60 / 1.87 | 32 k / 43 k / 61 k | 9,597 | 0.903 |
| hybrid__explore_bonus | 1,531 k | 0.978 [0.969, 0.989]; 34 / 66 | 12.12 / 6.73 / 4.09 | 13.5% / 11.2% | 12.8% | 0.37 / 0.64 / 1.94 | 35 k / 46 k / 61 k | 9,434 | 0.903 |
| hybrid__explore_fresh | 1,505 k | 0.955 [0.941, 0.969]; 22 / 78 | 15.69 / 9.55 / 4.49 | 17.4% / 15.9% | 16.5% | 0.44 / 0.79 / 2.11 | 40 k / 56 k / 66 k | 9,269 | 0.903 |
| inventory_optimizer__pb1__default | 1,599 k | reference | 7.7 / 5.22 / 3.44 | 8.6% / 8.7% | 9.1% | 0.20 / 0.52 / 1.57 | 20 k / 37 k / 50 k | 9,282 | 0.892 |
| inventory_optimizer__pb1__explore_bonus | 1,673 k | 1.040 [1.020, 1.054]; 72 / 28 | 8.65 / 5.33 / 3.39 | 9.6% / 8.9% | 9.7% | 0.20 / 0.51 / 1.60 | 20 k / 36 k / 49 k | 9,685 | 0.914 |
| inventory_optimizer__pb1__explore_fresh | 1,623 k | 1.011 [0.992, 1.024]; 58 / 42 | 14.69 / 9.9 / 5.0 | 16.3% / 16.5% | 16.4% | 0.26 / 0.73 / 1.78 | 26 k / 51 k / 52 k | 9,463 | 0.917 |
| route_optimizer__pb1__default | 1,242 k | reference | 7.26 / 5.49 / 3.99 | 8.1% / 9.2% | 9.3% | 0.34 / 0.41 / 1.16 | 24 k / 22 k / 33 k | 7,159 | 0.917 |
| route_optimizer__pb1__explore_bonus | 1,196 k | 0.957 [0.939, 0.973]; 23 / 77 | 10.68 / 6.69 / 4.53 | 11.9% / 11.2% | 12.2% | 0.44 / 0.48 / 1.37 | 29 k / 24 k / 37 k | 6,872 | 0.928 |
| route_optimizer__pb1__explore_fresh | 1,143 k | 0.907 [0.891, 0.929]; 12 / 88 | 14.51 / 9.42 / 4.46 | 16.1% / 15.7% | 15.8% | 0.59 / 0.46 / 1.43 | 38 k / 22 k / 38 k | 6,552 | 0.929 |

### Empirical findings

1. **More exploration does increase visits to D and E.**
   - `explore_fresh` raises the share of moves to D after Day 31 from 8–12% to 16–17%, and to E after Day 41 from 8–10% to 16–17%.
   - That is close to the 20% an even spread over five destinations would give.
   - `explore_bonus` alone has a small effect (+0–4 points).
2. **It raises new-goods use.**
   - Tier-2 use/opportunity: arbitrage 0.17 → 0.33, route 0.34 → 0.59, hybrid 0.33 → 0.44, inventory optimizer 0.20 → 0.26.
   - Tier-3: hybrid 0.60 → 0.79, inventory optimizer 0.52 → 0.73.
   - Tier-2 profit per game rises by 27–60%; tier-3 profit per game changes by −29% to +32%.
3. **It mostly costs net worth.**
   - `explore_fresh` relative to default exploration: arbitrage **−11.8%** (99/100 seeds worse), route −9.3%, hybrid −4.5%. The inventory optimizer is +1.1% (CI includes 0).
   - The milder `explore_bonus` helps arbitrage (+2.5%, 70/100 seeds) and the inventory optimizer (+4.0%, 72/100), but hurts route (−4.3%) and hybrid (−2.2%).
   - Every agent already uses all 180 moves, so exploration changes where agents go, not how often. Profit per move falls with stronger exploration (for example arbitrage 7.0 k → 6.2 k per move).
4. **Tier 4 is not under-used.** Use/opportunity is ≥ 0.93 under default exploration for every logic, and 1.2–1.9 for the logics other than arbitrage.

### Design judgment (for D2)

- **Exploration is not the main constraint.** The under-use of tier-2/3 goods is only partly an exploration artifact. Agents that explore more find and trade the new goods, but those trades displace better tier-1 trades, so net worth falls. In the current economy, ignoring most tier-2/3 goods is close to rational play.
- **So D2 is informative.** It tests whether economy-side changes (stock, core-country price spread) make the new goods worth a route change.
- **Tier 4 needs no general strengthening**, consistent with the owner's assessment.

## 10. Opportunity-adjusted commodity utilization

| Tier | Opportunity share | Default exploration (use / opportunity) | Best variant |
|---|---|---|---|
| 2 | 8.7% | 0.17–0.34 | 0.59 (route `explore_fresh`) |
| 3 | 13.9% | 0.28–0.60 | 0.79 (hybrid `explore_fresh`) |
| 4 | 10.5% | 0.93–1.87 | 2.11 |

- Opportunity shares are from the replayed D1 probe seeds, Days ≥ unlock to 60.
- These match the round-001 analysis (8.8% / 13.9% / 10.3% on seeds 1000–1199), so the economy-side picture is seed-robust.
- No usage quota is implied.

## 11. BL-ACC-01: all 13 provisional thresholds, with round-002 batch-1 measurements

These are **provisional diagnostic flags** (the owner has approved the framework, not the numbers). A flag is a prompt for review, not a decision.

| ID | Name | Provisional threshold | Round-001 | Round-002 batch-1 observation | Provisional flag |
|---|---|---|---|---|---|
| BL-ACC-01.1 | Upgrade necessity | paired pb1/never ≤ 3.0 and ≥ 1.5 | 4.80 (arbitrage logic) | median over logics 4.07 (range 3.46–4.97) at baseline. Capacity curves: linear 2.25–2.90, moderate 2.57–3.49, diminishing 1.55–2.01 | flag |
| BL-ACC-01.2 | Upgrade timing | median first-upgrade day ≥ 3 | Day 1 | Day 1 (all upgrading A1 arms; the non-hybrid `wc` arms Day 2) | flag |
| BL-ACC-01.3 | Leader margin | best/second median ≤ 1.5 | 1.28 | 1.031 (5 logics under pb1); 1.216 under never | within |
| BL-ACC-01.4 | Rank dominance | report only | 0.995 | inventory_optimizer first on 66% of seeds (pb1 logics) | report |
| BL-ACC-01.5 | Viable trading logics (same policy) | ≥ 4 of 5 within 0.5 × best | 3 agents (all upgraders) | pb1: 5/5; never: 5/5; eager: 5/5 | within |
| BL-ACC-01.6 | Commodity concentration | effective number ≥ 6, top share ≤ 30% | 8.57 / 23.2% | 9.42 / 21.2% (A1 pooled) | within |
| BL-ACC-01.7 | Unlock use / opportunity | best agent ≥ 0.5 per tier | tier 2: 0.66; tier 3: 1.13; tier 4: ≥ 3 (best agent) | best agent: tier 2 0.59, tier 3 0.79, tier 4 2.11 (D1, incl. exploration variants); default-exploration agents tier 2 0.17–0.34, tier 3 0.28–0.60 | within |
| BL-ACC-01.8 | Early-profit share | median ≤ 0.6 | 0.52 | 0.44 (A1 agents) | within |
| BL-ACC-01.9 | Loss-rounding immunity | review if ≥ 0.8 | 0.52 | not measured in batch-1 | not measured |
| BL-ACC-01.10 | Insurance EV | 0.95–1.02 | 0.969 | not measured in batch-1 | not measured |
| BL-ACC-01.11 | Day-60 valuation | held gain / NW ≤ 2% | 0.57% | 0.09% (max over A1 agents; no Day-60 buy variants in batch-1) | within |
| BL-ACC-01.12 | Severe setbacks | ≤ 5% below start cash | 0.0 | 0.0% below start; Day-10 p10 44 k–90 k | within |
| BL-ACC-01.13 | Skill gap | deferred | 146 (with local) | not measured in batch-1 | deferred |

**Reading the flags.**

- **.1 and .2 flag at baseline.** The upgrade advantage is 3.5–5.0× and the first upgrade is on Day 1, as expected after round-001.
- **The linear and moderate curves bring .1 into its review band** (2.0–3.5), and diminishing approaches the lower bound.
- **.5 is now met:** 5 of 5 logics under equal policy. Round-001's "3 viable" was an agent-population artifact.
- **.7 is met only with stronger exploration variants**, which cost net worth (§9). Under default exploration the best agent reaches 0.34 on tier 2.

## 12. Recommended candidates for C1

- **Capacity curves:** **linear** `[40,80,120,160]` and **moderate** `[40,70,120,200]`.
  - Both put the per-logic upgrade advantage at 2.3–3.5×, upgrades still win on every seed, the logic order is preserved and diversity is intact.
  - Top-trimmed is omitted as redundant: within 1–4% of moderate.
  - Diminishing and geometric 1.5 are not recommended for C1. Their advantage is ≤ 2.5× and they reshuffle strategy order; they remain informative as bounds.
- **Price levels:** tier-3/4 ×2 (52 k / 140 k) on each curve.
  - B2 shows this is the lever that spreads tier-3/4 timing (tier 4 at Day 15–18 instead of 7–9) while keeping upgrades attractive.
  - The tier-2 price stays at baseline (a weak lever in round-001).
- **Agents:** the B1 set plus working-capital arms (`arbitrage__wc`, `inventory_optimizer__wc`, `hybrid__wc`), so C1 can show whether timing and working capital start to matter.
- **Efficient design.** The ×1 price cells of linear and moderate are already measured in B1 on the same seeds (identical games for the 8 shared agents). So the revised C1 runs only the ×2 cells, and a small C1b adds the three `wc` arms at ×1.

## 13. Recommended revisions to D2

- **Keep both economy-side sets** (tier-2/3 market stock ×2; core hub B at producer price level K 0.80). D1 shows that agent exploration alone doesn't make the new goods worth more than tier-1 trades.
- **Add the best-performing exploration variant** (`inventory_optimizer__pb1__explore_bonus`, +4.0% in D1). This shows whether economy changes and moderate exploration combine.
- **Keep the rest unchanged:** baseline, 100 seeds, economy probes on (prices change in D2), experiment-local runtime `content_overrides` only, the content dataset untouched.
- **No tier-4 changes.**

## 14. Agent Lab extension: implementation and regression status

**Implementation.** Agent Lab 0.2.0 (commit `ec7e67508e38d7819025a62587b7cec3c38d5a34`, branch `upgrade-timing-keys`, tag `v0.2.0`). It was implemented separately from batch 1, which ran entirely on Agent Lab 0.1.0.

| Key | Default | Semantics |
|---|---|---|
| `upgrade_not_before_day` | 1 | Upgrades are considered only on days ≥ this value (and, as before, ≤ 54) |
| `upgrade_max_tier` | 4 | No upgrade to a tier above this value; the current tier comes from the agent's own public observation |

**Validation.** Construction raises `ValueError` for:

- an unknown `upgrade_policy`;
- a non-integer or boolean value, or a value out of range (day 1–60, tier 1–4);
- `never` combined with a non-default day or tier;
- `upgrade_max_tier` 1 with an upgrading policy;
- `upgrade_not_before_day` > 54 with an upgrading policy.

**Contracts.**

- No new agent classes, and no change to agent names, classes or per-agent versions.
- No privileged information: only the day and the agent's own tier from its observation are used.
- No randomness (the planner uses none).

**Tests.** 10 new targeted tests: defaults present and neutral; explicit defaults equal implicit; determinism; delays respected under `benefit`, `eager` and hybrid; tier caps; delay plus cap together; and validation, including boundary cases. The full Agent Lab suite passes: **44 tests OK (1 opt-in skipped)**, 34 of them pre-existing.

**Regression, game by game** (`scripts/analysis/regress_agent_lab.py` on branch `agent-lab-0.2.0`). Every finished run of all four archived round-001 stores was replayed with Agent Lab 0.2.0, using the stored agent name, configuration, engine seed, agent seed, parameter set and instrumentation:

| Archived store | Games | Identical | Regressions | Allowed differences only |
|---|---|---|---|---|
| baseline-characterization | 3,000 | 3,000 | 0 | `agent_lab_version` (3,000); the two new keys at their defaults (2,200 planner-agent records) |
| op-bal-07-ship-upgrades | 4,320 | 4,320 | 0 | the same (3,780) |
| op-bal-06-small-positions | 1,920 | 1,920 | 0 | the same (1,680) |
| op-eval-04-day60-valuation | 800 | 800 | 0 | the same (700) |
| **Total** | **10,040** | **10,040** | **0** | |

- **What "identical" covers.** Full records and instrumentation metrics are compared field by field. The only exclusions are wall-clock runtime, the version string and the two new configuration keys, and only when those keys are at their defaults.
- **Negative control.** A copy of a store with two tampered runs was replayed: both were reported with their field paths, and the other 798 matched.

**Balance Lab dependency update** (branch `agent-lab-0.2.0`, commit `867621b`, **not merged into main**):

- `deps.lock.json` pins Agent Lab `ec7e675` / 0.2.0.
- The pin-dependent tests now read the lock, and also require that specs pinned to other dependency versions are refused.
- The A2 draft targets 0.2.0 and dry-runs to plan `p-8ef3e561c65870b006d486a6` (1,400 games).
- Balance Lab suite on that branch: 39 tests OK (1 opt-in skipped).

**Not done (by instruction).** Agent Lab main still points at 0.1.0, Balance Lab main still pins 0.1.0, Flip-2 runs 0.1.0, and A2 has not been executed.

## 15. Flip-2 runtime, throughput, thermal behavior and storage

| Job | Launches | Games added | Job time (s) | Games/min | Battery °C (min–max) | SoC °C (mean / max) | Thermal modes | Throttled / cpufreq-capped samples | Cores (mean) | RSS max (MB) | Snapshot (MB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `r002-a1-1` | 1 | 2,600 | 3,031 | 51.5 | 23.0–24.2 | 39.0 / 41.0 | normal | 0 / 0 | 1.97 | 110.8 | 22.0 |
| `r002-b1-1` | 1 | 3,624 | 3,302 | 65.9 | 22.6–24.2 | 38.9 / 40.3 | normal | 0 / 0 | 1.97 | 113.9 | 31.0 |
| `r002-b1-2` | 1 | 1,776 | 1,629 | 65.4 | 22.4–25.0 | 38.4 / 43.4 | normal | 0 / 0 | 1.96 | 109.0 | 45.3 |
| `r002-b2-1` | 1 | 3,444 | 3,305 | 62.5 | 21.7–25.0 | 38.0 / 47.3 | normal | 0 / 0 | 1.96 | 111.2 | 29.6 |
| `r002-b2-2` | 1 | 156 | 175 | 53.4 | 23.8–23.8 | 36.9 / 37.5 | normal | 0 / 0 | 1.8 | 107.6 | 30.9 |
| `r002-d1-1` | 1 | 1,300 | 1,684 | 46.3 | 23.8–23.8 | 37.0 / 38.7 | normal | 0 / 0 | 1.96 | 108.3 | 11.2 |
| **Total** | | **12,900** | **13,127** | **59.0** | | | | | | | |

| Experiment | Estimated | Actual job time | Difference |
|---|---|---|---|
| r002-a1 | 0.84 h | 0.84 h | +0.2% |
| r002-b1 | 1.38 h | 1.37 h | -0.7% |
| r002-b2 | 0.99 h | 0.97 h | -2.4% |
| r002-d1 | 0.48 h | 0.47 h | -2.5% |
| **Total** | 3.69 h | 3.65 h | -1.2% |

- **Configuration.** As approved: Flip-2 only, 2 workers, `--max-seconds 3300`, class `secondary`, sequential through `scripts/flip/run_chain.sh` (`JOB_PREFIX=r002`). There were 6 jobs, each with 1 launch and rc 0.
  - B1 and B2 each needed a second job, which resumed the same device store (B1: 3,624 + 1,776; B2: 3,444 + 156).
  - No pause, drain, throttle, retry or harness error occurred; workers reported 0 s of throttle sleep.
- **Release.** `~/im/current` was switched to `bl-4b366b2` before A1 was submitted and was not changed during execution.
- **Thermal.** The battery stayed at 21.7–25.0 °C (throttle at 35 °C). Thermal mode was `normal` in all 888 samples, with no throttling and no cpufreq caps.
  - The SoC was mostly at 36.9–39.0 °C mean, with peaks of 41–43 °C.
  - In `r002-b2-1` two consecutive samples (30 s apart) read 45.7 and 47.3 °C while the job's CPU use was unchanged (1.85 cores) and the battery was at 22.7 °C. That is a short transient, possibly unrelated device activity. Outside the farm's battery-based policy, so no action was taken; it is reported as an observation.
- **Resources.** 1.80–1.97 cores (mean per job); RSS max 114 MB; memory and storage ample (207 GB free).
- **Storage.**
  - Device stores: 22 / 44 / 30 / 11 MB, 107 MB in total (8.3 KB per game; the round-002 plan estimated 7.7).
  - The farm job directories hold 166 MB, including superseded cumulative snapshots `r002-b1-1` (31 MB) and `r002-b2-1` (30 MB), until farm retention removes them.
  - After verified collection, merge and archive, the four device stores were moved to `~/im/state/.trash-round-002-batch-1/`. They were not deleted.
- **Other farm work.** Flip-1 was not touched. No other Flip-2 work was queued during the batch.

## 16. Proposed second execution batch (for approval)

| Order | Spec (draft) | Purpose | Games | Flip-2 time (2 workers) | Jobs | Storage | Needs |
|---|---|---|---|---|---|---|---|
| 1 | `r002-a2-upgrade-timing` (on branch `agent-lab-0.2.0`) | Cost-of-delay curve (first upgrade allowed from Day 5/10/20/30) and per-tier contribution (cap at tier 2/3) for arbitrage and hybrid logic | 1,400 | 0.53 h | 1 | 11 MB | Merge of the 0.2.0 dependency update, deployment of a 0.2.0 release to Flip-2 with portability and suite checks, and owner approval |
| 2 | `r002-c1-capacity-x-price` (revised) | Linear and moderate curves at tier-3/4 price ×2, 11 agents including `wc` arms | 3,300 | 0.86 h | 1 | 25 MB | Approval |
| 3 | `r002-c1b-capacity-wc` (new, small) | `wc` arms on linear and moderate at baseline prices (pairs with B1) | 900 | 0.28 h | 1 | 7 MB | Approval |
| 4 | `r002-d2-unlock-economy` (revised) | Tier-2/3 stock ×2 and core hub K 0.80, 6 agents including the best exploration variant | 2,100 | 0.60 h | 1 | 16 MB | Approval (content overrides already approved in principle) |
| | **Total** | | **7,700** | **≈ 2.3 h** | **4** | **≈ 59 MB** | |

- **Estimates** use the round-001-calibrated model and Mac smoke-seed timing (§7–8 of the plan). Batch 1's actual job time came out within 1.2% of its estimate.
- **Seeds** stay exploratory 2000–2099.
- **Sequence:** C1 → C1b → D2 can start without Agent Lab 0.2.0. A2 needs the 0.2.0 release deployed first, and must not overlap with them, because deployment changes the device release.

## 17. Result stores, hashes and reproduction

| Store | Location | sha256 | Bytes | Runs |
|---|---|---|---|---|
| r002-a1-upgrade-policy | `~/Archives/industrial-merchant/balance-lab/round-002-batch-1/stores/r002-a1-upgrade-policy.sqlite` | `ed6166622b550e9823059c9a14c73b75c3d4ef02e419f75ed60de07097abdcc6` | 22,020,096 | 2,600 |
| r002-b1-capacity-curves | `~/Archives/industrial-merchant/balance-lab/round-002-batch-1/stores/r002-b1-capacity-curves.sqlite` | `4fe53d712e4f4e5591a6c237d7f733e4a8231aa98ace001d78357cdc8c5d3c53` | 45,281,280 | 5,400 |
| r002-b2-tier34-price | `~/Archives/industrial-merchant/balance-lab/round-002-batch-1/stores/r002-b2-tier34-price.sqlite` | `96057a138cebec7320761bab024906c6fc102bd70ec01542801e4f08ca9340b1` | 30,912,512 | 3,600 |
| r002-d1-unlock-exploration | `~/Archives/industrial-merchant/balance-lab/round-002-batch-1/stores/r002-d1-unlock-exploration.sqlite` | `222b2afd1817a04b7a6870b9f179e058b82744afa2e5b7eac38e23eae4721773` | 11,223,040 | 1,300 |

- **Archive.** Consistent SQLite snapshots (online backup API) with `SHA256SUMS` in `~/Archives/industrial-merchant/balance-lab/round-002-batch-1/stores/`. Each is identical game for game to the Mac reference runs `runs/<spec>-mac/`.
- **Per-game exports.** `runs.jsonl` (93 MB) is in `.../round-002-batch-1/runs-jsonl/` with `SHA256SUMS`; it is not committed (STORAGE_AND_RETENTION §3).
- **Operations logs.** Chain log, merge reports, `farm queue show` outputs and device samples are in `.../round-002-batch-1/ops-logs/`.
- **Collected job results.** In `~/HuggingFaceFarm/results/r002-*/out/`, sha256-verified by `farm queue collect`:
  - `r002-a1-1`: snapshot `2d93a4a2e9baa5f571d49339f803fcce59fcf321321c407068438a40c2994d5e`
  - `r002-b1-1`: snapshot `8255fd655f5041e1e903dd4c87a2e87282917720f78a88fbd6e8be64fc060260`
  - `r002-b1-2`: snapshot `c665804f6f3b44bc4b9ecfe62c1c61808a97f0eae7acdd1d0c0bb3ce96f397e7`
  - `r002-b2-1`: snapshot `d1d14a260b2f4d0300b0033a31d4aa46f26ca77fa630796e45de083936cd9735`
  - `r002-b2-2`: snapshot `a16996b153d8000b1cf2523b7858a8544dcc15704dad66ea1375205c73cdf125`
  - `r002-d1-1`: snapshot `81b3ab4397df4e7b0fdb4952026f8834a1894d11a81eece10b11666d7cfcd2b5`

**Reproduce** with the pinned dependencies:

```bash
python3 -m im_balance_lab run specs/<spec>.json --state runs/<dir>
```

```bash
python3 scripts/analysis/compare_stores.py runs/<dir>/state.sqlite <archived store>
```

```bash
python3 scripts/analysis/round002.py <out> --stores <dir with <experiment>-flip2/state.sqlite>
```

The analysis is deterministic, including the replays and the bootstrap.

## Files

| Path | Contents |
|---|---|
| `README.md` | This report |
| `analysis.json` | Every statistic quoted here, from `scripts/analysis/round002.py` |
| `ops.json` | Per-job Flip-2 operations |
| `verify-plans.json` | The pre-submission verification record (identical on the Mac and Flip-2) |
| `figures/` | Plots |
| `<experiment>/` | The `im_balance_lab round` record per experiment. Per-game `runs.jsonl` is archived outside git. |
