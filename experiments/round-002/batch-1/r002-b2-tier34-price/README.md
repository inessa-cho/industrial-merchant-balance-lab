# r002-b2-tier34-price

- Previous round: round-001
- Hypothesis: Tier-3/4 ship prices at baseline capacity (round-001 varied only the tier-2 price): x0.5, x2, x4.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-b2-tier34-price (v1, sensitivity)

**Question:** Tier-3/4 ship prices at baseline capacity (round-001 varied only the tier-2 price): x0.5, x2, x4.

- OP-SHIP-02 (register text): Upgrade cost (new ship price) per tier
- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.

Plan `p-1cb7c9c06f080b774d469f6a`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `4b366b2dbc33f9bc921fc85a31a764c980074309`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 3600, "incomplete": 0, "failed": 0, "error": 0, "total": 3600}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 8 | 1.0 | 1.0 | 9.0489 | 0.0 | yes |
| t34_price_x0.5 | `{"ship.t3.price": 13000, "ship.t4.price": 35000}` | 8 | 1.0 | 1.0 | 8.7886 | 0.0 |  |
| t34_price_x2 | `{"ship.t3.price": 52000, "ship.t4.price": 140000}` | 8 | 1.0 | 1.0 | 8.6588 | 0.0 |  |
| t34_price_x4 | `{"ship.t3.price": 104000, "ship.t4.price": 280000}` | 4 | 1.0043 | 1.0 | 8.5716 | 0.0 |  |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 1,066,676 | 1,073,959 (1,057,205..1,090,982) | 950,643 | 1,227,750 | 1.0 | {"4": 100} | 25,590 | 0.0 |
| arbitrage__eager | 100/100 | 1,206,249 | 1,224,065 (1,206,558..1,240,585) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,036..263,062) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 1,206,249 | 1,224,065 (1,207,725..1,242,014) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| hybrid | 100/100 | 1,550,708 | 1,554,539 (1,530,843..1,575,401) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,599,342 | 1,597,050 (1,570,027..1,625,069) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,599,342 | 1,597,050 (1,568,784..1,624,000) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| news__pb1 | 100/100 | 1,222,415 | 1,219,459 (1,200,725..1,238,382) | 1,084,368 | 1,374,750 | 1.0 | {"4": 100} | 34,036 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,241,805 | 1,249,072 (1,229,322..1,269,868) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
- arbitrage__eager − arbitrage__never: median 957,865, mean CI [954171.513, 984091.466], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 957,865, mean CI [953197.809, 984890.851], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 1,335,753, mean CI [1317872.018, 1368520.047], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 1,335,753, mean CI [1315580.115, 1366430.576], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 977,025, mean CI [973470.954, 1013740.7], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 959,802, mean CI [948601.261, 981056.17], 100-0, p=0.0
- hybrid − arbitrage__never: median 1,298,806, mean CI [1279717.178, 1320294.042], 100-0, p=0.0
- aggressive − arbitrage__never: median 808,396, mean CI [805402.756, 834591.316], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9441, "2": 0.0107, "3": 0.0202, "4": 0.025}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.975, "2": 0.025}, "3": {"1": 0.9342, "2": 0.0149, "3": 0.0509}, "4": {"1": 0.7736, "2": 0.0198, "3": 0.0645, "4": 0.1421}}, "commodity_effective_number": 9.0489, "commodity_hhi": 0.110511, "country_effective_number": 3.5519, "route_effective_number": 7.9447, "top_route_share": 0.206}

