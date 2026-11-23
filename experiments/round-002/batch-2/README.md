# Round-002, Batch 2: Report (C1, C1b, D2, A2)

| | |
|---|---|
| Status | **Exploratory evidence only.** Batch 2 is complete, and with it the approved round-002 programme. No parameter, rule, content, image or scheduler change was made or adopted. Stopped for owner review. |
| Previous | round-001; round-002 batch 1 (`../batch-1/README.md`) |
| Date | 2026-11-23 |
| Seeds | Exploratory 2000–2099, shared with batch 1, so every comparison across experiments is paired on the same games |
| Executed on | Flip-2 through the existing Flip Farm scheduler: 2 workers, bounded jobs of ≤ 3,300 s, run sequentially, with collection and merging between jobs. C1, C1b and D2 ran on Agent Lab 0.1.0; A2 ran on Agent Lab 0.2.0 after it was merged and deployed. |
| Reproducibility | Every Flip-2 game is identical to a full Mac reference run (7,700 of 7,700 games, compared field by field: plan IDs, statuses, net worth, Agent Lab records and instrumentation; only wall-clock runtimes differ). |
| BL-ACC-01 | Provisional diagnostic flags only (§7). |

**Design objective (owner, 2026-11-18).** Upgrades should stay economically attractive, timing should be a real decision, working capital should matter, trading logic should matter independently of capacity, and different upgrade policies should win under different conditions. Artificial equality between upgrading and non-upgrading play is **not** a goal. Empirical findings and design judgments are written separately.

| Execution summary | |
|---|---|
| Games | 7,700 planned, 7,700 completed, 0 failed, 0 incomplete |
| Flip-2 jobs | 5 bounded jobs, 2.40 h of job time (estimate 2.3 h), 53.5 games/min overall |
| Thermal | battery 13.2–24.2 °C, SoC mean 32.9–35.9 °C (max 37.5 °C), thermal mode normal throughout, no throttling, no cpufreq caps |
| Agent Lab 0.2.0 | Merged to `main` (`525a583`) and deployed to Flip-2 (`bl-525a583`) after C1, C1b and D2 had finished and before A2 started; no overlap |
| Changes adopted | None |

## 1. Specifications, dependencies and verification

| Experiment | Spec | Spec sha256 | Plan ID | Sets × agents × seeds (+ probes) | Games | Agent Lab |
|---|---|---|---|---|---|---|
| C1 capacity × price | `specs/r002-c1-capacity-x-price.json` | `730bd910938680797b441dee43d10f89b6b1ef30f6262902c663d760243729cc` | `p-cfb9c49cef02ce3605f27758` | 3 × 11 × 100 | 3,300 | 0.1.0 |
| C1b working capital | `specs/r002-c1b-capacity-wc.json` | `76d7c177c012f39624663c880beb1492f700f1f3eaf686e969ce5ea222b4a20b` | `p-2cc5258fc88b6a6755629d60` | 3 × 3 × 100 | 900 | 0.1.0 |
| D2 unlock economy | `specs/r002-d2-unlock-economy.json` | `ce09a7b20bb888989bce46b93072778ea8a26a64dddc81c864fe3829337fe1a8` | `p-26ffc374efbfe367d79a9c7c` | 3 × 6 × 100 (+300) | 2,100 | 0.1.0 |
| A2 upgrade timing | `specs/r002-a2-upgrade-timing.json` | `d5eba1cb01aef05c258fddd1049101d3a6303fe6cafc13acd8ae5e48b129f728` | `p-8ef3e561c65870b006d486a6` | 1 × 14 × 100 | 1,400 | **0.2.0** |
| **Total** | | | | | **7,700** | |

**Dependencies.**

| Dependency | Commit / fingerprint |
|---|---|
| Engine 0.3.0 | `6cecf127da334d58f899dff865d5860c98337513` / `9e03a269…cb391` |
| Agent Lab 0.1.0 | `55dc337d7c9519cc33bf4ce57a581a681e560e38` / `cad0ccba…61c6e0` |
| Agent Lab 0.2.0 | `ec7e67508e38d7819025a62587b7cec3c38d5a34` / `87b0742b59f5b365c4f4a93ca2609729c09e23f91134d6e25ca40edeed7c539d` |

**Flip-2 releases.**

| Release | Used for | Code |
|---|---|---|
| `bl-c0ea0f4` | C1, C1b, D2 | Identical to `bl-4b366b2` except for specs |
| `bl-525a583` | A2 | Agent Lab 0.2.0 and the 0.2.0 dependency lock |

**Verification before each submission.**

- `verify_plan.py` records were byte-identical on the Mac and on Flip-2 for each phase: spec hashes, plan IDs, run counts, per-set configuration fingerprints, seed ranges and dependency fingerprints.
- C1b's `linear` / `moderate` configuration fingerprints equal B1's (`dda49b42856b…`, `63184efbac37…`), so their games pair exactly.
- **0.2.0 deployment checks on Flip-2,** run through `farm-run --worker-lock` before A2: engine portability tests 4/4 OK (golden seed-0 hash and variate bits identical to the Mac). `check-deps --run-suites`: engine suite OK, content validation 79/79, Agent Lab suite OK (1 skipped). Balance Lab suite 39 tests OK (1 skipped). The release is a clean checkout of `525a583` with the engine at `6cecf12` and Agent Lab at `ec7e675`.

## 2. Planned, completed, failed and incomplete games

