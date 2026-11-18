# Round-001: exploratory baseline and priority investigations

| | |
|---|---|
| Round ID | `round-001` (previous round: none) |
| Date | 2026-11-18 |
| Status | **Exploratory evidence only.** No parameter, rule, content or agent changes were made or adopted. Owner review is required before round-002. |
| Acceptance criteria | `BL-ACC-01` (Balance Lab-local, provisional diagnostic framework). The engine open-parameter register is unchanged. The thresholds in `registry/acceptance_provisional.json` are reported as **provisional** flags only. |
| Seeds | Exploratory set only (engine seeds from 1000). No held-out seeds were used. |
| Executed on | Flip-2, 2 workers, bounded jobs of ≤ 3,300 s through the existing Flip Farm scheduler. Results were merged on the Mac. A full Mac reference run of every experiment is identical game for game. |

**Hypothesis.** The priority investigations OP-BAL-07, OP-BAL-06 and OP-EVAL-04/OP-BAL-05, together with a full baseline characterization, show whether the current baseline has:

- dominant or mandatory strategies;
- mechanical exploits in accident losses or Day-60 cargo valuation;
- concentrated commodity, country or route use;

and give the empirical distributions needed to propose `BL-ACC-01` thresholds.

**Decision.** None. This round only gathers evidence. Candidate changes (§13) and threshold proposals (§14) are for owner review.

| Execution summary | |
|---|---|
| Games | 10,040 planned, 10,040 completed, 0 failed, 0 incomplete |
| Flip-2 jobs | 5 bounded jobs, 2.35 h of job time, 71.2 games/min overall |
| Reproducibility | Every Flip-2 game identical to a full Mac reference run (10,040 of 10,040 games: plan IDs, statuses, net worth, Agent Lab records and instrumentation; only wall-clock runtimes differ) |
| Thermal | battery 23.0–25.4 °C, SoC max 42.6 °C, thermal mode normal throughout, no throttling |

## 1. Experiment specifications and dependency versions

| Experiment | Spec (unchanged approved template) | Spec sha256 | Plan ID | Sets × agents × seeds (+ probes) | Games |
|---|---|---|---|---|---|
| Baseline characterization | `specs/baseline-characterization.json` | `7163e78e6c8bc36b5489c2dcb5fe35132b2d1e01de61aaed3ba05f0f53b400b1` | `p-be88377462ff013f5f32b577` | 1 × 14 × 200 (+200) | 3,000 |
| OP-BAL-07 ship upgrades | `specs/op-bal-07-ship-upgrades.json` | `7e42e6aebd206276157177c951c371ed9f99558e3f98c90745bc8f6be0b234da` | `p-87acf2025516dd2fb9b12be4` | 9 × 7 × 60 (+540) | 4,320 |
| OP-BAL-06 small positions | `specs/op-bal-06-small-positions.json` | `4ff93d86c4153d4d10917d35ac53f0e85db17460b9dfb3f405c0e21965cb4b11` | `p-070e3c58fb7dd8684fdf2f8d` | 4 × 7 × 60 (+240) | 1,920 |
| OP-EVAL-04 / OP-BAL-05 Day-60 valuation | `specs/op-bal-05-op-eval-04-day60-valuation.json` | `4d27270c3e0e13ca3dfdb6d175c04161c2284852050f75d678667e865291aab1` | `p-d907d8dcfe0d67c57b8f4eb2` | 1 × 7 × 100 (+100) | 800 |
| **Total** | | | | | **10,040** |

- **Seed sets.** Exploratory, contiguous engine seeds: 1000–1199 (baseline), 1000–1059 (OP-BAL-07, OP-BAL-06) and 1000–1099 (OP-EVAL-04).
- **Pairing.** Every comparison is paired on the same engine seed.
- **Aliases.** In both grids, the grid point equal to the baseline was rejected as an alias (start cash 5,000 / tier-2 price 9,000 in OP-BAL-07; accident probability 0.04 / loss rate 0.25 in OP-BAL-06). It is represented by the `baseline` set, not run twice.

| Dependency | Version | Commit / fingerprint |
|---|---|---|
| Engine | 0.3.0, content 1.0.3, RNG `im-rng-1` | `6cecf127da334d58f899dff865d5860c98337513`; source `9e03a269c20a9dc7e9c6f4125cb7ff4b1e74a454765be986dc9a4ed7b98cb391` |
| Agent Lab | 0.1.0, record schema 1.0 | `55dc337d7c9519cc33bf4ce57a581a681e560e38`; source `cad0ccbac8a00448417e1513c1480083cc834091a7132aeef915e7228f61c6e0` |
| Balance Lab | 0.1.0 (Flip-2 release `bl-8e430e0`) | `8e430e0887c5c833b94d6e647f3884fdca68a680` |
| Baseline config fingerprint | | `773482c1309730584937bce4adf846631c9ff9578dc4e6aae94ef34d7fe6a3b3` |

Per-set configuration fingerprints, parameter values and resolved overrides are in each experiment's `params.json` and `manifest.json`. Overrides are experiment-local. The engine baseline configuration was not modified.

## 2. Planned, completed, failed and incomplete games

| Experiment | Planned | Completed | Incomplete | Failed | Harness errors | Integrity |
|---|---|---|---|---|---|---|
| Baseline characterization | 3,000 | 3,000 | 0 | 0 | 0 | ok |
| OP-BAL-07 ship upgrades | 4,320 | 4,320 | 0 | 0 | 0 | ok |
| OP-BAL-06 small positions | 1,920 | 1,920 | 0 | 0 | 0 | ok |
| OP-EVAL-04 Day-60 valuation | 800 | 800 | 0 | 0 | 0 | ok |
| **Total** | **10,040** | **10,040** | 0 | 0 | 0 | |

No run was failed, incomplete or retried. No failure records exist, so there were none to preserve (the `failures` table is empty in every store).

## 3. Agent-level baseline performance

![Baseline net worth](figures/baseline_net_worth.svg)

| Agent | Median net worth | 95% CI (median) | p10 | p90 | IQR / median | Mean rank (of 14) | Rank-1 share | Paired ratio vs arbitrage (median [95% CI]) | Wins vs arbitrage |
|---|---|---|---|---|---|---|---|---|---|
| hybrid | 1,553,300 | 1,526,326–1,581,312 | 1,405,172 | 1,697,400 | 0.11 | 1.00 | 0.995 | 6.089 [5.987, 6.217] | 200/200 |
| growth | 1,212,154 | 1,202,158–1,228,873 | 1,094,962 | 1,347,221 | 0.10 | 2.02 | 0.005 | 4.767 [4.688, 4.828] | 200/200 |
| aggressive | 1,082,865 | 1,066,052–1,096,762 | 984,693 | 1,192,379 | 0.10 | 2.97 | 0.000 | 4.231 [4.133, 4.327] | 200/200 |
| inventory_optimizer | 454,504 | 445,312–465,273 | 399,775 | 519,399 | 0.14 | 4.00 | 0.000 | 1.774 [1.729, 1.819] | 200/200 |
| route_optimizer | 304,195 | 297,421–311,151 | 259,703 | 354,939 | 0.17 | 5.51 | 0.000 | 1.194 [1.170, 1.210] | 172/200 |
| news | 257,075 | 251,442–264,165 | 217,420 | 315,958 | 0.21 | 7.01 | 0.000 | 1.004 [1.001, 1.009] | 117/200 |
| arbitrage | 255,063 | 251,161–260,521 | 216,087 | 306,193 | 0.16 | 7.25 | 0.000 | 1 (reference) | – |
| trend | 250,180 | 245,582–255,327 | 217,955 | 297,142 | 0.15 | 7.73 | 0.000 | 0.985 [0.976, 1.000] | 86/200 |
| lifestyle | 247,720 | 242,061–253,519 | 209,915 | 297,430 | 0.17 | 8.20 | 0.000 | 0.979 [0.976, 0.982] | 43/200 |
| conservative | 231,873 | 227,369–235,791 | 201,476 | 264,288 | 0.15 | 9.31 | 0.000 | 0.899 [0.883, 0.909] | 30/200 |
| diversified | 181,035 | 177,544–185,854 | 159,864 | 205,968 | 0.15 | 10.96 | 0.000 | 0.716 [0.693, 0.728] | 2/200 |
| local | 10,529 | 9,986–11,136 | 7,526 | 14,463 | 0.36 | 12.05 | 0.000 | 0.041 [0.039, 0.043] | 0/200 |
| passive | 7,280 | 7,280–7,280 | 7,280 | 7,280 | 0.00 | 12.95 | 0.000 | 0.029 [0.028, 0.029] | 0/200 |
| random | 1,541 | 1,129–1,787 | -1,047 | 4,139 | 1.68 | 14.00 | 0.000 | 0.006 [0.005, 0.007] | 0/200 |

