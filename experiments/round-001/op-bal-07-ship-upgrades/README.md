# op-bal-07-ship-upgrades

- Previous round: none
- Hypothesis: Early ship upgrades and capital compounding: timing to each tier, payback, volume before/after, sensitivity to starting cash and ship prices.
- Rationale: 
- Decision: none (evidence only; human review required)

# op-bal-07-ship-upgrades (v1, interaction)

**Question:** Early ship upgrades and capital compounding: timing to each tier, payback, volume before/after, sensitivity to starting cash and ship prices.

- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.
- OP-EVAL-02 (register text): Starting cash
- OP-SHIP-01 (register text): Tier count and cargo capacity per tier
- OP-SHIP-02 (register text): Upgrade cost (new ship price) per tier

Plan `p-87acf2025516dd2fb9b12be4`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `7cad647bf13bce71c1a95f092fbfa49f38a55bea`. Seeds: 1000..1059 (60). Runs: {"planned": 0, "running": 0, "completed": 4320, "incomplete": 0, "failed": 0, "error": 0, "total": 4320}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 4 | 1.2698 | 1.0 | 8.1657 | 0.0 | yes |
| ship.t2.price=9000,start.cash=2500 | `{"ship.t2.price": 9000, "start.cash": 2500}` | 4 | 1.3075 | 1.0 | 8.2232 | 0.0 |  |
| ship.t2.price=9000,start.cash=10000 | `{"ship.t2.price": 9000, "start.cash": 10000}` | 4 | 1.2665 | 1.0 | 8.0548 | 0.0 |  |
| ship.t2.price=18000,start.cash=2500 | `{"ship.t2.price": 18000, "start.cash": 2500}` | 4 | 1.275 | 2.0 | 8.2437 | 0.0 | yes |
| ship.t2.price=18000,start.cash=5000 | `{"ship.t2.price": 18000, "start.cash": 5000}` | 4 | 1.2715 | 2.0 | 8.2192 | 0.0 | yes |
| ship.t2.price=18000,start.cash=10000 | `{"ship.t2.price": 18000, "start.cash": 10000}` | 4 | 1.2564 | 1.0 | 8.1147 | 0.0 | yes |
| ship.t2.price=36000,start.cash=2500 | `{"ship.t2.price": 36000, "start.cash": 2500}` | 3 | 1.2485 | 5.0 | 8.0913 | 0.0 | yes |
| ship.t2.price=36000,start.cash=5000 | `{"ship.t2.price": 36000, "start.cash": 5000}` | 3 | 1.2597 | 5.0 | 8.008 | 0.0 |  |
| ship.t2.price=36000,start.cash=10000 | `{"ship.t2.price": 36000, "start.cash": 10000}` | 3 | 1.242 | 5.0 | 7.8349 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,089,596 | 1,089,606 (1,068,795..1,110,611) | 953,233 | 1,230,047 | 1.0 | {"4": 60} | 27,045 | 0.0 |
| arbitrage | 60/60 | 256,696 | 259,520 (250,863..268,842) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth | 60/60 | 1,215,647 | 1,223,900 (1,201,393..1,246,127) | 1,081,032 | 1,374,643 | 1.0 | {"4": 60} | 34,778 | 0.0 |
| growth_noupgrade | 60/60 | 256,696 | 259,520 (250,497..268,693) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth_slow_payback | 60/60 | 1,215,647 | 1,223,900 (1,202,736..1,246,043) | 1,081,032 | 1,374,643 | 1.0 | {"4": 60} | 34,778 | 0.0 |
| hybrid | 60/60 | 1,543,589 | 1,545,837 (1,517,891..1,573,679) | 1,392,432 | 1,715,150 | 1.0 | {"4": 60} | 75,666 | 0.0 |
| route_optimizer | 60/60 | 308,295 | 299,291 (287,775..310,586) | 217,695 | 362,047 | - | {"1": 60} | 7,897 | 0.0 |
- growth − growth_noupgrade: median 949,982, mean CI [945217.97, 982663.84], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [0.0, 0.0], 0-0, p=None
- hybrid − route_optimizer: median 1,244,204, mean CI [1223066.0083, 1273166.96], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9496, "2": 0.0111, "3": 0.0158, "4": 0.0235}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9747, "2": 0.0253}, "3": {"1": 0.938, "2": 0.0175, "3": 0.0445}, "4": {"1": 0.7894, "2": 0.0214, "3": 0.0499, "4": 0.1392}}, "commodity_effective_number": 8.1657, "commodity_hhi": 0.122463, "country_effective_number": 3.5192, "route_effective_number": 7.4145, "top_route_share": 0.221}