| Experiment | Planned | Completed | Failed | Incomplete | Error | Integrity |
|---|---|---|---|---|---|---|
| C1 | 3,300 | 3,300 | 0 | 0 | 0 | ok |
| C1b | 900 | 900 | 0 | 0 | 0 | ok |
| D2 | 2,100 | 2,100 | 0 | 0 | 0 | ok |
| A2 | 1,400 | 1,400 | 0 | 0 | 0 | ok |
| **Total** | **7,700** | **7,700** | 0 | 0 | 0 | |

**Cross-experiment identity checks.** Every pairing across experiments rests on games shared by two experiments, compared field by field: full record, excluding only run ID, set name, the set's configuration fingerprint and wall-clock runtime.

| Check | Pairs | Games | Mismatches |
|---|---|---|---|
| C1 `baseline` arms vs the same arms in B1 / A1 | 11 agents | 1,100 | 0 |
| C1b `baseline` arms vs A1 | 3 agents | 300 | 0 |
| `arbitrage__never` in every cell (all capacity curves and prices) vs A1 | 6 cells | 600 | 0 |
| A2 (Agent Lab 0.2.0) `arbitrage__pb1`, `hybrid__pb1` vs A1 (0.1.0) | 2 agents | 200 | 0 |
| D2 deterministic replays (vendored 0.2.0) vs stored net worth | 3 sets | 1,800 | 0 |

## 3. Capacity × ship price (C1 with C1b, B1 and B2)

The six cells (capacity curve × tier-3/4 price) are assembled from experiments that share seeds and agent configurations:

| Cell | Source |
|---|---|
| baseline / ×1 | B1 baseline |
| linear, moderate / ×1 | B1 (plus C1b `wc` arms) |
| baseline / ×2 | B2 `t34_price_x2` |
| linear, moderate / ×2 | C1 |

The upgrade advantage is each logic paired against its own A1 `never` arm.

![advantage arbitrage](figures/grid_advantage_arbitrage.svg)

![advantage inventory](figures/grid_advantage_inventory_optimizer.svg)

![advantage hybrid](figures/grid_advantage_hybrid.svg)

**Upgrade advantage: pb1 logic vs the same logic without upgrades** (median paired ratio, 100 seeds; every seed favoured upgrading in every cell)

| Logic | baseline / x1 | linear / x1 | moderate / x1 | baseline / x2 | linear / x2 | moderate / x2 |
|---|---|---|---|---|---|---|
| arbitrage | 4.97× | 2.90× | 3.49× | 4.22× | 2.29× | 2.39× |
| news | 4.81× | 2.87× | 3.41× | 4.29× | 2.29× | 2.38× |
| inventory_optimizer | 3.46× | 2.25× | 2.57× | 3.25× | 1.94× | 2.40× |
| route_optimizer | 4.03× | 2.44× | 2.83× | 3.46× | 1.87× | 1.91× |
| hybrid | 4.07× | 2.67× | 3.08× | 3.65× | 2.22× | 2.60× |
| **range** | 3.46–4.97 | 2.25–2.90 | 2.57–3.49 | 3.25–4.29 | 1.87–2.29 | 1.91–2.60 |

**Upgrade policy comparisons** (median paired ratio of final net worth, first vs second; wins in brackets; ties uncounted)

| Pair | baseline / x1 | linear / x1 | moderate / x1 | baseline / x2 | linear / x2 | moderate / x2 |
|---|---|---|---|---|---|---|
| `arbitrage__pb1` / `arbitrage__eager` | 1.000 (0–0) | 1.000 (0–2) | 1.000 (0–0) | 1.000 (0–0) | 0.931 (12–88) | 0.804 (1–72) |
| `arbitrage__wc` / `arbitrage__pb1` | 1.017 (86–14) | 1.022 (94–6) | 1.020 (87–13) | – | 1.009 (84–16) | 1.011 (83–17) |
| `arbitrage__wc` / `arbitrage__eager` | 1.017 (86–14) | 1.022 (92–8) | 1.020 (87–13) | – | 0.937 (15–85) | 0.810 (25–75) |
| `inventory_optimizer__pb1` / `inventory_optimizer__eager` | 1.000 (0–0) | 1.000 (0–0) | 1.000 (0–0) | 1.000 (0–0) | – | – |
| `inventory_optimizer__wc` / `inventory_optimizer__pb1` | 1.040 (86–14) | 1.035 (87–13) | 1.032 (89–11) | – | 1.022 (75–25) | 1.026 (79–21) |
| `hybrid__wc` / `hybrid` | 1.026 (70–26) | 1.023 (68–29) | 1.025 (76–21) | – | 1.004 (59–29) | 1.010 (60–35) |

**Timing and final tier** (medians over 100 seeds)