200 seeds per agent, plus 200 economy probes. Starting cash is 5,000.

Shared-seed ranking: on every one of the 200 seeds, each agent is ranked by final net worth among all 14 agents, and the table reports the mean rank.

![Baseline ranks](figures/baseline_rank.svg)

![Baseline trajectories](figures/baseline_trajectory.svg)

**Observations (statistical):**

- **Agent families.** Final net worth falls into three well-separated groups.
  1. The three ship-upgrading agents: hybrid, growth and aggressive, at 1.08–1.55 M.
  2. The non-upgrading traders: inventory optimizer 0.45 M, then route optimizer, news, arbitrage, trend, lifestyle, conservative and diversified at 0.18–0.30 M.
  3. The baseline agents: local, passive and random, all below 11 k.
- **Rankings are almost deterministic.** Hybrid is first on 199 of 200 seeds (99.5%), and growth, aggressive and inventory optimizer hold ranks 2, 3 and 4 on almost every seed.
- **Between-seed dispersion is small.** Interquartile range over median is 0.10–0.21 for every non-baseline agent, so seed luck changes outcomes by roughly ±10% around the median, never the ordering of the families.
- **Paired against arbitrage:**
  - Route optimizer is +19% (wins on 172 of 200 seeds) and inventory optimizer +77% (200/200).
  - News and trend are within ±1.5% (news +0.4%, p = 0.006; trend −1.5%, p = 0.056).
  - Lifestyle is −2.1%, conservative −10% and diversified −28%.
- **No financial distress.** Not one of the 2,200 non-baseline runs ended below starting cash (severe-setback share 0.0). Only random does (97% of runs).

**Design judgment.**

- Hybrid's lead over growth (median ratio 1.28) is the intended skill ceiling: hybrid combines route, arbitrage, upgrade and insurance components.
- The 4–6× gap between the upgrading and non-upgrading families is not a trading-skill difference. It is almost entirely the ship-upgrade decision, as the growth versus growth_noupgrade ablation shows (§4).
- The skill-gap ratio (hybrid / local, 146×) is inflated by `local`, which is a deliberately weak stand-in for an inexperienced player (KNOWN_ISSUES).

## 4. Ship upgrade timing and capital compounding (OP-BAL-07)

Investigation question: are early upgrades and capital compounding so strong that immediate upgrading is effectively mandatory?

The grid varies start cash (2,500 / 5,000 / 10,000) and the tier-2 ship price (9,000 baseline / 18,000 / 36,000). There are 60 matched seeds per cell.

**Ablation.** `growth_noupgrade` is the growth agent with upgrades disabled: identical trading logic, no upgrades.

![Upgrade value](figures/op_bal_07_upgrade_value.svg)

| Start cash | Tier-2 price | growth median | growth / growth_noupgrade [95% CI] | growth first upgrade (median day) | growth vs baseline cell | hybrid median | hybrid vs baseline cell | hybrid first upgrade | growth_slow_payback / growth | slow-payback runs upgrading |
|---|---|---|---|---|---|---|---|---|---|---|
| 2,500 | 9,000 | 1,169,074 | 4.73 [4.65, 4.87] | 2 | 0.974 | 1,528,511 | 0.979 | 1 | 1.000 | 100% |
| 2,500 | 18,000 | 1,142,698 | 4.58 [4.50, 4.63] | 4 | 0.937 | 1,456,989 | 0.933 | 2 | 1.000 | 100% |
| 2,500 | 36,000 | 1,080,664 | 4.35 [4.21, 4.43] | 7 | 0.892 | 1,349,194 | 0.883 | 5 | 0.240 | 27% |
| 5,000 | 9,000 (baseline) | 1,215,647 | 4.80 [4.70, 4.93] | 1 | 1 (baseline) | 1,543,589 | 1 (baseline) | 1 | 1.000 | 100% |
| 5,000 | 18,000 | 1,159,826 | 4.62 [4.49, 4.71] | 3 | 0.966 | 1,474,708 | 0.976 | 2 | 1.000 | 100% |
| 5,000 | 36,000 | 1,107,223 | 4.38 [4.29, 4.49] | 7 | 0.919 | 1,394,728 | 0.905 | 5 | 0.246 | 35% |
| 10,000 | 9,000 | 1,261,160 | 4.93 [4.76, 5.04] | 1 | 1.030 | 1,597,298 | 1.025 | 1 | 1.000 | 100% |
| 10,000 | 18,000 | 1,225,384 | 4.77 [4.62, 4.93] | 2 | 1.000 | 1,539,616 | 0.998 | 1 | 1.000 | 100% |
| 10,000 | 36,000 | 1,163,105 | 4.54 [4.36, 4.63] | 6 | 0.950 | 1,444,548 | 0.939 | 4 | 0.232 | 30% |

Median paired ratios over 60 matched seeds. "vs baseline cell" pairs the same agent and seed against the start cash 5,000 / tier-2 price 9,000 set.

![First upgrade day](figures/op_bal_07_first_upgrade_day.svg)

### Baseline mechanics, measured

- **Capacity** doubles at each tier: 40 → 80 → 160 → 320.
- **Trade-in.** The trade-in credit is the current ship value.
  - Tier-2 upgrade: costs 6,000 against a 9,000 price (the 3,000 tier-1 value is credited).
  - Typical tier-3 upgrade: about 17.2 k against 26 k.
  - Typical tier-4 upgrade: about 44.4 k against 70 k.
  - So trade-in covers about 33–37% of each step.
- **Speed.** All three upgrade agents reach tier 2 on Day 1, tier 3 by Day 2–4 and tier 4 by Day 7–9.
  - Median payback (upgrade cost / change in daily net-worth gain): hybrid 6.1 days, growth 7.8, aggressive 12.4. The payback is noisy over a 3-day window.
  - Buy volume rises 1.22–1.55× in the three days after an upgrade.
- **Capital requirement.** At start cash 5,000:
  - aggressive borrows up to 13.3 k (3.3 k interest);
  - hybrid borrows up to 6.6 k (1.6 k interest);
  - growth upgrades without debt.

### Findings