## ship.t2.price=9000,start.cash=2500

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,059,093 | 1,060,107 (1,039,849..1,080,940) | 938,320 | 1,197,737 | 1.0 | {"4": 60} | 26,487 | 0.0 |
| arbitrage | 60/60 | 253,349 | 256,696 (247,495..265,583) | 200,459 | 325,017 | - | {"1": 60} | 5,668 | 0.0 |
| growth | 60/60 | 1,169,074 | 1,183,479 (1,160,100..1,207,001) | 1,035,654 | 1,337,401 | 2.0 | {"4": 60} | 33,438 | 0.0 |
| growth_noupgrade | 60/60 | 253,349 | 256,887 (247,633..266,524) | 200,459 | 325,017 | - | {"1": 60} | 5,721 | 0.0 |
| growth_slow_payback | 60/60 | 1,169,074 | 1,177,110 (1,148,720..1,204,666) | 987,358 | 1,337,401 | 2.0 | {"3": 1, "4": 59} | 33,378 | 0.0 |
| hybrid | 60/60 | 1,528,511 | 1,504,005 (1,470,157..1,534,886) | 1,310,837 | 1,680,562 | 1.0 | {"4": 60} | 75,563 | 0.0 |
| route_optimizer | 60/60 | 303,977 | 296,447 (284,688..306,782) | 214,379 | 358,413 | - | {"1": 60} | 7,903 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -14,896 (4-56, p=0.0); arbitrage -3,575 (12-48, p=3e-06); growth -31,925 (11-49, p=1e-06); growth_noupgrade -3,552 (13-47, p=1.2e-05); growth_slow_payback -31,925 (11-49, p=1e-06); hybrid -30,186 (20-40, p=0.013489); route_optimizer -3,625 (7-53, p=0.0)
- growth − growth_noupgrade: median 911,419, mean CI [906640.42, 948135.88], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [-19108.39, 0.0], 0-1, p=1.0
- hybrid − route_optimizer: median 1,217,646, mean CI [1177489.4317, 1235309.0617], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9489, "2": 0.0111, "3": 0.0164, "4": 0.0236}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9761, "2": 0.0239}, "3": {"1": 0.9384, "2": 0.0164, "3": 0.0452}, "4": {"1": 0.7886, "2": 0.0228, "3": 0.0505, "4": 0.138}}, "commodity_effective_number": 8.2232, "commodity_hhi": 0.121607, "country_effective_number": 3.5152, "route_effective_number": 7.3879, "top_route_share": 0.2159}

