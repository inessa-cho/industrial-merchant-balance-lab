# smoke-001 (v1, smoke)

**Question:** Lab validation: do parameter sets apply, stay isolated, pair correctly, resume, aggregate, reproduce and instrument? Not a balance study.

- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.
- OP-BAL-06 (register text): Small-position accident losses. The loss is `floor(quantity × loss_rate)` per commodity, so a position below `1 / loss_rate` units (4 at the 25% baseline) loses nothing. Spreading cargo across many small positions may reduce or eliminate accident losses. Measure whether this becomes a dominant or exploitable strategy. The loss algorithm stays unchanged in this phase (OP-INS-03 resolved).
- OP-EVAL-02 (register text): Starting cash

Plan `p-b746ceca5cdfa354936d6bb7`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `6ad47d43a9ac6fe9c567a03bf448bebaeacaf60d`. Seeds: 1..6 (6). Runs: {"planned": 0, "running": 0, "completed": 360, "incomplete": 0, "failed": 0, "error": 0, "total": 360}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 3 | 1.3146 | 1.0 | 8.4345 | 0.0 |  |
| ship_prices_x2 | `{"ship.t2.price": 18000, "ship.t2.value": 18000, "ship.t3.price": 52000, "ship.t3.value": 52000, "ship.t4.price": 140000, "ship.t4.value": 140000}` | 3 | 1.2918 | 2.0 | 8.4467 | 0.0 | yes |
| start_cash_2500 | `{"start.cash": 2500}` | 3 | 1.2593 | 1.0 | 8.5384 | 0.0 | yes |
| risky_transport | `{"insurance.accident_p": 0.12, "insurance.loss_rate": 0.4}` | 3 | 1.3846 | 1.0 | 8.6591 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 6/6 | 1,034,303 | 1,063,786 (1,019,419..1,120,510) | 1,009,531 | 1,169,378 | 1.0 | {"4": 6} | 35,066 | 0.0 |
| arbitrage | 6/6 | 260,685 | 260,212 (244,786..274,877) | 237,632 | 282,831 | - | {"1": 6} | 8,080 | 0.0 |
| conservative | 6/6 | 236,639 | 230,791 (214,122..246,903) | 200,982 | 255,949 | - | {"1": 6} | 7,536 | 0.0 |
| diversified | 6/6 | 179,374 | 172,379 (155,443..187,792) | 143,478 | 197,032 | - | {"1": 6} | 10,071 | 0.0 |
| growth | 6/6 | 1,161,504 | 1,179,217 (1,125,079..1,245,100) | 1,099,909 | 1,298,353 | 1.0 | {"4": 6} | 45,113 | 0.0 |
| hybrid | 6/6 | 1,526,896 | 1,527,729 (1,415,866..1,639,467) | 1,338,336 | 1,698,691 | 1.0 | {"4": 6} | 94,894 | 0.0 |
| inventory_optimizer | 6/6 | 467,552 | 472,223 (433,944..509,985) | 417,140 | 531,479 | - | {"1": 6} | 18,250 | 0.0 |
| lifestyle | 6/6 | 253,138 | 252,565 (242,426..261,314) | 235,823 | 267,924 | - | {"1": 6} | 7,142 | 0.0 |
| local | 6/6 | 9,020 | 9,879 (7,682..12,335) | 6,588 | 14,534 | - | {"1": 6} | 1,385 | 0.0 |
| news | 6/6 | 251,514 | 256,974 (247,368..268,059) | 245,167 | 277,779 | - | {"1": 6} | 8,082 | 0.0 |
| passive | 6/6 | 7,280 | 7,280 (7,280..7,280) | 7,280 | 7,280 | - | {"1": 6} | 0 | 0.0 |
| random | 6/6 | 235 | 486 (-851..1,835) | -1,610 | 2,938 | 8 | {"1": 5, "2": 1} | 1,263 | 1.0 |
| route_optimizer | 6/6 | 293,566 | 307,413 (281,157..339,464) | 273,969 | 364,861 | - | {"1": 6} | 10,195 | 0.0 |
| trend | 6/6 | 257,459 | 254,564 (244,405..263,768) | 237,081 | 269,925 | - | {"1": 6} | 8,037 | 0.0 |
- hybrid − local: median 1,517,876, mean CI [1406248.1333, 1625132.2667], 6-0, p=0.03125
- growth − arbitrage: median 914,320, mean CI [855648.3333, 991007.25], 6-0, p=0.03125
- news − arbitrage: median -1,574, mean CI [-15005.8167, 5390.8833], 3-3, p=1.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009304, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.4144, "2": 0.454496, "3": 0.456731, "4": 0.464926}, "country_price_dispersion_cv": 0.145315, "inventory_ratio": 0.999347, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 6, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9336, "2": 0.0132, "3": 0.0157, "4": 0.0375}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9589, "2": 0.0411}, "3": {"1": 0.9302, "2": 0.0153, "3": 0.0545}, "4": {"1": 0.7118, "2": 0.0217, "3": 0.0432, "4": 0.2232}}, "commodity_effective_number": 8.4345, "commodity_hhi": 0.11856, "country_effective_number": 3.6513, "route_effective_number": 8.1433, "top_route_share": 0.2068}