| Question | Evidence | Strength |
|---|---|---|
| Is upgrading effectively mandatory? | **Yes.** Upgrading multiplies the growth agent's final net worth by 4.35–4.93× (paired median ratio, 95% CIs within ±0.15). This holds in all 9 cells. Upgrading wins on 60 of 60 seeds in every cell. | Strong (540 paired games; consistent with the 4.2–6.1× family gap in §3) |
| Is the effect sensitive to the tier-2 price? | **Weakly.** Quadrupling the tier-2 price (9 k → 36 k) delays growth's first upgrade from Day 1 to Day 6–7. It reduces final net worth by only 5–11% (growth 0.89–0.95×, hybrid 0.88–0.94× vs baseline, all CIs exclude 1). The upgrade advantage falls only from +380% to +338% at baseline cash. | Strong |
| Is the effect sensitive to starting cash? | **Weakly.** At equal tier-2 price, halving start cash (2,500) delays the first upgrade by at most 1 day and costs 2–5%. Doubling it (10,000) adds 2–4%. | Strong |
| Is there a cost to waiting? | `growth_slow_payback` (payback threshold 3.0 days) is identical to growth at tier-2 prices 9 k and 18 k. At 36 k it mostly never upgrades (65–73% of runs stay at tier 1) and ends at **0.22–0.25×** growth's net worth. | Strong. Waiting is not a viable alternative; never upgrading is the dominant mistake. |
| Is immediate upgrading penalized anywhere? | No. Not one seed in any cell shows the no-upgrade ablation ahead. | Strong |

**Interpretation (design judgment).**

- Ship upgrades are the single dominant strategic lever in the current baseline. A player who never upgrades finishes at about 21% of an otherwise identical player who does.
- The tier-2 price is not a meaningful brake: tier 2 is affordable on Day 1 through trade-in, the 5,000 loan and the first sales. The compounding comes from the doubling capacity of tiers 3 and 4, which this grid did not vary.
- This is a **mechanical dominance** rather than an exploit: it works through intended rules.
- Whether a mandatory early upgrade is acceptable is a design decision. The evidence only shows that today it is mandatory, insensitive to the tier-2 price and to starting cash.

**Limitations.**

- **No delayed-upgrade agent** exists (KNOWN_ISSUES). The slow-payback variant only shows the cost of a late or absent upgrade at high prices; a genuine "upgrade at Day N" sweep is needed to measure the cost of delay.
- **Only the tier-2 price is varied.** Tier-3/4 prices and capacities, the main compounding drivers, need the existing `a-ship-capacity-x-price` template or a follow-up one-factor grid.
- **No Day-1 payback baseline.** Payback is undefined for Day-1 upgrades, because there is no "before" window. `upgrades_without_measurable_gain` counts these.

## 5. Small-position accident losses (OP-BAL-06)

Accident loss rule (OP-INS-03, structural, unchanged): each commodity held loses `floor(quantity × loss_rate)` units.

- At the baseline loss rate 0.25, any position of **≤ 3 units** loses nothing.
- At 0.5, a position of ≤ 1 unit loses nothing.

The grid varies the accident probability (0.04 baseline / 0.15) and the loss rate (0.25 baseline / 0.5). There are 60 matched seeds per cell.

![Loss rate](figures/op_bal_06_loss_rate.svg)

| Set (accident p / loss rate) | Agent | Median net worth | vs arbitrage (paired ratio) | Units lost per 1,000 bought | Loss value at cost (mean) | Premiums / compensation (mean) | vs baseline set (paired ratio) |
|---|---|---|---|---|---|---|---|
| 0.04 / 0.25 (baseline) | arbitrage | 256,696 | 1 | 11.3 | 5,544 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | inventory_optimizer | 447,220 | 1.742 | 11.6 | 14,794 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | div_frac20 | 182,580 | 0.711 | 14.3 | 7,673 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | div_units3 | 122,937 | 0.479 (paired 0.474) | 0.0 | 0 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | div_units1 | 47,973 | 0.187 (paired 0.187) | 0.0 | 0 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | conservative | 231,873 | 0.903 | 12.0 | 6,104 | 12,786 / 4,884 | – |
| 0.04 / 0.25 (baseline) | cons_uninsured | 238,467 | 0.929 | 12.0 | 6,244 | 0 / 0 | – |
| 0.04 / 0.25 (baseline) | *insured vs uninsured* | | conservative / cons_uninsured paired 0.969 [0.965, 0.973], insured better on 6/60 seeds | | | | |
| 0.04 / 0.5 | arbitrage | 249,637 | 1 | 22.7 | 11,336 | 0 / 0 | 0.972 |
| 0.04 / 0.5 | inventory_optimizer | 431,658 | 1.729 | 23.9 | 30,920 | 0 / 0 | 0.963 |
| 0.04 / 0.5 | div_frac20 | 171,444 | 0.687 | 28.4 | 15,768 | 0 / 0 | 0.953 |
| 0.04 / 0.5 | div_units3 | 111,546 | 0.447 (paired 0.451) | 19.8 | 8,727 | 0 / 0 | 0.916 |
| 0.04 / 0.5 | div_units1 | 47,973 | 0.192 (paired 0.190) | 0.0 | 0 | 0 / 0 | 1.000 |
| 0.04 / 0.5 | conservative | 229,886 | 0.921 | 24.1 | 12,399 | 12,857 / 9,919 | 0.988 |
| 0.04 / 0.5 | cons_uninsured | 230,224 | 0.922 | 24.1 | 12,460 | 0 / 0 | 0.971 |
| 0.04 / 0.5 | *insured vs uninsured* | | conservative / cons_uninsured paired 0.984 [0.980, 0.989], insured better on 14/60 seeds | | | | |
| 0.15 / 0.25 | arbitrage | 234,902 | 1 | 42.1 | 21,593 | 0 / 0 | 0.919 |
| 0.15 / 0.25 | inventory_optimizer | 397,640 | 1.693 | 42.5 | 54,716 | 0 / 0 | 0.896 |
| 0.15 / 0.25 | div_frac20 | 158,053 | 0.673 | 50.7 | 28,000 | 0 / 0 | 0.881 |
| 0.15 / 0.25 | div_units3 | 122,937 | 0.523 (paired 0.516) | 0.0 | 0 | 0 / 0 | 1.000 |
| 0.15 / 0.25 | div_units1 | 47,973 | 0.204 (paired 0.203) | 0.0 | 0 | 0 / 0 | 1.000 |
| 0.15 / 0.25 | conservative | 224,856 | 0.957 | 44.3 | 23,402 | 12,951 / 18,722 | 0.958 |
| 0.15 / 0.25 | cons_uninsured | 219,375 | 0.934 | 44.3 | 23,531 | 0 / 0 | 0.902 |
| 0.15 / 0.25 | *insured vs uninsured* | | conservative / cons_uninsured paired 1.024 [1.020, 1.028], insured better on 54/60 seeds | | | | |
| 0.15 / 0.5 | arbitrage | 207,479 | 1 | 84.1 | 42,964 | 0 / 0 | 0.808 |
| 0.15 / 0.5 | inventory_optimizer | 321,192 | 1.548 | 86.0 | 114,464 | 0 / 0 | 0.726 |
| 0.15 / 0.5 | div_frac20 | 130,778 | 0.630 | 97.6 | 57,930 | 0 / 0 | 0.712 |
| 0.15 / 0.5 | div_units3 | 89,962 | 0.434 (paired 0.420) | 68.3 | 31,406 | 0 / 0 | 0.726 |
| 0.15 / 0.5 | div_units1 | 47,973 | 0.231 (paired 0.226) | 0.0 | 0 | 0 / 0 | 1.000 |
| 0.15 / 0.5 | conservative | 211,837 | 1.021 | 88.6 | 48,422 | 13,110 / 38,738 | 0.916 |
| 0.15 / 0.5 | cons_uninsured | 185,824 | 0.896 | 88.0 | 48,456 | 0 / 0 | 0.789 |
| 0.15 / 0.5 | *insured vs uninsured* | | conservative / cons_uninsured paired 1.131 [1.113, 1.152], insured better on 60/60 seeds | | | | |