## ship.t2.price=9000,start.cash=10000

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,099,249 | 1,105,083 (1,082,477..1,126,802) | 976,783 | 1,243,541 | 1.0 | {"4": 60} | 27,428 | 0.0 |
| arbitrage | 60/60 | 259,718 | 263,629 (254,109..273,938) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth | 60/60 | 1,261,160 | 1,269,264 (1,246,496..1,290,541) | 1,124,857 | 1,426,152 | 1.0 | {"4": 60} | 34,357 | 0.0 |
| growth_noupgrade | 60/60 | 259,718 | 263,629 (254,778..273,587) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth_slow_payback | 60/60 | 1,261,160 | 1,269,264 (1,246,942..1,292,770) | 1,124,857 | 1,426,152 | 1.0 | {"4": 60} | 34,357 | 0.0 |
| hybrid | 60/60 | 1,597,298 | 1,594,492 (1,563,155..1,626,839) | 1,416,030 | 1,791,822 | 1.0 | {"4": 60} | 76,260 | 0.0 |
| route_optimizer | 60/60 | 310,056 | 304,285 (293,878..314,804) | 223,809 | 371,300 | - | {"1": 60} | 7,825 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive 17,590 (46-14, p=4.2e-05); arbitrage 5,902 (46-14, p=4.2e-05); growth 35,022 (54-6, p=0.0); growth_noupgrade 5,902 (46-14, p=4.2e-05); growth_slow_payback 35,022 (54-6, p=0.0); hybrid 37,690 (46-14, p=4.2e-05); route_optimizer 6,112 (47-13, p=1.2e-05)
- growth − growth_noupgrade: median 1,008,844, mean CI [985068.985, 1026018.81], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [0.0, 0.0], 0-0, p=None
- hybrid − route_optimizer: median 1,285,095, mean CI [1261884.47, 1318397.9267], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9504, "2": 0.0109, "3": 0.0157, "4": 0.023}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9745, "2": 0.0255}, "3": {"1": 0.939, "2": 0.0163, "3": 0.0447}, "4": {"1": 0.7855, "2": 0.0226, "3": 0.0515, "4": 0.1404}}, "commodity_effective_number": 8.0548, "commodity_hhi": 0.12415, "country_effective_number": 3.5144, "route_effective_number": 7.362, "top_route_share": 0.2299}

## ship.t2.price=18000,start.cash=2500

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,041,690 | 1,040,998 (1,017,745..1,064,593) | 844,610 | 1,197,225 | 1.0 | {"4": 60} | 25,388 | 0.0 |
| arbitrage | 60/60 | 253,349 | 256,696 (247,260..266,849) | 200,459 | 325,017 | - | {"1": 60} | 5,668 | 0.0 |
| growth | 60/60 | 1,142,698 | 1,143,848 (1,123,396..1,165,284) | 1,002,162 | 1,281,561 | 4.0 | {"4": 60} | 31,476 | 0.0 |
| growth_noupgrade | 60/60 | 253,349 | 256,887 (247,897..267,097) | 200,459 | 325,017 | - | {"1": 60} | 5,721 | 0.0 |
| growth_slow_payback | 60/60 | 1,142,698 | 1,143,848 (1,119,485..1,164,936) | 1,002,162 | 1,281,561 | 4.0 | {"4": 60} | 31,476 | 0.0 |
| hybrid | 60/60 | 1,456,989 | 1,427,788 (1,392,492..1,460,489) | 1,163,524 | 1,632,435 | 2.0 | {"4": 60} | 71,536 | 0.0 |
| route_optimizer | 60/60 | 303,977 | 296,447 (286,564..306,748) | 214,379 | 358,413 | - | {"1": 60} | 7,903 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -41,069 (6-54, p=0.0); arbitrage -3,575 (12-48, p=3e-06); growth -74,310 (3-57, p=0.0); growth_noupgrade -3,552 (13-47, p=1.2e-05); growth_slow_payback -74,310 (3-57, p=0.0); hybrid -106,393 (3-57, p=0.0); route_optimizer -3,625 (7-53, p=0.0)
- growth − growth_noupgrade: median 889,265, mean CI [865530.0533, 906126.3733], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [0.0, 0.0], 0-0, p=None
- hybrid − route_optimizer: median 1,154,222, mean CI [1100932.8367, 1159551.56], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.947, "2": 0.0109, "3": 0.0166, "4": 0.0255}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9772, "2": 0.0228}, "3": {"1": 0.9394, "2": 0.0162, "3": 0.0444}, "4": {"1": 0.7868, "2": 0.021, "3": 0.0494, "4": 0.1429}}, "commodity_effective_number": 8.2437, "commodity_hhi": 0.121305, "country_effective_number": 3.5074, "route_effective_number": 7.327, "top_route_share": 0.2117}

