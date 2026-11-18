# baseline-characterization

- Previous round: none
- Hypothesis: All 14 agents on the current baseline: outcome distributions, progression, diversity, risk and economy metrics.
- Rationale: 
- Decision: none (evidence only; human review required)

# baseline-characterization (v1, characterization)

**Question:** All 14 agents on the current baseline: outcome distributions, progression, diversity, risk and economy metrics.

- OP-EVAL-02 (register text): Starting cash
- OP-BAL-02 (register text): Profit per cargo slot across low-price and high-price goods (22-520 credits per unit under the one-unit-one-slot rule, OP-GAME-06). Check that cheap goods stay worth carrying.
- OP-BAL-03 (register text): Late-game dominance: whether tier-4 goods (chipmaking equipment, power transformers, humanoid and construction machinery) crowd out every earlier good once Feronica opens.
- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.

Plan `p-be88377462ff013f5f32b577`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `7cad647bf13bce71c1a95f092fbfa49f38a55bea`. Seeds: 1000..1199 (200). Runs: {"planned": 0, "running": 0, "completed": 3000, "incomplete": 0, "failed": 0, "error": 0, "total": 3000}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 3 | 1.2814 | 1.0 | 8.5662 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 200/200 | 1,082,865 | 1,083,979 (1,072,077..1,095,528) | 937,020 | 1,222,794 | 1.0 | {"4": 200} | 28,533 | 0.0 |
| arbitrage | 200/200 | 255,063 | 258,789 (253,834..264,114) | 206,517 | 318,246 | - | {"1": 200} | 5,976 | 0.0 |
| conservative | 200/200 | 231,873 | 232,270 (228,849..235,548) | 194,152 | 275,761 | - | {"1": 200} | 6,625 | 0.0 |
| diversified | 200/200 | 181,035 | 182,349 (179,892..185,019) | 154,505 | 213,445 | - | {"1": 200} | 8,097 | 0.0 |
| growth | 200/200 | 1,212,154 | 1,218,025 (1,204,981..1,232,071) | 1,071,196 | 1,380,705 | 1.0 | {"4": 200} | 36,190 | 0.0 |
| hybrid | 200/200 | 1,553,300 | 1,556,546 (1,540,512..1,572,858) | 1,370,469 | 1,728,889 | 1.0 | {"4": 200} | 77,675 | 0.0 |
| inventory_optimizer | 200/200 | 454,504 | 456,569 (450,427..462,771) | 389,621 | 539,845 | - | {"1": 200} | 15,467 | 0.0 |
| lifestyle | 200/200 | 247,720 | 252,463 (247,515..257,344) | 204,258 | 311,120 | - | {"1": 200} | 6,007 | 0.0 |
| local | 200/200 | 10,529 | 10,820 (10,476..11,191) | 7,196 | 15,474 | - | {"1": 200} | 536 | 0.005 |
| news | 200/200 | 257,075 | 261,928 (256,443..267,248) | 211,520 | 333,206 | - | {"1": 200} | 5,996 | 0.0 |
| passive | 200/200 | 7,280 | 7,280 (7,280..7,280) | 7,280 | 7,280 | - | {"1": 200} | 0 | 0.0 |
| random | 200/200 | 1,541 | 1,497 (1,241..1,760) | -1,634 | 4,620 | 10.0 | {"1": 90, "2": 110} | 929 | 0.97 |
| route_optimizer | 200/200 | 304,195 | 305,452 (299,854..311,125) | 234,800 | 367,809 | - | {"1": 200} | 8,060 | 0.0 |
| trend | 200/200 | 250,180 | 254,971 (250,550..259,424) | 206,066 | 312,915 | - | {"1": 200} | 6,152 | 0.0 |
- hybrid − local: median 1,541,402, mean CI [1530325.102, 1561430.108], 200-0, p=0.0
- growth − arbitrage: median 949,957, mean CI [947394.666, 971021.658], 200-0, p=0.0
- route_optimizer − arbitrage: median 49,694, mean CI [41269.231, 52475.7225], 172-28, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009264, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.415524, "2": 0.451706, "3": 0.451413, "4": 0.471809}, "country_price_dispersion_cv": 0.146255, "inventory_ratio": 1.000018, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 200, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9381, "2": 0.0118, "3": 0.0181, "4": 0.0319}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9686, "2": 0.0314}, "3": {"1": 0.9245, "2": 0.0193, "3": 0.0562}, "4": {"1": 0.7321, "2": 0.0202, "3": 0.0551, "4": 0.1926}}, "commodity_effective_number": 8.5662, "commodity_hhi": 0.116738, "country_effective_number": 3.6337, "route_effective_number": 8.1861, "top_route_share": 0.2044}