| Agent | Measure | baseline / x1 | linear / x1 | moderate / x1 | baseline / x2 | linear / x2 | moderate / x2 |
|---|---|---|---|---|---|---|---|
| `arbitrage__eager` | day tier 3 | 4 | 4 | 4 | 8 | 8 | 8 |
| | day tier 4 | 9 | 10 | 10 | 17 | 19 | 20 |
| | ends at tier 4 | 100% | 100% | 100% | 100% | 100% | 100% |
| | median NW | 1,206 k | 729 k | 854 k | 1,055 k | 621 k | 719 k |
| `arbitrage__pb1` | day tier 3 | 4 | 4 | 4 | 8 | 8 | 8 |
| | day tier 4 | 9 | 10 | 10 | 17 | – | 18 |
| | ends at tier 4 | 100% | 99% | 100% | 100% | 0% | 28% |
| | median NW | 1,206 k | 729 k | 854 k | 1,055 k | 581 k | 586 k |
| `arbitrage__wc` | day tier 3 | 4 | 4 | 5 | – | 8 | 9 |
| | day tier 4 | 9 | 9 | 10 | – | – | 17 |
| | ends at tier 4 | 100% | 99% | 100% | – | 0% | 31% |
| | median NW | 1,230 k | 749 k | 882 k | – | 588 k | 595 k |
| `hybrid` | day tier 3 | 3 | 3 | 3 | 6 | 6 | 6 |
| | day tier 4 | 8 | 8 | 8 | 15 | 17 | 16 |
| | ends at tier 4 | 100% | 100% | 100% | 100% | 1% | 78% |
| | median NW | 1,551 k | 1,008 k | 1,165 k | 1,362 k | 850 k | 1,008 k |
| `hybrid__wc` | day tier 3 | 3 | 3 | 3 | – | 6 | 6 |
| | day tier 4 | 7 | 8 | 8 | – | 13 | 16.5 |
| | ends at tier 4 | 100% | 100% | 100% | – | 10% | 98% |
| | median NW | 1,595 k | 1,062 k | 1,193 k | – | 839 k | 1,024 k |

**Trading logic, viability and diversity**

| Measure | baseline / x1 | linear / x1 | moderate / x1 | baseline / x2 | linear / x2 | moderate / x2 |
|---|---|---|---|---|---|---|
| best agent (upgrading arms) | `inventory_optimizer__eager` | `inventory_optimizer__eager` | `inventory_optimizer__eager` | `inventory_optimizer__eager` | `inventory_optimizer__pb1` | `inventory_optimizer__pb1` |
| viable within 0.5 × best | 8/8 | 8/8 | 8/8 | 8/8 | 7/7 | 7/7 |
| commodity effective number | 9.05 | 8.29 | 8.49 | 8.66 | 7.84 | 8.12 |
| top commodity share | 22.6% | 23.9% | 24.2% | 23.9% | 24.7% | 25.2% |
| tier-1 profit share | 44.2% | 46.1% | 45.0% | 41.5% | 47.5% | 44.0% |

![tier-4 day](figures/grid_day_tier4.svg)

![wc vs pb1](figures/grid_wc_vs_pb1_arbitrage.svg)

### Empirical findings

1. **Upgrading wins on every seed in every cell.** The pb1 upgrade advantage ranges from 1.87× (route optimizer, linear ×2) to 4.97× (arbitrage, baseline ×1).
   - Doubling the tier-3/4 price alone lowers the range from 3.46–4.97× to 3.25–4.29×.
   - Combined with the linear curve it falls to 1.87–2.29×; with the moderate curve, to 1.91–2.60×.
2. **Price ×2 moves progression back by about a week.**
   - `arbitrage__eager` reaches tier 3 on Day 8 instead of Day 4, and tier 4 on Day 17–20 instead of Day 9–10.
   - `hybrid` reaches tier 4 on Day 15–17 instead of Day 8.
3. **At ×2 on the shortlisted curves, upgrade policy changes outcomes.**
   - At ×1 (every curve) and at baseline ×2, `eager` and `pb1` play identical games.
   - At linear ×2, the payback-1.0 rule never buys tier 4 for arbitrage, news or route (0% end at tier 4). `arbitrage__pb1` ends 6.9% below `eager` and loses on 88 of 100 seeds.
   - At moderate ×2 it buys tier 4 in 28% of arbitrage games. It ends 19.6% below `eager`, which wins on 72 seeds; the other 27 seeds are identical.
   - The rule therefore declines a step that still pays: `eager` reaches tier 4 on Day 19–20 and finishes higher.
4. **Whether tier 4 passes the payback test depends on the trading logic** (pb1, share ending at tier 4):

   | Logic | Linear ×2 | Moderate ×2 |
   |---|---|---|
   | arbitrage | 0% | 28% |
   | news | 0% | 31% |
   | route | 0% | 19% |
   | inventory optimizer | 17% | 100% |
   | hybrid | 1% | 78% |

   - Under the same rule, the cash-flow profile of each logic decides the tier-4 purchase.
5. **Working capital helps in every cell measured.**
   - Keeping the full starting cash in reserve (`wc`) beats `pb1` by:

     | Logic | ×1 | ×2 |
     |---|---|---|
     | arbitrage | +1.7–2.2% | +0.9–1.1% |
     | inventory optimizer | +3.2–4.0% | +2.2–2.6% |
     | hybrid | +2.3–2.6% | +0.4–1.0% |

   - `wc` keeps pb1's payback rule, so at ×2 it also declines tier 4 and loses to `eager` (0.937 linear, 0.810 moderate).
   - The reserve does raise the tier-4 share: hybrid at moderate ×2 goes from 78% to 98%, inventory optimizer at linear ×2 from 17% to 30%.
6. **The best policy depends on conditions.**
   - At ×1 the ranking is `wc` > `eager` = `pb1` for every logic.
   - At ×2 on the linear and moderate curves it is `eager` > `wc` > `pb1` for arbitrage.
   - For inventory optimizer and hybrid at moderate ×2, `wc` stays ahead of `pb1` and most of their games reach tier 4.