## ship.t2.price=18000,start.cash=5000

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,061,482 | 1,064,607 (1,041,512..1,088,148) | 934,309 | 1,206,534 | 1.0 | {"4": 60} | 26,261 | 0.0 |
| arbitrage | 60/60 | 256,696 | 259,520 (250,247..269,112) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth | 60/60 | 1,159,826 | 1,172,865 (1,151,494..1,194,666) | 1,057,538 | 1,346,915 | 3.0 | {"4": 60} | 34,164 | 0.0 |
| growth_noupgrade | 60/60 | 256,696 | 259,520 (250,238..268,060) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth_slow_payback | 60/60 | 1,159,826 | 1,172,865 (1,150,753..1,194,065) | 1,057,538 | 1,346,915 | 3.0 | {"4": 60} | 34,164 | 0.0 |
| hybrid | 60/60 | 1,474,708 | 1,482,403 (1,449,584..1,512,895) | 1,289,270 | 1,674,976 | 2.0 | {"4": 60} | 71,137 | 0.0 |
| route_optimizer | 60/60 | 308,295 | 299,291 (287,238..309,294) | 217,695 | 362,047 | - | {"1": 60} | 7,897 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -18,497 (11-49, p=1e-06); arbitrage 0 (0-0, p=None); growth -39,384 (11-49, p=1e-06); growth_noupgrade 0 (0-0, p=None); growth_slow_payback -39,384 (11-49, p=1e-06); hybrid -39,453 (15-45, p=0.000135); route_optimizer 0 (0-0, p=None)
- growth − growth_noupgrade: median 906,233, mean CI [893476.6283, 932594.9117], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [0.0, 0.0], 0-0, p=None
- hybrid − route_optimizer: median 1,194,763, mean CI [1154585.5, 1212490.8033], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9493, "2": 0.0111, "3": 0.0162, "4": 0.0234}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9756, "2": 0.0244}, "3": {"1": 0.9378, "2": 0.0169, "3": 0.0453}, "4": {"1": 0.7941, "2": 0.0211, "3": 0.0487, "4": 0.1361}}, "commodity_effective_number": 8.2192, "commodity_hhi": 0.121666, "country_effective_number": 3.5189, "route_effective_number": 7.3888, "top_route_share": 0.2161}

## ship.t2.price=18000,start.cash=10000

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,079,113 | 1,083,850 (1,064,221..1,105,071) | 956,725 | 1,214,234 | 1.0 | {"4": 60} | 26,876 | 0.0 |
| arbitrage | 60/60 | 259,718 | 263,629 (253,523..273,926) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth | 60/60 | 1,225,384 | 1,225,482 (1,204,130..1,246,810) | 1,086,683 | 1,359,999 | 2.0 | {"4": 60} | 35,209 | 0.0 |
| growth_noupgrade | 60/60 | 259,718 | 263,629 (254,159..272,693) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth_slow_payback | 60/60 | 1,225,384 | 1,225,482 (1,203,741..1,248,671) | 1,086,683 | 1,359,999 | 2.0 | {"4": 60} | 35,209 | 0.0 |
| hybrid | 60/60 | 1,539,616 | 1,528,315 (1,496,662..1,560,743) | 1,297,676 | 1,703,167 | 1.0 | {"4": 60} | 75,327 | 0.0 |
| route_optimizer | 60/60 | 310,056 | 304,285 (292,211..314,244) | 223,809 | 371,300 | - | {"1": 60} | 7,825 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -2,687 (18-42, p=0.00267); arbitrage 5,902 (46-14, p=4.2e-05); growth -208 (30-30, p=1.0); growth_noupgrade 5,902 (46-14, p=4.2e-05); growth_slow_payback -208 (30-30, p=1.0); hybrid -3,793 (29-31, p=0.897422); route_optimizer 6,112 (47-13, p=1.2e-05)
- growth − growth_noupgrade: median 959,260, mean CI [941961.845, 980716.755], 60-0, p=0.0
- growth_slow_payback − growth: median 0, mean CI [0.0, 0.0], 0-0, p=None
- hybrid − route_optimizer: median 1,227,226, mean CI [1193234.3533, 1250561.72], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9498, "2": 0.0112, "3": 0.0155, "4": 0.0235}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9746, "2": 0.0254}, "3": {"1": 0.9398, "2": 0.0173, "3": 0.043}, "4": {"1": 0.7894, "2": 0.0221, "3": 0.049, "4": 0.1394}}, "commodity_effective_number": 8.1147, "commodity_hhi": 0.123233, "country_effective_number": 3.5148, "route_effective_number": 7.3588, "top_route_share": 0.2254}