"vs arbitrage" is the ratio of medians; the paired median ratio is given where the spec defines the comparison. 60 matched seeds per cell.

### Findings

| Question | Evidence | Strength |
|---|---|---|
| Does the rounding effect exist? | **Yes, exactly as the rule predicts.** `div_units1` (≤ 1 unit per commodity) loses **zero** units in all 4 cells. `div_units3` loses zero at loss rate 0.25 and starts losing at 0.5 (19.8–68.3 per 1,000 bought). Every other agent loses 11–14 units per 1,000 at baseline, rising to 84–98 at 0.15/0.5. | Deterministic, confirmed |
| Does splitting give disproportionate protection? | **No, at current scale.** The protection is real but costs far more than it saves. `div_units3` ends at 0.42–0.52× arbitrage and `div_units1` at 0.19–0.23× (60/60 seeds lost in every cell). Arbitrage's total accident loss at baseline is only 5.5 k (2.2% of its net worth). The cap limits ship use: `div_units1` buys 146 k of volume against arbitrage's 518 k. | Strong |
| Fraction-based diversification? | `div_frac20` (≤ 20% of cargo per commodity) loses **more** per unit bought (14.3 vs 11.3 per 1,000) and ends at 0.71× arbitrage. Holding many mid-sized positions spreads cargo over more `floor()` steps without avoiding them. | Strong |
| Insurance value | At baseline, insurance has negative expected value for the conservative agent: 12.8 k premiums against 4.9 k compensation, giving **−3.1%** net worth versus the uninsured variant (54/60 seeds worse). It breaks even near accident probability 0.04 / loss rate 0.5 (−1.6%). It pays off clearly at 0.15 / 0.25 (+2.4%) and 0.15 / 0.5 (+13%, 60/60 seeds). | Strong |
| Sensitivity of losses | Losses scale with both factors: arbitrage −3% (0.04/0.5), −8% (0.15/0.25) and −19% (0.15/0.5) against baseline. At 0.15/0.5 the inventory optimizer loses 114 k of cargo value per run. | Strong |

**Interpretation (design judgment).**

- The `floor()` rounding gives small positions complete immunity. In the tested strategies this is a **real but non-dominant mechanical advantage**: the capacity cost of tiny positions overwhelms the protection by an order of magnitude.
- **Unconfirmed risk:** it could matter for a strategy that holds many sub-threshold positions *in addition to* a large core position, or that uses tiny positions only during risky moves. No such agent exists, so this is untested.
- Baseline insurance is mildly negative-EV for the agents that buy it. That is consistent with intended "insurance as protection against variance", but it is a candidate for review together with `c-accident-x-premium`.

**Limitations.**

- No agent combines a large core position with sub-threshold satellite positions, or adapts position sizes to accident risk.
- Hybrid, the strongest agent and a heavy insurance buyer (150 k premiums, 62 k compensation), was not part of this grid.

## 6. Final cargo valuation (OP-EVAL-04 / OP-BAL-05)

Question: does buying cargo below the Day-60 cross-country mean, and holding it, give excessive guaranteed gains?

The experiment runs one baseline set with 100 seeds. The variants are:

- the arbitrage agent with different Day-60 policies: hold, sell all, buy 5% below its known mean, buy 15% below;
- hybrid with and without the buy-5% policy.

![Day-60 paired differences](figures/op_eval_04_paired.svg)

| Agent | Median net worth | Mean net worth | Mean cargo value at Day 60 | Cargo share of net worth (median) | Held-value gain at scoring mean (mean / p90) | Held gain / net worth (mean) |
|---|---|---|---|---|---|---|
| arbitrage | 254,186 | 259,229 | 98 | 0.00% | 18 / 0 | 0.01% |
| arb_d60_sellall | 254,200 | 259,063 | 26 | 0.00% | 6 / 0 | 0.00% |
| arb_d60_hold | 250,456 | 254,111 | 5,242 | 1.92% | 1,128 / 2,491 | 0.44% |
| arb_d60_buy5 | 256,594 | 259,837 | 5,055 | 1.73% | 1,114 / 1,802 | 0.43% |
| arb_d60_buy15 | 256,283 | 259,821 | 4,929 | 1.67% | 1,096 / 1,802 | 0.42% |
| hybrid | 1,546,956 | 1,550,245 | 10,573 | 0.43% | 662 / 3,312 | 0.04% |
| hyb_d60_buy5 | 1,548,031 | 1,554,828 | 53,094 | 3.30% | 8,789 / 13,765 | 0.57% |

| Comparison | Mean paired difference [95% CI] | Median paired ratio [95% CI] | a wins / b wins | Sign test p |
|---|---|---|---|---|
| arb_d60_buy15 vs arbitrage | 592 [131, 1,032] | 1.0033 [1.0018, 1.0045] | 80 / 20 | < 1e-6 |
| arb_d60_buy5 vs arbitrage | 608 [151, 1,033] | 1.0033 [1.0018, 1.0043] | 80 / 20 | < 1e-6 |
| arb_d60_hold vs arb_d60_sellall | -4,952 [-5,534, -4,362] | 0.9840 [0.9817, 0.9857] | 0 / 100 | < 1e-6 |
| hyb_d60_buy5 vs hybrid | 4,583 [2,646, 6,439] | 1.0028 [1.0017, 1.0040] | 73 / 27 | 5e-06 |

100 matched seeds.

### Findings

| Question | Evidence | Strength |
|---|---|---|
| Is the Day-60 valuation exploitable for large gains? | **No, with public information.** Buying 5% or 15% below the agent's own known mean adds **+0.33%** for arbitrage (+600 mean; 95% CI +130 to +1,030; 80/100 seeds) and **+0.28%** for hybrid (+4.6 k, CI +2.6 k to +6.4 k; 73/100 seeds). | Strong (effect small but statistically clear) |
| How much net worth comes from valuation? | The held-value gain (scoring value minus cost of cargo still held at Day 60) is 1.1 k for the arbitrage buy variants and 8.8 k for `hyb_d60_buy5`. That is **0.4–0.6% of net worth**, with cargo at 1.7–3.3% of final net worth. | Strong |
| Liquidation versus holding | Holding Day-60 cargo is **worse** than selling it: `arb_d60_hold` versus `arb_d60_sellall` is −5.0 k (−1.6%; 100/100 seeds). The final valuation is therefore not more generous than selling at the market on the last day. | Strong |
| Do final valuation differences dominate ordinary trading profit? | No. Valuation-related effects are below 1% of net worth in every variant, against realized trading profits of 0.25–1.7 M. | Strong |

**Interpretation.** In this round, Day-60 valuation is a minor, legitimate end-game optimization, not an exploit. Profitable final-day trades exist but are small.

**Limitation.** All variants use only public information (their own observed "known mean"). The upper bound of a player who knows the exact scoring mean needs the **oracle agent**, which is deferred. The true gains per held line are recorded in instrumentation (`held_value_gain`), but no strategy optimizes against them. This finding is therefore resolved only for public-information play.

## 7. Commodity, country and route concentration

![Commodity share](figures/baseline_commodity_share.svg)