## t34_price_x0.5

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 1,177,778 | 1,177,395 (1,161,414..1,192,435) | 1,043,656 | 1,325,082 | 1.0 | {"4": 100} | 25,864 | 0.0 |
| arbitrage__eager | 100/100 | 1,311,421 | 1,322,287 (1,302,840..1,341,428) | 1,185,973 | 1,481,525 | 1.0 | {"4": 100} | 33,889 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (246,848..262,665) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 1,311,421 | 1,322,287 (1,303,346..1,340,740) | 1,185,973 | 1,481,525 | 1.0 | {"4": 100} | 33,889 | 0.0 |
| hybrid | 100/100 | 1,636,048 | 1,655,739 (1,633,648..1,677,706) | 1,486,959 | 1,851,417 | 1.0 | {"4": 100} | 68,421 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,696,644 | 1,696,303 (1,671,172..1,722,489) | 1,453,908 | 1,916,809 | 1.0 | {"4": 100} | 72,278 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,696,644 | 1,696,303 (1,667,573..1,722,009) | 1,453,908 | 1,916,809 | 1.0 | {"4": 100} | 72,278 | 0.0 |
| news__pb1 | 100/100 | 1,312,547 | 1,320,738 (1,304,205..1,337,387) | 1,191,085 | 1,482,036 | 1.0 | {"4": 100} | 34,753 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,349,435 | 1,344,131 (1,322,279..1,365,118) | 1,182,072 | 1,531,826 | 1.0 | {"4": 100} | 35,732 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive 101,097 (99-1, p=0.0); arbitrage__eager 103,352 (97-3, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 103,352 (97-3, p=0.0); hybrid 98,316 (90-10, p=0.0); inventory_optimizer__eager 94,022 (96-4, p=0.0); inventory_optimizer__pb1 94,022 (96-4, p=0.0); news__pb1 100,136 (98-2, p=0.0); route_optimizer__pb1 87,300 (87-13, p=0.0)
- arbitrage__eager − arbitrage__never: median 1,054,786, mean CI [1048253.895, 1083887.522], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 1,054,786, mean CI [1049375.577, 1085732.299], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 1,437,766, mean CI [1417045.863, 1465986.03], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 1,437,766, mean CI [1415768.482, 1464939.358], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 1,082,940, mean CI [1069604.701, 1107331.402], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 1,048,972, mean CI [1051125.699, 1080210.697], 100-0, p=0.0
- hybrid − arbitrage__never: median 1,401,009, mean CI [1380584.035, 1420027.142], 100-0, p=0.0
- aggressive − arbitrage__never: median 923,117, mean CI [907724.561, 936267.523], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.946, "2": 0.0108, "3": 0.0194, "4": 0.0238}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9741, "2": 0.0259}, "3": {"1": 0.9337, "2": 0.0154, "3": 0.0509}, "4": {"1": 0.7753, "2": 0.0212, "3": 0.0636, "4": 0.1399}}, "commodity_effective_number": 8.7886, "commodity_hhi": 0.113784, "country_effective_number": 3.5446, "route_effective_number": 7.8505, "top_route_share": 0.2184}

## t34_price_x2

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 957,766 | 960,536 (942,525..975,922) | 829,198 | 1,138,398 | 1.0 | {"4": 100} | 23,241 | 0.0 |
| arbitrage__eager | 100/100 | 1,054,698 | 1,065,531 (1,047,750..1,083,361) | 933,795 | 1,234,663 | 1.0 | {"4": 100} | 29,072 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,497..263,216) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 1,054,698 | 1,065,531 (1,047,903..1,083,182) | 933,795 | 1,234,663 | 1.0 | {"4": 100} | 29,072 | 0.0 |
| hybrid | 100/100 | 1,362,012 | 1,378,078 (1,353,361..1,399,807) | 1,199,948 | 1,573,009 | 1.0 | {"4": 100} | 63,023 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,523,187 | 1,513,385 (1,488,271..1,538,581) | 1,287,499 | 1,699,850 | 1.0 | {"4": 100} | 64,886 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,523,187 | 1,513,385 (1,486,380..1,540,425) | 1,287,499 | 1,699,850 | 1.0 | {"4": 100} | 64,886 | 0.0 |
| news__pb1 | 100/100 | 1,057,157 | 1,064,946 (1,047,461..1,082,424) | 931,050 | 1,239,514 | 1.0 | {"4": 100} | 30,070 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,057,624 | 1,056,311 (1,038,905..1,075,174) | 914,953 | 1,243,046 | 1.0 | {"4": 100} | 30,554 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -107,658 (1-99, p=0.0); arbitrage__eager -163,314 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -163,314 (0-100, p=0.0); hybrid -182,189 (5-95, p=0.0); inventory_optimizer__eager -90,109 (18-82, p=0.0); inventory_optimizer__pb1 -90,109 (18-82, p=0.0); news__pb1 -147,458 (0-100, p=0.0); route_optimizer__pb1 -182,825 (3-97, p=0.0)
- arbitrage__eager − arbitrage__never: median 806,357, mean CI [794293.148, 827460.793], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 806,357, mean CI [793257.023, 826061.195], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 1,266,282, mean CI [1234829.151, 1281135.192], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 1,266,282, mean CI [1234866.738, 1282142.475], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 807,435, mean CI [782695.611, 818734.379], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 807,903, mean CI [795177.47, 825848.181], 100-0, p=0.0
- hybrid − arbitrage__never: median 1,120,601, mean CI [1101506.211, 1144167.23], 100-0, p=0.0
- aggressive − arbitrage__never: median 703,803, mean CI [690007.658, 721216.886], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9412, "2": 0.0108, "3": 0.0212, "4": 0.0267}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9767, "2": 0.0233}, "3": {"1": 0.9339, "2": 0.0152, "3": 0.0509}, "4": {"1": 0.7763, "2": 0.0181, "3": 0.0633, "4": 0.1423}}, "commodity_effective_number": 8.6588, "commodity_hhi": 0.11549, "country_effective_number": 3.4705, "route_effective_number": 7.3735, "top_route_share": 0.2348}