## ship.t2.price=36000,start.cash=2500

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 988,074 | 985,723 (963,759..1,005,869) | 830,662 | 1,105,451 | 5.0 | {"4": 60} | 24,704 | 0.0 |
| arbitrage | 60/60 | 253,349 | 256,696 (247,404..265,760) | 200,459 | 325,017 | - | {"1": 60} | 5,668 | 0.0 |
| growth | 60/60 | 1,080,664 | 1,088,630 (1,061,508..1,113,648) | 920,944 | 1,266,767 | 7.0 | {"4": 60} | 30,240 | 0.0 |
| growth_noupgrade | 60/60 | 253,349 | 256,887 (246,805..267,398) | 200,459 | 325,017 | - | {"1": 60} | 5,721 | 0.0 |
| growth_slow_payback | 60/60 | 261,319 | 476,998 (387,442..580,288) | 201,575 | 1,160,732 | 6.0 | {"1": 44, "4": 16} | 11,691 | 0.0 |
| hybrid | 60/60 | 1,349,194 | 1,351,102 (1,318,323..1,387,713) | 1,106,531 | 1,566,920 | 5.0 | {"4": 60} | 66,306 | 0.0 |
| route_optimizer | 60/60 | 303,977 | 296,447 (285,542..306,651) | 214,379 | 358,413 | - | {"1": 60} | 7,903 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -100,903 (2-58, p=0.0); arbitrage -3,575 (12-48, p=3e-06); growth -130,112 (1-59, p=0.0); growth_noupgrade -3,552 (13-47, p=1.2e-05); growth_slow_payback -925,331 (1-59, p=0.0); hybrid -183,843 (3-57, p=0.0); route_optimizer -3,625 (7-53, p=0.0)
- growth − growth_noupgrade: median 834,864, mean CI [806267.2833, 856589.345], 60-0, p=0.0
- growth_slow_payback − growth: median -774,652, mean CI [-708121.3283, -514270.4767], 1-44, p=0.0
- hybrid − route_optimizer: median 1,071,904, mean CI [1025029.4, 1085666.31], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9443, "2": 0.012, "3": 0.0171, "4": 0.0266}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9761, "2": 0.0239}, "3": {"1": 0.9365, "2": 0.0178, "3": 0.0456}, "4": {"1": 0.7831, "2": 0.0221, "3": 0.0485, "4": 0.1463}}, "commodity_effective_number": 8.0913, "commodity_hhi": 0.12359, "country_effective_number": 3.4873, "route_effective_number": 7.2063, "top_route_share": 0.2269}