## ship_prices_x2

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 6/6 | 993,722 | 1,007,763 (975,161..1,051,249) | 962,825 | 1,083,068 | 1.0 | {"4": 6} | 36,466 | 0.0 |
| arbitrage | 6/6 | 260,685 | 260,212 (245,613..275,028) | 237,632 | 282,831 | - | {"1": 6} | 8,080 | 0.0 |
| conservative | 6/6 | 236,639 | 230,791 (213,001..246,057) | 200,982 | 255,949 | - | {"1": 6} | 7,536 | 0.0 |
| diversified | 6/6 | 179,374 | 172,379 (155,267..188,543) | 143,478 | 197,032 | - | {"1": 6} | 10,071 | 0.0 |
| growth | 6/6 | 1,075,787 | 1,104,479 (1,033,688..1,184,321) | 995,235 | 1,248,009 | 3.0 | {"4": 6} | 42,042 | 0.0 |
| hybrid | 6/6 | 1,389,722 | 1,396,753 (1,292,756..1,495,389) | 1,232,351 | 1,570,865 | 2.0 | {"4": 6} | 87,704 | 0.0 |
| inventory_optimizer | 6/6 | 467,552 | 472,223 (434,460..512,671) | 417,140 | 531,479 | - | {"1": 6} | 18,250 | 0.0 |
| lifestyle | 6/6 | 253,138 | 252,565 (243,259..262,645) | 235,823 | 267,924 | - | {"1": 6} | 7,142 | 0.0 |
| local | 6/6 | 9,020 | 9,879 (7,447..12,435) | 6,588 | 14,534 | - | {"1": 6} | 1,385 | 0.0 |
| news | 6/6 | 251,514 | 256,974 (247,508..268,954) | 245,167 | 277,779 | - | {"1": 6} | 8,082 | 0.0 |
| passive | 6/6 | 7,280 | 7,280 (7,280..7,280) | 7,280 | 7,280 | - | {"1": 6} | 0 | 0.0 |
| random | 6/6 | 686 | 783 (-983..2,591) | -1,913 | 3,602 | - | {"1": 6} | 1,042 | 1.0 |
| route_optimizer | 6/6 | 293,566 | 307,413 (280,829..336,774) | 273,969 | 364,861 | - | {"1": 6} | 10,195 | 0.0 |
| trend | 6/6 | 257,459 | 254,564 (244,675..263,498) | 237,081 | 269,925 | - | {"1": 6} | 8,037 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -69,781 (1-5, p=0.21875); arbitrage 0 (0-0, p=None); conservative 0 (0-0, p=None); diversified 0 (0-0, p=None); growth -98,363 (1-5, p=0.21875); hybrid -164,298 (1-5, p=0.21875); inventory_optimizer 0 (0-0, p=None); lifestyle 0 (0-0, p=None); local 0 (0-0, p=None); news 0 (0-0, p=None); passive 0 (0-0, p=None); random 141 (3-2, p=1.0); route_optimizer 0 (0-0, p=None); trend 0 (0-0, p=None)
- hybrid − local: median 1,378,689, mean CI [1294508.9, 1482501.8833], 6-0, p=0.03125
- growth − arbitrage: median 816,322, mean CI [757104.8667, 941106.5], 6-0, p=0.03125
- news − arbitrage: median -1,574, mean CI [-13839.7333, 5774.25], 3-3, p=1.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009304, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.4144, "2": 0.454496, "3": 0.456731, "4": 0.464926}, "country_price_dispersion_cv": 0.145315, "inventory_ratio": 0.999347, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 6, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9328, "2": 0.0128, "3": 0.0157, "4": 0.0387}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9617, "2": 0.0383}, "3": {"1": 0.9336, "2": 0.0156, "3": 0.0508}, "4": {"1": 0.7174, "2": 0.0197, "3": 0.0417, "4": 0.2212}}, "commodity_effective_number": 8.4467, "commodity_hhi": 0.11839, "country_effective_number": 3.6276, "route_effective_number": 8.0222, "top_route_share": 0.2089}