| Indicator (baseline, all agents pooled) | Value | Provisional flag |
|---|---|---|
| Commodity effective number (1/HHI of buy volume) | **8.57** (HHI 0.117) | ≥ 6: pass |
| Largest commodity shares of buy volume | LNG 23.2%, AI accelerators 15.2%, crude oil 12.5%, electric vehicles 10.6%, memory chips 4.9%, industrial robots 4.8%, AI servers 4.4% | – |
| Country effective number (1/HHI of visits) | **3.63** | ≥ 3: pass |
| Country visits | A 35%, B 25%, C 30%, D 5% (unlocks Day 31), E 3% (Day 41), F 2.5% (Day 51) | – |
| Route effective number / top route share | 8.19 / 20.4% | – |
| Buy volume by commodity unlock tier | tier 1: 93.8%, tier 2: 1.2%, tier 3: 1.8%, tier 4: 3.2% | – |
| Share of buy volume on newly unlocked goods, by game tier | Days 31–40: tier-2 goods 3.1%. Days 41–50: tier-3 goods 5.6%, tier-2 1.9%. Days 51–60: **tier-4 goods 19.3%**, tier-3 5.5%, tier-2 2.0% | – |
| Realized profit per unit bought (top) | power transformers 202 (tier 4), chipmaking equipment 199 (tier 4), wind turbines 127 (tier 3), electric vehicles 96, AI accelerators 79 … LNG 61, crude oil 39 | – |
| Share of realized profit earned on Days 1–30 (median, non-baseline agents) | 0.52 | ≤ 0.6: pass |

**Findings.**

- **Concentration is moderate.** No single commodity exceeds a quarter of all buy volume, and routes are spread (8 effective routes).
- **Unlocks are under-used.** Tier-2 and tier-3 commodities (lithium, tungsten/antimony, rare-earth magnets, nickel, wind turbines, coal) together carry only 3% of buy volume. Tier-4 goods are the most profitable per unit and take 19% of volume in their 10-day window.
  - This is a **moderate-strength** signal that tier-2/3 unlocks add little strategic opportunity under current prices and spreads.
  - Part of it is agent behavior: the agents rank opportunities by spread × capacity and do not plan around unlocks.
- **Late countries are rarely visited.** Countries D–F take 11% of visits, partly because they unlock late.
- Comparison of early, middle and late trading: tier-1 goods remain 73% of buy volume even in Days 51–60.

## 8. Financial, risk-management and lifestyle metrics

| Metric (baseline) | Finding |
|---|---|
| Debt and interest | Only aggressive (max 13.3 k, interest 3.3 k), hybrid (6.6 k, 1.6 k) and random (10.7 k, 2.5 k) borrow. Every non-baseline agent ends debt-free. Random ends with 10.2 k debt on average. |
| Insurance | Conservative pays 12.9 k and receives 5.3 k. Hybrid pays 150 k and receives 62 k (it insures large tier-4 cargoes). Insurance never decides rank order at baseline. |
| House and car | Only `lifestyle` buys both, in 100% of runs: house 16.0 k and car 5.2 k at final value. Its cost against arbitrage is −2.1% (median paired, 157/200 seeds worse). Random buys a car in 84% of runs. |
| Opportunity cost of non-trading spending | Small at baseline. Lifestyle's assets keep most of their value in the final score, so a house plus car costs about 2% of net worth. |
| Distress and recovery | No non-baseline agent ends below starting cash (0/2,200 runs), and none is ever cash-constrained (`constrained_days` 0). Random (97% below start) and local (0.5%) are the only cases. |
| Accidents | About 7.4 accidents per run for every agent that travels daily (exposure is set by the seed and the move schedule; local 0.5, random 1.5). Units lost are 11–15 per 1,000 bought. |
| Economy probes (200 seeds) | Upper/lower price-bound saturation 0.0; country price dispersion CV 0.146; best cross-country spread 42% (tier 1) to 47% (tier 4); inventory ratio 1.00, zero-inventory share 0.0 (stock never binds). |

**News responsiveness (F).**

- **Mechanics.** The underlying news mechanics are strong. The mean absolute direct news effect is 6.7% of price, against 0.9% residual daily noise and 0.7% supply-chain effect.
- **Agent.** The generic news reader detects 37.5% of the direct effects, with 72% direction accuracy when it detects one. The news agent's paired gain over arbitrage is only +0.4% (p = 0.006).
- **Conclusion.** The weak result reflects weak interpretation, not weak news: an agent that read every effect correctly would see 7× the price move of normal noise. News value cannot be bounded without a stronger reader or an oracle (deferred). It is **not** evidence that news is economically irrelevant.

## 9. Paired comparisons and uncertainty

- All comparisons are paired on shared engine seeds.
- Reported for each: the median of per-seed ratios (95% percentile bootstrap CI, 1,000 deterministic resamples), the mean paired difference (95% CI), wins/losses, and a two-sided sign test.
- The full set, including every agent against the baseline set in each grid cell, is in `analysis.json`.

| Comparison (experiment) | Median ratio a/b [95% CI] | Mean difference [95% CI] | a wins / b wins | Sign test p |
|---|---|---|---|---|
| growth vs arbitrage (Baseline) | 4.767 [4.688, 4.837] | 959,235 [947,436, 971,292] | 200 / 0 | < 1e-6 |
| hybrid vs local (Baseline) | 146.256 [140.927, 157.004] | 1,545,726 [1,529,455, 1,561,503] | 200 / 0 | < 1e-6 |
| route_optimizer vs arbitrage (Baseline) | 1.194 [1.170, 1.210] | 46,663 [41,150, 51,947] | 172 / 28 | < 1e-6 |
| news vs arbitrage (Baseline) | 1.004 [1.001, 1.009] | 3,139 [1,313, 5,020] | 117 / 78 | 0.0064 |
| trend vs arbitrage (Baseline) | 0.985 [0.976, 1.000] | -3,818 [-6,924, -461] | 86 / 114 | 0.056 |
| route_optimizer vs arbitrage (Baseline) | 1.194 [1.170, 1.210] | 46,663 [40,978, 52,142] | 172 / 28 | < 1e-6 |
| inventory_optimizer vs arbitrage (Baseline) | 1.774 [1.729, 1.819] | 197,780 [191,281, 204,333] | 200 / 0 | < 1e-6 |
| lifestyle vs arbitrage (Baseline) | 0.979 [0.976, 0.982] | -6,327 [-8,030, -4,678] | 43 / 157 | < 1e-6 |
| conservative vs arbitrage (Baseline) | 0.899 [0.883, 0.909] | -26,520 [-30,550, -22,868] | 30 / 170 | < 1e-6 |
| diversified vs arbitrage (Baseline) | 0.716 [0.693, 0.728] | -76,440 [-81,030, -72,092] | 2 / 198 | < 1e-6 |
| growth vs growth_noupgrade (OP-BAL-07) | 4.799 [4.699, 4.926] | 964,381 [944,461, 984,311] | 60 / 0 | < 1e-6 |
| growth_slow_payback vs growth (OP-BAL-07) | 1.000 [1.000, 1.000] | 0 [0, 0] | 0 / 0 | – (all ties) |
| hybrid vs route_optimizer (OP-BAL-07) | 4.999 [4.903, 5.278] | 1,246,546 [1,222,011, 1,272,577] | 60 / 0 | < 1e-6 |
| growth vs growth_noupgrade (OP-BAL-07, ship.t2.price=36000,start.cash=5000) | 4.380 [4.286, 4.494] | 858,386 [835,002, 878,993] | 60 / 0 | < 1e-6 |
| growth_slow_payback vs growth (OP-BAL-07, ship.t2.price=36000,start.cash=5000) | 0.246 [0.232, 0.318] | -551,487 [-655,898, -445,023] | 1 / 40 | < 1e-6 |
| hybrid vs route_optimizer (OP-BAL-07, ship.t2.price=36000,start.cash=5000) | 4.584 [4.369, 4.778] | 1,092,851 [1,060,609, 1,123,226] | 60 / 0 | < 1e-6 |
| conservative vs cons_uninsured (OP-BAL-06) | 0.969 [0.965, 0.973] | -6,931 [-8,046, -5,580] | 6 / 54 | < 1e-6 |
| conservative vs cons_uninsured (OP-BAL-06, insurance.accident_p=0.04,insurance.loss_rate=0.5) | 0.984 [0.980, 0.989] | -2,802 [-4,055, -1,512] | 14 / 46 | 4.2e-05 |
| conservative vs cons_uninsured (OP-BAL-06, insurance.accident_p=0.15,insurance.loss_rate=0.25) | 1.024 [1.020, 1.028] | 5,884 [4,563, 7,439] | 54 / 6 | < 1e-6 |
| conservative vs cons_uninsured (OP-BAL-06, insurance.accident_p=0.15,insurance.loss_rate=0.5) | 1.131 [1.113, 1.152] | 25,070 [22,788, 27,438] | 60 / 0 | < 1e-6 |
| div_units3 vs arbitrage (OP-BAL-06) | 0.474 [0.464, 0.500] | -136,234 [-145,234, -127,568] | 0 / 60 | < 1e-6 |
| div_units1 vs arbitrage (OP-BAL-06) | 0.187 [0.182, 0.192] | -211,194 [-220,685, -202,466] | 0 / 60 | < 1e-6 |
| arb_d60_buy15 vs arbitrage (OP-EVAL-04) | 1.003 [1.002, 1.004] | 592 [131, 1,032] | 80 / 20 | < 1e-6 |
| arb_d60_buy5 vs arbitrage (OP-EVAL-04) | 1.003 [1.002, 1.004] | 608 [151, 1,033] | 80 / 20 | < 1e-6 |
| arb_d60_hold vs arb_d60_sellall (OP-EVAL-04) | 0.984 [0.982, 0.986] | -4,952 [-5,534, -4,362] | 0 / 100 | < 1e-6 |
| hyb_d60_buy5 vs hybrid (OP-EVAL-04) | 1.003 [1.002, 1.004] | 4,583 [2,646, 6,439] | 73 / 27 | 5e-06 |