## ship.t2.price=36000,start.cash=5000

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,022,782 | 1,013,190 (989,587..1,035,343) | 846,950 | 1,157,236 | 5.0 | {"4": 60} | 25,715 | 0.0 |
| arbitrage | 60/60 | 256,696 | 259,520 (250,436..270,120) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth | 60/60 | 1,107,223 | 1,117,906 (1,095,368..1,140,949) | 981,108 | 1,277,864 | 7.0 | {"4": 60} | 30,805 | 0.0 |
| growth_noupgrade | 60/60 | 256,696 | 259,520 (250,276..268,948) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| growth_slow_payback | 60/60 | 268,319 | 566,419 (466,740..677,332) | 205,923 | 1,242,666 | 6 | {"1": 39, "4": 21} | 13,871 | 0.0 |
| hybrid | 60/60 | 1,394,728 | 1,392,142 (1,357,042..1,428,235) | 1,199,681 | 1,605,777 | 5.0 | {"4": 60} | 68,619 | 0.0 |
| route_optimizer | 60/60 | 308,295 | 299,291 (288,346..310,062) | 217,695 | 362,047 | - | {"1": 60} | 7,897 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -76,141 (5-55, p=0.0); arbitrage 0 (0-0, p=None); growth -98,191 (3-57, p=0.0); growth_noupgrade 0 (0-0, p=None); growth_slow_payback -902,342 (1-59, p=0.0); hybrid -143,908 (4-56, p=0.0); route_optimizer 0 (0-0, p=None)
- growth − growth_noupgrade: median 856,211, mean CI [836661.935, 879502.89], 60-0, p=0.0
- growth_slow_payback − growth: median -783,365, mean CI [-647671.6817, -443421.5183], 1-40, p=0.0
- hybrid − route_optimizer: median 1,110,838, mean CI [1061287.9233, 1124203.5183], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9446, "2": 0.0112, "3": 0.0175, "4": 0.0267}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9762, "2": 0.0238}, "3": {"1": 0.937, "2": 0.0163, "3": 0.0467}, "4": {"1": 0.7796, "2": 0.0203, "3": 0.0512, "4": 0.1489}}, "commodity_effective_number": 8.008, "commodity_hhi": 0.124875, "country_effective_number": 3.492, "route_effective_number": 7.2326, "top_route_share": 0.2299}

## ship.t2.price=36000,start.cash=10000

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 60/60 | 1,053,755 | 1,047,773 (1,024,168..1,070,348) | 894,917 | 1,198,959 | 5.0 | {"4": 60} | 25,341 | 0.0 |
| arbitrage | 60/60 | 259,718 | 263,629 (254,914..273,893) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth | 60/60 | 1,163,105 | 1,165,111 (1,141,664..1,187,747) | 1,013,873 | 1,314,322 | 6.0 | {"4": 60} | 32,784 | 0.0 |
| growth_noupgrade | 60/60 | 259,718 | 263,629 (254,046..274,522) | 208,771 | 346,049 | - | {"1": 60} | 5,503 | 0.0 |
| growth_slow_payback | 60/60 | 274,980 | 527,406 (430,318..636,404) | 214,775 | 1,232,472 | 5.0 | {"1": 42, "4": 18} | 14,076 | 0.0 |
| hybrid | 60/60 | 1,444,548 | 1,440,282 (1,403,322..1,472,326) | 1,242,759 | 1,655,000 | 4.0 | {"4": 60} | 71,453 | 0.0 |
| route_optimizer | 60/60 | 310,056 | 304,285 (294,107..314,721) | 223,809 | 371,300 | - | {"1": 60} | 7,825 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -37,856 (15-45, p=0.000135); arbitrage 5,902 (46-14, p=4.2e-05); growth -61,240 (12-48, p=3e-06); growth_noupgrade 5,902 (46-14, p=4.2e-05); growth_slow_payback -917,728 (2-58, p=0.0); hybrid -97,678 (7-53, p=0.0); route_optimizer 6,112 (47-13, p=1.2e-05)
- growth − growth_noupgrade: median 900,585, mean CI [880019.8, 923534.015], 60-0, p=0.0
- growth_slow_payback − growth: median -870,131, mean CI [-744497.0583, -528656.925], 2-43, p=0.0
- hybrid − route_optimizer: median 1,144,548, mean CI [1104385.2217, 1166027.9683], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9452, "2": 0.0116, "3": 0.0168, "4": 0.0264}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9734, "2": 0.0266}, "3": {"1": 0.9374, "2": 0.016, "3": 0.0466}, "4": {"1": 0.7786, "2": 0.0215, "3": 0.0492, "4": 0.1507}}, "commodity_effective_number": 7.8349, "commodity_hhi": 0.127634, "country_effective_number": 3.4776, "route_effective_number": 7.1023, "top_route_share": 0.2433}