## start_cash_2500

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 6/6 | 1,024,149 | 1,049,196 (999,951..1,111,380) | 985,345 | 1,165,494 | 1.0 | {"4": 6} | 32,933 | 0.0 |
| arbitrage | 6/6 | 258,434 | 257,223 (244,944..270,222) | 236,746 | 277,266 | - | {"1": 6} | 7,350 | 0.0 |
| conservative | 6/6 | 233,061 | 231,984 (213,947..247,857) | 200,090 | 259,104 | - | {"1": 6} | 7,476 | 0.0 |
| diversified | 6/6 | 177,977 | 172,996 (158,149..186,632) | 146,824 | 194,526 | - | {"1": 6} | 10,246 | 0.0 |
| growth | 6/6 | 1,120,314 | 1,140,304 (1,083,671..1,203,550) | 1,065,217 | 1,245,526 | 2.0 | {"4": 6} | 38,009 | 0.0 |
| hybrid | 6/6 | 1,410,803 | 1,430,085 (1,335,764..1,532,917) | 1,284,799 | 1,612,327 | 1.0 | {"4": 6} | 92,769 | 0.0 |
| inventory_optimizer | 6/6 | 460,021 | 467,086 (434,446..501,380) | 415,558 | 522,541 | - | {"1": 6} | 18,386 | 0.0 |
| lifestyle | 6/6 | 251,497 | 249,580 (233,886..264,576) | 225,081 | 272,942 | - | {"1": 6} | 6,728 | 0.0 |
| local | 6/6 | 6,327 | 6,760 (5,202..8,346) | 4,639 | 9,716 | - | {"1": 6} | 894 | 0.0 |
| news | 6/6 | 253,240 | 255,358 (245,430..266,595) | 241,525 | 274,507 | - | {"1": 6} | 8,407 | 0.0 |
| passive | 6/6 | 4,780 | 4,780 (4,780..4,780) | 4,780 | 4,780 | - | {"1": 6} | 0 | 0.0 |
| random | 6/6 | -1,313 | -1,133 (-2,134..62.9) | -2,545 | 804 | 13 | {"1": 5, "2": 1} | 1,548 | 1.0 |
| route_optimizer | 6/6 | 290,379 | 303,867 (277,553..338,070) | 270,298 | 361,126 | - | {"1": 6} | 10,102 | 0.0 |
| trend | 6/6 | 259,199 | 258,286 (242,625..276,606) | 233,205 | 290,060 | - | {"1": 6} | 8,440 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -12,566 (1-5, p=0.21875); arbitrage -3,134 (1-5, p=0.21875); conservative -1,314 (3-3, p=1.0); diversified 309 (4-2, p=0.6875); growth -41,517 (2-4, p=0.6875); hybrid -100,036 (1-5, p=0.21875); inventory_optimizer -7,045 (1-5, p=0.21875); lifestyle -3,627 (1-5, p=0.21875); local -3,109 (0-6, p=0.03125); news -3,627 (1-5, p=0.21875); passive -2,500 (0-6, p=0.03125); random -1,446 (2-4, p=0.6875); route_optimizer -3,681 (0-6, p=0.03125); trend -3,237 (1-5, p=0.21875)
- hybrid − local: median 1,405,559, mean CI [1324579.2167, 1533010.35], 6-0, p=0.03125
- growth − arbitrage: median 876,263, mean CI [822379.2167, 953161.3167], 6-0, p=0.03125
- news − arbitrage: median -1,522, mean CI [-8732.8833, 3691.5667], 3-3, p=1.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009304, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.4144, "2": 0.454496, "3": 0.456731, "4": 0.464926}, "country_price_dispersion_cv": 0.145315, "inventory_ratio": 0.999347, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 6, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9326, "2": 0.0138, "3": 0.0154, "4": 0.0382}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9558, "2": 0.0442}, "3": {"1": 0.9321, "2": 0.0153, "3": 0.0526}, "4": {"1": 0.7196, "2": 0.0204, "3": 0.0412, "4": 0.2188}}, "commodity_effective_number": 8.5384, "commodity_hhi": 0.117118, "country_effective_number": 3.6539, "route_effective_number": 8.1629, "top_route_share": 0.1997}