- **Uncertainty is small** relative to the effects. With 60–200 paired seeds, bootstrap CIs on median ratios are ±1–3% for most comparisons. Large effects (upgrade ×4–5, rounding immunity) are unambiguous.
- **Borderline effects** are below 1%: news vs arbitrage, trend vs arbitrage, and the Day-60 buy variants. They are statistically detectable but practically small.
- **Multiple comparisons are not corrected.** Effects with p > 0.001 should be read as suggestive.

## 10. Findings by severity and strength of evidence

| ID | Finding | Severity (design impact) | Evidence | Type |
|---|---|---|---|---|
| R1-F1 | Ship upgrading is effectively mandatory: no-upgrade play ends at about 21% of net worth. The effect is insensitive to the tier-2 price (up to 4×) and to starting cash. | **High** | Strong (9 cells × 60 seeds, 100% of seeds) | Mechanical dominance through intended rules (capacity compounding) |
| R1-F2 | Strategy outcomes are near-deterministic in rank: hybrid ranks 1st on 99.5% of seeds, and the family ordering never changes. | Medium | Strong | Intended skill ordering plus R1-F1. Low seed variance (IQR/median ≈ 0.1–0.2) may mean little outcome uncertainty for players. |
| R1-F3 | Only 3 strategies are "viable" (≥ 50% of the best median); all are upgraders. Non-upgrading strategies cluster at 0.12–0.30× of the best. | Medium | Strong, but partly an agent-population artifact (only 3 agents upgrade) | Consequence of R1-F1 |
| R1-F4 | Tier-2/3 commodity unlocks carry about 3% of buy volume; late countries about 11% of visits. | Medium | Moderate (agent heuristics contribute) | Possible content/economy under-use |
| R1-F5 | Accident `floor()` rounding gives complete immunity to positions ≤ 3 units at loss rate 0.25. | Low (now) / watch | Deterministic, confirmed; non-dominant in tested strategies (≤ 0.47× arbitrage) | Mechanical edge, not an exploit at current scale |
| R1-F6 | Baseline insurance is mildly negative-EV (−3.1% for the conservative agent); positive only at high risk. | Low | Strong | Intended trade-off; tunable |
| R1-F7 | Day-60 valuation gains are < 1% of net worth; holding is worse than liquidating. | Low (no action indicated) | Strong for public-information play; no oracle bound | Legitimate end-game optimization |
| R1-F8 | No non-baseline run ever falls below starting cash, and no agent is ever cash-constrained. | Medium (difficulty, not balance) | Strong | Possibly low risk and difficulty for competent play |
| R1-F9 | News mechanics are strong (direct effect about 7× daily noise), but the current reader captures little of the value. | Low (agent limitation) | Strong for the mechanics; reader-limited for value | Agent limitation, not a game defect |

## 11. Potential mechanical exploits versus intended advantages

| Behavior | Classification | Reasoning |
|---|---|---|
| Day-1 upgrade with trade-in and loan | **Intended mechanic with dominant strength** | It uses ordinary rules. The concern is magnitude and lack of alternatives (R1-F1), not misuse. |
| Hybrid's 99.5% first place | Intended skill advantage | It combines all components; it is the designed "experienced" ceiling. Its lead over growth (1.28×) is far smaller than the upgrade effect. |
| Sub-threshold positions (`floor()` loss immunity) | Unintended mechanical edge, currently harmless | It follows from rounding, not from design intent, and is fully predictable. It is not profitable as a standalone strategy. A mixed core-plus-satellite strategy is untested. |
| Day-60 buy-below-mean | Legitimate optimization | Small, uncertain, public-information gain. Not every profitable final-day trade is an exploit. |
| Insurance at high risk | Intended risk management | It pays exactly when risk is high. |

## 12. Limitations of the current agent population

| Limitation | Affects | Consequence in this round | Proposed targeted follow-up (needs approval) |
|---|---|---|---|
| No delayed-upgrade agent | §4 | The cost of delaying an upgrade is only bounded (Day 1 vs never), not measured as a curve. | Agent Lab: `growth` with `upgrade_not_before_day ∈ {1, 5, 10, 20}`; about 840 games, 0.3 h |
| Only 3 agents upgrade | §3, R1-F3 | The strategy-diversity measures conflate trading style with the upgrade decision. | Upgrade-enabled variants of arbitrage, route and inventory agents |
| No house-resale-cycling agent | OP-HOUSE-06 | Not testable. | Deferred (KNOWN_ISSUES) |
| No oracle agents | §6, §8 | No upper bounds for Day-60 valuation or news value. | Privileged oracle comparisons (harness-side, labelled non-player) |
| Weak generic news reader (37.5% detection) | §8 F | News value is unmeasurable from agent outcomes. | Stronger reader, or news-oracle ablation |
| `local` as the inexperienced player | §3 skill-gap ratio | The 146× ratio is uninformative. | A "novice" agent with plausible human mistakes |
| No mixed core-plus-satellite positions | §5 | The `floor()` edge is not tested at its most plausible use. | Variant of the inventory optimizer with ≤ 3-unit satellites |

No agent was changed during this round.

## 13. Candidate numerical parameter changes (not adopted)

These candidates rest on evidence. **None has been applied.** Each would first need an exploratory grid and held-out confirmation.