## t34_price_x4

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 638,289 | 644,528 (629,174..661,346) | 505,608 | 811,021 | 1.0 | {"4": 100} | 19,329 | 0.0 |
| arbitrage__eager | 100/100 | 703,050 | 705,076 (683,191..727,272) | 512,462 | 929,176 | 1.0 | {"4": 100} | 23,247 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (246,725..263,367) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 644,973 | 617,807 (597,967..638,001) | 403,213 | 744,264 | 1.0 | {"2": 11, "3": 89} | 15,079 | 0.0 |
| hybrid | 100/100 | 915,041 | 938,456 (912,045..964,111) | 751,536 | 1,202,177 | 1.0 | {"3": 76, "4": 24} | 44,132 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,298,097 | 1,298,711 (1,272,452..1,325,330) | 1,103,266 | 1,542,585 | 1.0 | {"4": 100} | 56,977 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,292,477 | 1,291,744 (1,264,822..1,318,053) | 1,073,489 | 1,542,585 | 1.0 | {"3": 2, "4": 98} | 56,709 | 0.0 |
| news__pb1 | 100/100 | 633,255 | 626,357 (605,143..648,570) | 409,145 | 768,498 | 1.0 | {"2": 10, "3": 88, "4": 2} | 15,378 | 0.0 |
| route_optimizer__pb1 | 100/100 | 626,012 | 616,300 (594,383..636,972) | 397,354 | 759,711 | 1.0 | {"2": 14, "3": 86} | 17,085 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -422,415 (0-100, p=0.0); arbitrage__eager -519,804 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -593,770 (0-100, p=0.0); hybrid -621,544 (0-100, p=0.0); inventory_optimizer__eager -299,322 (1-99, p=0.0); inventory_optimizer__pb1 -303,588 (1-99, p=0.0); news__pb1 -594,027 (0-100, p=0.0); route_optimizer__pb1 -603,187 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 457,500, mean CI [432071.857, 469933.893], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 365,788, mean CI [345325.01, 379286.394], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 1,045,946, mean CI [1018746.614, 1068162.793], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 1,045,946, mean CI [1011433.942, 1061650.361], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 381,292, mean CI [342427.652, 380145.009], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 377,055, mean CI [353276.298, 388904.443], 100-0, p=0.0
- hybrid − arbitrage__never: median 664,140, mean CI [658947.868, 708755.219], 100-0, p=0.0
- aggressive − arbitrage__never: median 392,890, mean CI [373838.246, 404152.432], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9324, "2": 0.0119, "3": 0.0233, "4": 0.0324}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9756, "2": 0.0244}, "3": {"1": 0.9279, "2": 0.0182, "3": 0.0539}, "4": {"1": 0.7577, "2": 0.0157, "3": 0.0631, "4": 0.1636}}, "commodity_effective_number": 8.5716, "commodity_hhi": 0.116664, "country_effective_number": 3.4644, "route_effective_number": 7.4989, "top_route_share": 0.2251}