7. **The trading-logic order is stable.**
   - Inventory optimizer has the highest median and hybrid the second in all six cells. The leader margin is 1.01–1.12.
   - All five pb1 logics are within 0.5 × best everywhere.
   - At ×2, arbitrage, news and route fall further behind (0.52–0.65 × best) because they skip tier 4.
8. **Concentration rises slightly on the shortlisted curves and at ×2**, but stays inside the provisional limits.
   - Commodity effective number: 9.05 at baseline ×1, 7.84 at linear ×2.
   - Top commodity share: 22.6% at baseline ×1, at most 25.2%.

### Design judgment

Design judgments against the objective (proposals for review, not adoptions):

- **Moderate curve with tier-3/4 price ×2 matches the objective best among the six cells.**
  - Upgrades stay clearly attractive (1.91–2.60×, every seed).
  - The tier-4 decision changes outcomes by up to about 20%, and its answer differs by trading logic (19–100% of pb1 games buy tier 4).
  - Working capital still pays (+1–2.6% over pb1).
  - Different policies win for different logics.
  - It is the leading candidate for a held-out confirmation round.
- **Linear ×2 is too harsh on the last step.**
  - Under a payback test, tier 4 almost never looks worth buying, yet it still returns about 7% when bought.
  - A cautious player would read tier 4 as a trap that it is not.
- **Baseline ×2 keeps the round-001 picture:** a 3.25–4.29× advantage, with timing irrelevant.
- **The policy comparison is limited by the planners.**
  - `eager` and `pb1` are simple rules. The payback rule ignores the remaining horizon, which is why it declines a profitable tier 4.
  - The objective asks that timing be a meaningful decision. To show whether a good decision exists, rather than an artefact of a poor rule, needs a horizon-aware upgrade policy (see §10).
- **No cell is an "equal" economy, and none should be.** Non-upgrading play stays far behind in every cell, as the objective intends.

## 4. Upgrade timing and per-tier contribution (A2, Agent Lab 0.2.0)

Arbitrage (`pb1`) and hybrid (`pb1`), with upgrades allowed only from Day 5 / 10 / 20 / 30, or capped at tier 2 / 3. Baseline configuration, 100 shared seeds.

![A2 arbitrage](figures/a2_delay_arbitrage.svg)

![A2 hybrid](figures/a2_delay_hybrid.svg)

**arbitrage (pb1)**

| Arm | First upgrade (median day) | Day tier 4 | Median NW | vs Day-1 (pb1) | vs never |
|---|---|---|---|---|---|
| allowed from Day 1 | 1 | 9.0 | 1,206 k | – | 4.97× |
| allowed from Day 5 | 5 | 9.0 | 1,206 k | 1.000 (48–52) | 4.98× |
| allowed from Day 10 | 10 | 11.0 | 1,191 k | 0.983 (31–69) | 4.85× |
| allowed from Day 20 | 20 | 20.0 | 1,038 k | 0.845 (1–99) | 4.18× |
| allowed from Day 30 | 30 | 30.0 | 864 k | 0.700 (0–100) | 3.43× |
| capped at tier 2 | 1 | – | 448 k | 0.364 (0–100) | 1.77× |
| capped at tier 3 | 1 | – | 766 k | 0.619 (0–100) | 3.00× |

Share of the median gain over `never`: tier 2 20.7%, tier 3 33.2%, tier 4 46.1%.

**hybrid (pb1)**

| Arm | First upgrade (median day) | Day tier 4 | Median NW | vs Day-1 (pb1) | vs never |
|---|---|---|---|---|---|
| allowed from Day 1 | 1 | 8.0 | 1,551 k | – | 4.07× |
| allowed from Day 5 | 5 | 8.0 | 1,549 k | 1.001 (51–49) | 4.09× |
| allowed from Day 10 | 10 | 10.0 | 1,482 k | 0.953 (20–80) | 3.94× |
| allowed from Day 20 | 20 | 20.0 | 1,303 k | 0.840 (0–100) | 3.48× |
| allowed from Day 30 | 30 | 30.0 | 1,095 k | 0.699 (0–100) | 2.88× |
| capped at tier 2 | 1 | – | 645 k | 0.417 (0–100) | 1.70× |
| capped at tier 3 | 1 | – | 1,042 k | 0.672 (0–100) | 2.79× |

Share of the median gain over `never`: tier 2 22.5%, tier 3 33.9%, tier 4 43.5%.

### Empirical findings

1. **0.2.0 reproduces 0.1.0.** The Day-1 arms (`arbitrage__pb1`, `hybrid__pb1`) are game-for-game identical to A1, which ran on Agent Lab 0.1.0.
2. **Delaying the first upgrade by up to four days costs nothing.** Allowing upgrades only from Day 5 gives 1.000 for arbitrage (48–52 seeds) and 1.001 for hybrid. Tier 4 is still reached on Day 8–9.
3. **After that, delay cost grows quickly.**

   | First allowed day | Arbitrage | Hybrid |
   |---|---|---|
   | Day 10 | −1.7% | −4.7% |
   | Day 20 | −15.5% | −16.0% |
   | Day 30 | −30.0% | −30.1% |

   - Between Day 10 and Day 30, each day of delay costs about 1.3–1.4 percentage points.
   - Even from Day 30, upgrading is 3.43× (arbitrage) and 2.88× (hybrid) of `never`.