## risky_transport

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 6/6 | 898,637 | 898,910 (854,349..947,475) | 828,524 | 976,519 | 1.0 | {"4": 6} | 129,890 | 0.0 |
| arbitrage | 6/6 | 222,876 | 226,492 (210,837..240,315) | 201,216 | 252,165 | - | {"1": 6} | 30,407 | 0.0 |
| conservative | 6/6 | 223,884 | 221,339 (202,933..238,806) | 190,181 | 248,543 | - | {"1": 6} | 30,300 | 0.0 |
| diversified | 6/6 | 141,117 | 146,528 (128,741..164,315) | 122,368 | 175,964 | - | {"1": 6} | 35,526 | 0.0 |
| growth | 6/6 | 985,875 | 971,172 (925,908..1,002,851) | 891,873 | 1,013,283 | 1.0 | {"4": 6} | 151,051 | 0.0 |
| hybrid | 6/6 | 1,365,053 | 1,383,765 (1,309,737..1,484,953) | 1,282,079 | 1,558,909 | 1.0 | {"4": 6} | 341,159 | 0.0 |
| inventory_optimizer | 6/6 | 378,666 | 396,616 (355,400..439,561) | 338,156 | 470,463 | - | {"1": 6} | 74,369 | 0.0 |
| lifestyle | 6/6 | 227,314 | 227,404 (215,707..238,654) | 209,183 | 247,052 | - | {"1": 6} | 28,136 | 0.0 |
| local | 6/6 | 6,985 | 8,428 (5,950..11,575) | 5,205 | 13,944 | - | {"1": 6} | 2,918 | 0.0 |
| news | 6/6 | 219,550 | 224,055 (210,929..241,555) | 202,963 | 253,448 | - | {"1": 6} | 32,631 | 0.0 |
| passive | 6/6 | 7,280 | 7,280 (7,280..7,280) | 7,280 | 7,280 | - | {"1": 6} | 0 | 0.0 |
| random | 6/6 | -1,930 | -1,890 (-2,747..-1,022) | -3,312 | -396 | 11.5 | {"1": 4, "2": 2} | 5,443 | 1.0 |
| route_optimizer | 6/6 | 257,837 | 270,409 (241,417..301,414) | 233,207 | 327,063 | - | {"1": 6} | 41,608 | 0.0 |
| trend | 6/6 | 225,508 | 224,869 (212,766..235,825) | 204,992 | 241,624 | - | {"1": 6} | 30,693 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -189,144 (0-6, p=0.03125); arbitrage -28,869 (0-6, p=0.03125); conservative -7,829 (0-6, p=0.03125); diversified -24,845 (0-6, p=0.03125); growth -206,643 (0-6, p=0.03125); hybrid -157,690 (1-5, p=0.21875); inventory_optimizer -75,816 (0-6, p=0.03125); lifestyle -24,774 (0-6, p=0.03125); local -1,026 (0-6, p=0.03125); news -31,964 (0-6, p=0.03125); passive 0 (0-0, p=None); random -2,259 (0-6, p=0.03125); route_optimizer -37,178 (0-6, p=0.03125); trend -27,336 (0-6, p=0.03125)
- hybrid − local: median 1,358,311, mean CI [1308341.2833, 1473593.6167], 6-0, p=0.03125
- growth − arbitrage: median 755,988, mean CI [690674.7333, 786852.2167], 6-0, p=0.03125
- news − arbitrage: median -3,326, mean CI [-10182.65, 5247.25], 2-4, p=0.6875

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009304, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.4144, "2": 0.454496, "3": 0.456731, "4": 0.464926}, "country_price_dispersion_cv": 0.145315, "inventory_ratio": 0.999347, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 6, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9356, "2": 0.0129, "3": 0.0159, "4": 0.0356}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.957, "2": 0.043}, "3": {"1": 0.9342, "2": 0.0121, "3": 0.0537}, "4": {"1": 0.7298, "2": 0.0198, "3": 0.0428, "4": 0.2076}}, "commodity_effective_number": 8.6591, "commodity_hhi": 0.115486, "country_effective_number": 3.6316, "route_effective_number": 8.1034, "top_route_share": 0.2011}