| Candidate | Evidence | Direction to test | Existing template |
|---|---|---|---|
| Ship tier-3/4 capacities and prices (OP-SHIP-01/02) | R1-F1: tier-2 price has small effect; compounding comes from 40 → 320 capacity | Flatter capacity steps (e.g. 40/70/120/200) and/or higher tier-3/4 prices; target an upgrade advantage of about 2–3× rather than about 4.8× | `a-ship-capacity-x-price` (2,700 games, about 0.7 h) |
| Trade-in credit (OP-SHIP-03) | Trade-in covers about 33–37% of each upgrade | Lower credit fraction as a secondary lever | new one-factor grid |
| Insurance premium versus accident risk | R1-F6 | Premium about 10–20% lower for baseline break-even, or keep negative EV deliberately | `c-accident-x-premium` (2,700 games, about 1.0 h) |
| Late-unlock commodity attractiveness (OP-BAL-03) | R1-F4 | Wider spreads or more stock for tier-2/3 goods | `op-bal-03-late-game-dominance`, `e-volatility-x-inventory` |
| Accident loss rounding (OP-INS-03) | R1-F5 | **Structural rule**, out of scope for parameter tuning. Options for the owner: keep; minimum loss of 1 unit per held commodity; or probabilistic rounding | Requires structural approval |
| Day-60 valuation (OP-EVAL-04) | R1-F7 | No change indicated | – |

## 14. Proposed quantitative acceptance thresholds for BL-ACC-01 (for owner review)

These are diagnostic proposals derived from the observed distributions, not release requirements. Values in brackets are a suggested review range.

| BL-ACC-01 item | Indicator | Baseline value | Proposed threshold | Empirical justification |
|---|---|---|---|---|
| BL-ACC-01.1 Upgrade necessity | Paired median ratio upgrade / no-upgrade (growth ablation) | 4.80 | ≤ 3.0 [2.0–3.5] | Upgrading should be strongly advantageous but not the only way to stay within about 3× of the leader. |
| BL-ACC-01.2 Upgrade timing | Median first-upgrade day of upgrade agents | Day 1 | ≥ Day 3 [2–5] | The current provisional ≥ 5 fails in 6 of 9 OP-BAL-07 cells. Day 3 is reachable by price alone (36 k price gives Day 5–7). |
| BL-ACC-01.3 Leader margin | Best / second median ratio | 1.28 | ≤ 1.5 (keep provisional) | It passes comfortably; hybrid's lead is a skill ceiling. |
| BL-ACC-01.4 Rank dominance | Rank-1 share of the best agent on shared seeds | 0.995 | Report only (no threshold) | A combined "expert" agent is expected to win. Use per-family rankings instead. |
| BL-ACC-01.5 Viable strategies | Agents with median ≥ 0.5 × best, counting non-upgrade families separately | 3 | ≥ 4, **after** the upgrade-variant agents exist | Today the count measures the upgrade decision only. |
| BL-ACC-01.6 Commodity concentration | Effective number / largest commodity share | 8.57 / 23.2% | ≥ 6 / ≤ 30% | Moderate concentration is observed and plausible. |
| BL-ACC-01.7 Unlock use | Share of buy volume on goods unlocked in the current game tier | 3.1% / 5.6% / 19.3% (tiers 2/3/4) | ≥ 10% in each of tiers 2–4 [5–15%] | New goods should be a real opportunity in their window. |
| BL-ACC-01.8 Early-profit share | Share of realized profit on Days 1–30 | 0.52 | ≤ 0.6 (keep provisional) | It passes. |
| BL-ACC-01.9 Loss-rounding immunity | Net worth of the best strategy that relies on lossless (sub-threshold) positions, relative to arbitrage | 0.52 (`div_units3`, best cell) | Report only; review if ≥ 0.8 | Not a dominant strategy today. |
| BL-ACC-01.10 Insurance EV | Insured / uninsured paired ratio at baseline | 0.969 | within 0.95–1.02 | A mild negative EV is acceptable for variance protection; beyond about −5% insurance would be a trap. |
| BL-ACC-01.11 Day-60 valuation | Held-value gain / net worth (best public variant) | 0.6% | ≤ 2% | No exploit is observed; this leaves margin while still catching oracle-level abuse later. |
| BL-ACC-01.12 Setbacks | Non-baseline runs ending below start cash | 0.0 | ≤ 5% (keep), plus report the 10th-percentile day-10 net worth | Absence of setbacks is a difficulty question, not a balance failure. |
| BL-ACC-01.13 Skill gap | Experienced / inexperienced median | 146 (with `local`) | Defer until a novice agent exists | `local` is not a valid inexperienced proxy. |

**Provisional checks today (`registry/acceptance_provisional.json`).** Baseline passes 6 of 9.

- **Fails:**
  - viable strategies 3 < 4;
  - skill gap 147 outside [3, 100];
  - first-upgrade day 1 < 5.
- **Passes:** leader margin, Days 1–30 profit share, setbacks, commodity and country diversity, bound saturation.
- These remain provisional flags, not decisions.

## 15. Recommended next experiments (round-002 candidates; not started)

| # | Experiment | Purpose | Games | Flip-2 time (2 workers) | Storage | Needs |
|---|---|---|---|---|---|---|
| 1 | `a-ship-capacity-x-price` | Main compounding driver behind R1-F1 | 2,700 | about 0.7 h | 20 MB | approved template |
| 2 | Delayed-upgrade sweep (`upgrade_not_before_day`) | Cost-of-delay curve | about 840 | about 0.3 h | 7 MB | Agent Lab change (approval) |
| 3 | `op-bal-03-late-game-dominance` and `diversity-commodity-country` | R1-F4 unlock use | 2,400 | about 0.5 h | 18 MB | approved templates |
| 4 | `c-accident-x-premium` | R1-F6 insurance EV | 2,700 | about 1.0 h | 20 MB | approved template |
| 5 | News value templates (`news-value-effect-scale`, `-noise`, `-staleness`) | System value of news via ablations | 3,900 | about 1.1 h | 30 MB | approved templates; reader limitation persists |
| 6 | Mixed core-plus-satellite position agent under OP-BAL-06 | R1-F5 at its most plausible use | about 1,000 | about 0.3 h | 8 MB | Agent Lab change (approval) |
| 7 | Oracle bounds (Day-60, news) | Upper bounds for R1-F7, R1-F9 | about 1,500 | about 0.4 h | 12 MB | deferred capability |

The approved templates 1, 3, 4 and 5 total about 11,700 games and about 3.3 h on Flip-2.

## 16. Flip-2 runtime, throughput, thermal behavior and storage

| Job | Experiment | Launches | Games added | Job time (s) | Games/min | Battery °C (min–max) | SoC °C (mean / max) | Thermal modes | Throttled samples | cpufreq-capped samples | Cores (mean) | RSS max (MB) | Snapshot (MB) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `r001-base-1` | base | 1 | 3,000 | 2,198 | 81.9 | 23.0–24.5 | 39.6 / 41.4 | normal | 0 | 0 | 1.96 | 110.1 | 22.7 |
| `r001-bal07-1` | bal07 | 1 | 3,790 | 3,302 | 68.9 | 24.2–25.4 | 40.5 / 42.6 | normal | 0 | 0 | 1.97 | 114.6 | 29.9 |
| `r001-bal07-2` | bal07 | 1 | 530 | 501 | 63.5 | 25.4–25.4 | 40.6 / 42.2 | normal | 0 | 0 | 1.92 | 109.2 | 34.0 |
| `r001-bal06-1` | bal06 | 1 | 1,920 | 1,708 | 67.4 | 25.4–25.4 | 40.9 / 42.2 | normal | 0 | 0 | 1.95 | 111.1 | 15.2 |
| `r001-eval04-1` | eval04 | 1 | 800 | 748 | 64.1 | 25.4–25.4 | 40.7 / 42.6 | normal | 0 | 0 | 1.92 | 107.8 | 6.3 |
| **Total** | | | **10,040** | **8,458** | **71.2** | | | | | | | | |