4. **Capped at tier 2, the advantage is 1.77× (arbitrage) and 1.70× (hybrid).** That is 36% and 42% of the uncapped result. Capped at tier 3 it is 3.00× and 2.79× (62% and 67%).
5. **Each step's share of the median gain over `never` grows with the tier.**

   | Step | Arbitrage | Hybrid |
   |---|---|---|
   | Tier 2 | 20.7% | 22.5% |
   | Tier 3 | 33.2% | 33.9% |
   | Tier 4 | 46.1% | 43.5% |

   Tier 4 is the largest single contributor at baseline prices.
6. **Timing cost comes from tiers 3 and 4.**
   - The Day-1 tier-2 purchase is not where the compounding comes from: moving it to Day 5 leaves the tier-3/4 days and the outcome unchanged.
   - What timing costs is when tiers 3 and 4 arrive, and that is what the ×2 price in C1 moves (tier 4 from Day 9–10 to Day 17–20).

## 5. Newly unlocked commodities: economy-side sensitivity (D2)

Sets (experiment-local runtime `content_overrides`; the content dataset is unchanged):

| Set | Change |
|---|---|
| baseline | – |
| `newgoods_stock_x2` | Base stock ×2 for all 29 tier-2/3 markets |
| `newgoods_core_hub_k080` | Core exporter hub B at producer price level (K 0.80) for lithium, tungsten/antimony, rare-earth magnets, nickel and wind turbines |

- **Opportunity shares** are recomputed per set from deterministic probe replays under that set's overrides.
- **Use** comes from deterministic replays of all D2 agent games (net worth checked against the store).

![D2 use](figures/d2_use_over_opportunity.svg)

![D2 net worth](figures/d2_net_worth_change.svg)