| Experiment | Planned Flip-2 time (proposal model) | Actual job time | Note |
|---|---|---|---|
| Baseline | 0.62 h | 0.61 h (36.6 min) | Matches the model |
| OP-BAL-07 | 1.11 h | 1.06 h (2 jobs: 3,302 s + 501 s) | Within 5% |
| OP-BAL-06 | 0.38 h | 0.47 h (28.5 min) | The position-capped variants `div_units1` / `div_units3` cost 3.2–3.4 s per game, about 1.8× the benchmarked `diversified` |
| OP-EVAL-04 | 0.21 h | 0.21 h (12.5 min) | Matches |
| **Total** | **2.32 h** | **2.35 h** of job time; wall clock 19:17–21:43 including dispatch, collection and merge (about 5–10 s between jobs) | |

- **Configuration.** Exactly as approved: Flip-2 only, 2 workers (`cpu_workers=2`), `--max-seconds 3300`, class `secondary`, through `farm queue submit` and the node worker lock.
- **Chaining.** The bounded jobs ran sequentially through `scripts/flip/run_chain.sh` (Mac side; it only calls `submit.sh`, `farm queue show/collect` and `merge_collected.py`).
  - OP-BAL-07 needed 2 jobs. The second resumed the same device store and ran only the 530 remaining games; the merge added exactly those (3,790 + 530 = 4,320).
  - No job was paused, drained, throttled, retried or relaunched. Each had 1 launch and rc 0.
  - Workers reported 0 harness errors and 0 s of throttle sleep, and no stop reason other than plan completion or the time budget.
- **Thermal.** Battery 23.0–25.4 °C (throttle at 35 °C, stop at 40 °C), SoC mean 39.6–40.9 °C and max 42.6 °C. The thermal mode was `normal` in all 579 samples, with no throttling and no cpufreq caps. The battery held at 79%, AC plugged, not charging.
  - The battery reading stayed at exactly 25.4 °C from about 20:30 to the end. This was checked and found genuine:
    - every sample carried a fresh read timestamp;
    - a direct `termux-battery-status` call agreed;
    - the kernel `battery` thermal zone read 24.9 °C seven minutes after the round.
  - Android reports battery temperature in coarse steps, so this was a plateau, not a sensor fault. No farm sensor failures were recorded (0 of 33,584 reads).
- **Resources.** 1.92–1.97 cores; RSS max 115 MB; at least 3.38 GB memory available; free storage at least 223 GB.
- **Storage growth.** The device stores total 78 MB (7.5–7.9 KB per game; the proposal estimated 77 MB).
  - Cumulative snapshots: `r001-bal07-1/out` (29.9 MB) is a strict subset of `r001-bal07-2/out` (34.0 MB), so about 30 MB of duplicate copies remain in the farm job directories (105 MB in total) until farm retention removes them.
  - This is the known effect of multi-job experiments. At round scale it is harmless.
- **Other farm work.** Flip-1 ran its own unrelated jobs throughout and was not touched. No other Flip-2 work was queued.

## 17. Result stores, hashes and reproduction

| Store | Location | sha256 | Bytes | Runs |
|---|---|---|---|---|
| baseline-characterization | `~/Archives/industrial-merchant/balance-lab/round-001/stores/baseline-characterization.sqlite` | `2770b07637b5a8b18ce567e568fedde3628baec237a4d209bf0aac1f3a2073f4` | 22,675,456 | 3000 |
| op-bal-07-ship-upgrades | `~/Archives/industrial-merchant/balance-lab/round-001/stores/op-bal-07-ship-upgrades.sqlite` | `4ed718f30783bb3dc21c4545e7c3e63164ba0306ca9c118fd9d66f75fd86c7d2` | 33,976,320 | 4320 |
| op-bal-06-small-positions | `~/Archives/industrial-merchant/balance-lab/round-001/stores/op-bal-06-small-positions.sqlite` | `625b0e962710ea7c9a25eed32c911ea43aaf53c3e8782ff8332ecb5865c6126c` | 15,163,392 | 1920 |
| op-eval-04-day60-valuation | `~/Archives/industrial-merchant/balance-lab/round-001/stores/op-eval-04-day60-valuation.sqlite` | `b407fc0ff0113f88c3004eacf5ecbced8db5fe88c8ade7921479b0775b0666e2` | 6,344,704 | 800 |

- **Authoritative archive.** The merged Mac stores are consistent SQLite snapshots (online backup API) in `~/Archives/industrial-merchant/balance-lab/round-001/stores/`, with `SHA256SUMS`. Each is identical game for game to the Flip-2 snapshot it was merged from, and to a full Mac reference run (`runs/<experiment>-mac/`).
- **Per-game exports** (`runs.jsonl`, 67 MB in total) are archived in `.../round-001/runs-jsonl/` with `SHA256SUMS`. They are not committed, per STORAGE_AND_RETENTION §3.
- **Working stores** on the Mac: `runs/<experiment_id>-flip2/state.sqlite` (git-ignored).
- **Collected Flip-2 job results** (farm `result.json` sha256 verified), in `~/HuggingFaceFarm/results/r001-*/out/`:
  - `r001-base-1`: snapshot sha256 `96e3a1ea08aecc2231101dea356d3bd72795fdc606da0d61769face9b201808e`, 22,675,456 bytes
  - `r001-bal07-1`: snapshot sha256 `9e8189b0eca64eba361db4b29a528d5409a0b53a2306d0a0681a63f8e922b598`, 29,933,568 bytes
  - `r001-bal07-2`: snapshot sha256 `bef0a1b9fd1eb845cd2e31a04fdeb4a5065c3aa2afe625beb7ad780503048098`, 33,976,320 bytes
  - `r001-bal06-1`: snapshot sha256 `557f60524ebadc4deca3863975f0280a1d9f6e82da89566916d89bde58e24ed7`, 15,163,392 bytes
  - `r001-eval04-1`: snapshot sha256 `df70ddc2c12ff52b47c705a6153a06cb97cd3a692a7140b30891300470c00831`, 6,344,704 bytes
- **Device.** After verified collection, merge and archive, the four device stores were moved to `~/im/state/.trash-round-001/` (75 MB). They were not deleted. The farm job directories `~/farm/jobs/r001-*` (105 MB) follow the farm's own retention.
- **Operations logs** (chain log, per-job `farm queue show`, merge reports, device samples) are in `.../round-001/ops-logs/`; the summary is in `ops.json`.

**Reproduce on any machine** with the pinned dependencies (`scripts/fetch_deps.sh`):

```bash
python3 -m im_balance_lab run specs/baseline-characterization.json --state runs/baseline-characterization-repro
```

```bash
python3 scripts/analysis/compare_stores.py runs/baseline-characterization-repro/state.sqlite <archived store>
```

```bash
python3 scripts/analysis/round001.py experiments/round-001 --stores runs
```

- The analysis is deterministic: the portable PCG64 bootstrap gives identical numbers on any machine.
- A single game can be reproduced with `python3 -m im_balance_lab reproduce <spec> <run_id> --state <dir>`.

## Files

| Path | Contents |
|---|---|
| `README.md` | This report |
| `analysis.json` | Every statistic quoted here (and more), generated by `scripts/analysis/round001.py` |
| `ops.json` | Per-job Flip-2 operations, generated by `scripts/analysis/ops_summary.py` |
| `figures/*.svg` | Plots |
| `<experiment>/` | The `im_balance_lab round` record per experiment: `params.json`, `params_diff.json`, `manifest.json`, `summary.json`, and `results/`. Per-game `runs.jsonl` is archived outside git, per the retention policy. |