**Opportunity share** (share of the probe's best trip value that tier-2/3/4 goods offer)

| Tier | baseline | newgoods_stock_x2 | newgoods_core_hub_k080 |
|---|---|---|---|
| 2 | 8.7% | 14.7% | 8.2% |
| 3 | 13.9% | 22.7% | 13.6% |
| 4 | 10.5% | 8.7% | 10.6% |

**Use / opportunity** (tier 2 · tier 3)

| Agent | baseline | newgoods_stock_x2 | newgoods_core_hub_k080 |
|---|---|---|---|
| `arbitrage__pb1` | 0.17 · 0.28 | 0.13 · 0.21 | 0.30 · 0.30 |
| `diversified` | 0.64 · 0.64 | 0.38 · 0.39 | 1.15 · 0.86 |
| `hybrid` | 0.33 · 0.60 | 0.28 · 0.58 | 0.40 · 0.67 |
| `inventory_optimizer__pb1` | 0.20 · 0.52 | 0.14 · 0.55 | 0.29 · 0.62 |
| `inventory_optimizer__pb1__explore_bonus` | 0.20 · 0.51 | 0.14 · 0.54 | 0.28 · 0.60 |
| `route_optimizer__pb1` | 0.34 · 0.41 | 0.31 · 0.34 | 0.47 · 0.45 |

**Profit from tier-2 / tier-3 goods per game** (mean, credits)

| Agent | baseline | newgoods_stock_x2 | newgoods_core_hub_k080 |
|---|---|---|---|
| `arbitrage__pb1` | 10,926 / 13,048 | 13,910 / 15,205 | 19,897 / 13,769 |
| `diversified` | 3,897 / 4,210 | 3,897 / 4,210 | 8,588 / 6,089 |
| `hybrid` | 31,748 / 42,781 | 47,286 / 70,265 | 37,936 / 54,726 |
| `inventory_optimizer__pb1` | 19,632 / 37,353 | 24,898 / 67,219 | 30,175 / 54,304 |
| `inventory_optimizer__pb1__explore_bonus` | 19,580 / 35,723 | 23,748 / 64,203 | 28,152 / 50,579 |
| `route_optimizer__pb1` | 23,528 / 21,697 | 38,213 / 29,696 | 32,801 / 23,791 |

**Final net worth vs the baseline set** (median paired ratio; wins–losses)

| Agent | Baseline median | newgoods_stock_x2 | newgoods_core_hub_k080 |
|---|---|---|---|
| `arbitrage__pb1` | 1,206 k | 1.000 (54–39) | 1.000 (54–37) |
| `diversified` | 181 k | 1.000 (0–0) | 1.000 (51–49) |
| `hybrid` | 1,551 k | 1.003 (52–48) | 1.003 (53–47) |
| `inventory_optimizer__pb1` | 1,599 k | 1.016 (70–30) | 1.005 (60–40) |
| `inventory_optimizer__pb1__explore_bonus` | 1,673 k | 1.011 (77–23) | 1.002 (57–43) |
| `route_optimizer__pb1` | 1,242 k | 0.997 (48–52) | 1.003 (60–38) |

**Diversity** (all D2 agents pooled)

| Measure | baseline | newgoods_stock_x2 | newgoods_core_hub_k080 |
|---|---|---|---|
| commodity effective number | 9.53 | 9.77 | 9.58 |
| top commodity share | 20.3% | 20.0% | 20.2% |
| tier-1 bulk share | 35.7% | 35.1% | 35.5% |
| buy-volume share of tier 2 / 3 / 4 goods | 1.2 / 2.4 / 2.9% | 1.6 / 3.9 / 2.8% | 1.6 / 2.7 / 2.9% |

### Empirical findings

1. **The replays reproduce the stores.** 1,800 of 1,800 replays (6 agents × 100 seeds × 3 sets) reproduce the stored net worth under each set's overrides, so the use and opportunity numbers describe the stored games.
2. **Stock ×2 enlarges the opportunity but not outcomes.**
   - The opportunity share of tier-2 goods rises from 8.7% to 14.7%, and of tier-3 goods from 13.9% to 22.7%.
   - Holding agents earn more on those goods: inventory optimizer's tier-3 profit rises from 37 k to 67 k per game, hybrid's from 43 k to 70 k.
   - Use / opportunity falls, because opportunity grows faster than use.
   - Final net worth changes little:
     - inventory optimizer +1.6% (70–30 seeds);
     - its exploration variant +1.1%;
     - arbitrage, hybrid and route within ±0.3%.
     - `diversified` plays identical games, since stock never limits it.
3. **The core hub (K 0.80) raises use with an almost unchanged opportunity share** (tier 2: 8.2% vs 8.7%).
   - Tier-2 use / opportunity:

     | Agent | Baseline | Core hub |
     |---|---|---|
     | arbitrage | 0.17 | 0.30 |
     | route | 0.34 | 0.47 |
     | inventory optimizer | 0.20 | 0.29 |
     | hybrid | 0.33 | 0.40 |
     | `diversified` | 0.64 | 1.15 |

   - Tier-2 profit per game rises 19–82% for the trading agents (arbitrage 10.9 k → 19.9 k).
   - Net worth changes by +0.0 to +0.5%, so the hub goods replace other trades rather than add value.
4. **Diversity improves slightly.**
   - Commodity effective number: 9.53 at baseline, 9.77 with stock ×2, 9.58 with the core hub.
   - Tier-1 bulk share stays at 35.1–35.7%.
5. **Low use of tier-2/3 goods is not mainly a stock or core-price effect.**
   - Doubling stock or putting a producer-priced hub in the core changes outcomes by at most 1.6%.
   - With D1 (exploration raises use but costs net worth), this points to route choice and distance, not market depth.

### Design judgment

- **Neither override is recommended for adoption on economic grounds.** Both leave outcomes and the upgrade picture essentially unchanged.
- **The core hub is the cheaper way to make the new goods visible.** If the design wants players to trade the tier-2 goods early for variety, it doubles arbitrage and route use of tier-2 goods without shifting balance, and raises diversity slightly. That is a content choice for the owner.
- **Stock ×2 mainly helps logics that hold inventory** (inventory optimizer +1.6%). This is a mild example of different strategies benefiting under different conditions, but too small to matter on its own.
- **The remaining lever is agent-side:** route search that values distant tier-2/3 spreads. That belongs to Agent Lab, not to the economy.

## 6. Round-002 synthesis against the design objective

| Objective | Round-002 evidence (batches 1–2) | Assessment |
|---|---|---|
| Upgrades stay attractive | 1.55–4.97× vs never across all curves and prices tested; every seed favours upgrading; even upgrades from Day 30 give 2.9–3.4× | Met everywhere; the question is how strongly |
| Timing is a meaningful decision | Baseline: `eager` = `pb1` = `pb3`, and a Day-5 start costs nothing. Price ×2 on the linear and moderate curves moves tier 4 to Day 17–20 and makes the tier-4 decision worth 7–20%. Batch 1: price ×4 on the baseline curve also makes it bind (−8% for arbitrage), but leaves only 4 of 8 agents viable | Not met at baseline prices; met at ×2 on the shortlisted curves |
| Working capital matters | `wc` beats `pb1` in every measured cell (+0.4–4.0%) and raises the tier-4 share at ×2 | Met, modestly |
| Trading logic matters independently of capacity | Same leader and runner-up in every cell; leader margin 1.01–1.12; 5/5 logics viable. At ×2, logic also decides whether tier 4 is bought | Met; logic and capacity interact at ×2 |
| Different policies win under different conditions | ×1: `wc` best. ×2 linear/moderate: `eager` best for arbitrage, `wc` > `pb1` for inventory and hybrid | Met across conditions; within one condition, limited by the simple planners |
| No artificial equality | Never-upgrade play stays 1.5–5.0× behind in every cell tested | Respected |

**Overall.** Round-002 points to one candidate direction for confirmation: the **moderate capacity curve with tier-3/4 ship prices ×2**, with no change to the unlock economy. It is the only tested combination that satisfies all five objectives at once while keeping BL-ACC-01.1 within its band. These are exploratory seeds; a candidate becomes a recommendation only after a held-out confirmation round.

## 7. BL-ACC-01 provisional flags: batch-2 measurements

These remain **provisional diagnostic flags**. Nothing is accepted or rejected on them.

| ID | Name | Provisional threshold | Batch-2 observation | Provisional flag |
|---|---|---|---|---|
| BL-ACC-01.1 | Upgrade necessity | paired pb1/never ≤ 3.0 and ≥ 1.5 | median over logics: baseline x1 4.07, linear x1 2.67, moderate x1 3.08, baseline x2 3.65, linear x2 2.22, moderate x2 2.39. Range per cell 1.87–3.46 (min) to 2.29–4.97 (max). A2 caps: tier 2 1.70–1.77, tier 3 2.79–3.00 | baseline x1 flag, linear x1 within, moderate x1 flag, baseline x2 flag, linear x2 within, moderate x2 within |
| BL-ACC-01.2 | Upgrade timing | median first-upgrade day ≥ 3 | Day 1 in every cell (median over all upgrading arms). A2 delayed arms upgrade on their first allowed day (5/10/20/30) by construction | flag (all cells) |
| BL-ACC-01.3 | Leader margin | best/second median ≤ 1.5 | 5 pb1 logics: baseline x1 1.031, linear x1 1.011, moderate x1 1.018, baseline x2 1.118, linear x2 1.058, moderate x2 1.099 | within |
| BL-ACC-01.4 | Rank dominance | report only | `inventory_optimizer` has the highest median in all six cells; `hybrid` second in all six | report |
| BL-ACC-01.5 | Viable trading logics (same policy) | ≥ 4 of 5 within 0.5 × best | baseline x1 5/5, linear x1 5/5, moderate x1 5/5, baseline x2 5/5, linear x2 5/5, moderate x2 5/5 | within |
| BL-ACC-01.6 | Commodity concentration | effective number ≥ 6, top share ≤ 30% | cells: 7.84–9.05 / 22.6–25.2%. D2 sets: baseline 9.53 / 20.3%, newgoods_core_hub_k080 9.58 / 20.2%, newgoods_stock_x2 9.77 / 20.0% | within |
| BL-ACC-01.7 | Unlock use / opportunity | best agent ≥ 0.5 per tier | best D2 agent (tier 2 / 3 / 4): baseline 0.64 / 0.64 / 3.04, newgoods_core_hub_k080 1.15 / 0.86 / 2.97, newgoods_stock_x2 0.38 / 0.58 / 3.69. The best is the `diversified` reference agent (median 181 k); the other five agents reach 0.13–0.47 on tier 2 | within (best agent); other agents below 0.5 on tier 2 in every set |
| BL-ACC-01.8 | Early-profit share | median ≤ 0.6 | tier-1 profit share, median over agents: 0.41–0.48 | within |
| BL-ACC-01.9 | Loss-rounding immunity | review if ≥ 0.8 | not measured in batch 2 (round-001: 0.52) | not measured |
| BL-ACC-01.10 | Insurance EV | 0.95–1.02 | not measured in batch 2 (round-001: 0.969) | not measured |
| BL-ACC-01.11 | Day-60 valuation | held gain / NW ≤ 2% | max agent mean per cell 0.08–0.11% | within |
| BL-ACC-01.12 | Severe setbacks | ≤ 5% below start cash | no game below start cash in any cell. Lowest agent Day-10 p10 per cell: 31–44 k (lower at ×2) | within |
| BL-ACC-01.13 | Skill gap | deferred | not measured (no novice agent) | deferred |

**Reading the flags.**

- **.1:** the baseline curve flags at both prices (4.07 and 3.65), and moderate ×1 sits just above the band (3.08). Linear ×1 (2.67), linear ×2 (2.22) and moderate ×2 (2.39) fall inside it.
- **.2 flags in every cell.** The first upgrade is still Day 1, because tier 2 pays back at once under every curve and price tested; the ×2 price applies only to tiers 3 and 4. A2 shows that forcing a Day-5 start costs nothing (−0.04% and +0.07%), so the flag measures when agents act, not a cost.
- **.7:** on tier 2 this threshold is met only by the `diversified` reference agent, which trades broadly but earns little. Neither D2 override lifts the other agents to 0.5 on tier 2.
- **No cell crosses .3, .5, .6, .8, .11 or .12.**

## 8. Agent Lab 0.2.0: adoption and deployment status

| Item | Status |
|---|---|
| Agent Lab | `ec7e675`, tag `v0.2.0`, on Agent Lab `main` |
| Balance Lab | `main` fast-forwarded to `525a583` (0.2.0 dependency lock, A2 spec, regression records) and pushed |
| Flip-2 | `~/im/current` → `bl-525a583`; `bl-c0ea0f4` (0.1.0) kept for rollback; switched only after the C1/C1b/D2 jobs had finished |
| Device checks | Portability 4/4, engine suite, content 79/79, Agent Lab suite and Balance Lab suite (39) all OK through `farm-run --worker-lock` |
| Regression | 10,040 round-001 games identical (before merge); A2 Day-1 arms identical to A1; 1,800 D2 replays identical under 0.2.0 |
| Compatibility | Specs pinned to 0.1.0 are refused under the 0.2.0 lock. C1, C1b and D2 round records were written from a checkout of `c0ea0f4` with the 0.1.0 vendor; A2's from `main` |
| Unchanged | Flip Farm scheduler, engine, content, news images, economic parameters |

## 9. Flip-2 operations

| Job | Games | Job time | Games/min | Battery °C | SoC mean / max °C | Throttling / cpufreq caps | Peak worker RSS | Min free |
|---|---|---|---|---|---|---|---|---|
| `r002-c1-1` | 3,293 | 55.0 min | 59.8 | 13.2–24.2 | 33.6 / 37.5 | 0 / 0 | 112.2 MB | 222.35 GB |
| `r002-c1-2` | 7 | 0.1 min | 80.8 | 22.9–24.2 | 29.4 / 31.3 | 0 / 0 | 0.0 MB | 222.29 GB |
| `r002-c1b-1` | 900 | 17.9 min | 50.1 | 22.9–22.9 | 35.9 / 37.5 | 0 / 0 | 108.1 MB | 222.28 GB |
| `r002-d2-1` | 2,100 | 38.5 min | 54.6 | 21.7–21.7 | 34.1 / 36.0 | 0 / 0 | 110.1 MB | 222.25 GB |
| `r002-a2-1` | 1,400 | 32.5 min | 43.1 | 19.2–20.4 | 32.9 / 34.0 | 0 / 0 | 108.1 MB | 222.2 GB |
| **Total** | **7,700** | **2.40 h** | **53.5** | | | | | |

- **Chained bounded jobs.**
  - Every job used `--max-seconds 3300` with 2 workers, class `secondary`, through the existing scheduler.
  - The bound stops new games from being claimed; the game in flight then finishes (`r002-c1-1` ended at 3,301.6 s).
  - C1 needed a second job for its last 7 games.
- **Collection and merging.** Each job's results were collected with sha256 verification and merged into the Mac store, with integrity `ok` after every merge.
- **Runtime.** Job time was 2.40 h against the 2.3 h estimate (+4%). D2 and A2 contain more slow, late-game-heavy agents than the calibration set.
- **Storage.**
  - The device stores (63 MB) were moved to `~/im/state/.trash-round-002-batch-2/`, not deleted.
  - Device free space is 207 GB.
- **Batch-2 logs.** `runs/round-002-b2-ops/` (C1, C1b, D2) and `runs/round-002-a2-ops/` (A2) are git-ignored; `ops.json` summarises them.

## 10. Recommended next steps (proposals only; nothing started)

Proposals only. Each needs owner approval before anything starts.

1. **Held-out confirmation of the candidate economy** (round-003).
   - Moderate curve with tier-3/4 price ×2, against baseline and linear ×2.
   - Run on new held-out seeds with the A1 agent population (all logics × never / eager / pb1 / wc).
   - This is the first step that could turn a candidate into a recommendation.
2. **A horizon-aware upgrade policy** (Agent Lab 0.3.0, implemented separately and regression-verified like 0.2.0).
   - A payback rule that counts the remaining days and the capacity actually usable.
   - It would show whether the tier-4 decision at ×2 has a findable right answer, or whether `eager` is simply the best available rule. Without it, the claim that "timing is a meaningful decision" rests on two crude heuristics.
3. **A2 under the candidate cell.**
   - The delay curve and tier caps under moderate ×2.
   - This measures how much timing is worth when tier 4 arrives on Day 16–20 instead of Day 9.
4. **Unlock economy: no change proposed.** The open question is agent-side route search. The core hub stays available as a content option for visibility (§5).
5. **BL-ACC-01.** Keep the framework provisional. Consider redefining .2 (first upgrade day) to measure the tier-3/4 timing that A2 shows to matter. Measure .9, .10 and .13 in the confirmation round.

## 11. Result stores, hashes and reproduction

Archived outside git under `~/Archives/industrial-merchant/balance-lab/round-002-batch-2/`, each folder with a `SHA256SUMS` file:

| File | sha256 |
|---|---|
| `stores/r002-a2-upgrade-timing.flip2.sqlite` | `6d629e4cccf999d2bbf8e52bc1cf41ff7066ee1b84cf2c5cb882ebeb0e981e05` |
| `stores/r002-c1-capacity-x-price.flip2.sqlite` | `ee8db6abf02a8aa595e450c0e7d06553b8fe3356ac3e3359a97ea4be95f755fd` |
| `stores/r002-c1b-capacity-wc.flip2.sqlite` | `7cfce5debaa61a469ea3d6772fc10e815dd48598cd5e0e1b637579d64ba374dd` |
| `stores/r002-d2-unlock-economy.flip2.sqlite` | `872366cf3ff1daf8ad5f6829332ac122e6ff06f6d3c5606e749b0a6a6ce5d560` |
| `runs-jsonl/r002-a2-upgrade-timing.runs.jsonl` | `03e0e0dda00ff904ef541ce71795e0d8afe3b9c0cb4159eabd7cbd0cd46dcf3b` |
| `runs-jsonl/r002-c1-capacity-x-price.runs.jsonl` | `bc741ff3bef7988ab08c32aa9f42cc81a2e5db8a05d3308004204c0d4bda92bf` |
| `runs-jsonl/r002-c1b-capacity-wc.runs.jsonl` | `b7914591c46fe84877e6425ddf7d774a8822fb0d7726d0194086f5d7bb98bb13` |
| `runs-jsonl/r002-d2-unlock-economy.runs.jsonl` | `72046fbe8181663d36fb921a067fb52473d75a6d0d56c12d95917076cb0ad4ec` |

The stores are the Mac-side merged Flip-2 stores; the Mac reference stores (`runs/*-mac`) are identical game by game.

**Reproduction.**

- Experiments pinned to Agent Lab 0.1.0 (round-001, batch 1, C1, C1b, D2) reproduce from Balance Lab commit `c0ea0f4`, or any commit with the 0.1.0 lock.
- A2 reproduces from `main` (0.2.0 lock).
- Under each lock, specs pinned to the other version are refused by design.

```bash
git checkout c0ea0f4 && scripts/fetch_deps.sh   # 0.1.0 lock; use main (0.2.0) for A2
```

```bash
python3 -m im_balance_lab run specs/<spec>.json --state runs/<dir>
```

```bash
python3 scripts/analysis/compare_stores.py runs/<dir>/state.sqlite <archived store>
```

```bash
python3 scripts/analysis/round002b2.py <out> --stores <dir>
```

## Files

| Path | Contents |
|---|---|
| `README.md` | This report |
| `analysis.json` | Every statistic quoted here, from `scripts/analysis/round002b2.py` |
| `ops.json` | Per-job Flip-2 operations |
| `verify-plans-*.json` | Pre-submission verification records (identical on the Mac and on Flip-2) |
| `figures/` | Plots |
| `<experiment>/` | The `im_balance_lab round` record per experiment. Per-game `runs.jsonl` is archived outside git. |
