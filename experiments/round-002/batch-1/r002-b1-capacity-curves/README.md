# r002-b1-capacity-curves

- Previous round: round-001
- Hypothesis: Ship capacity progression at baseline ship prices: baseline [40,80,160,320] vs moderate, linear, diminishing, top-trimmed and geometric-1.5 curves.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-b1-capacity-curves (v1, sensitivity)

**Question:** Ship capacity progression at baseline ship prices: baseline [40,80,160,320] vs moderate, linear, diminishing, top-trimmed and geometric-1.5 curves.

- OP-SHIP-01 (register text): Tier count and cargo capacity per tier
- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.
- OP-BAL-02 (register text): Profit per cargo slot across low-price and high-price goods (22-520 credits per unit under the one-unit-one-slot rule, OP-GAME-06). Check that cheap goods stay worth carrying.

Plan `p-4b2073ed86848e520e7c7d4c`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `4b366b2dbc33f9bc921fc85a31a764c980074309`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 5400, "incomplete": 0, "failed": 0, "error": 0, "total": 5400}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 8 | 1.0 | 1.0 | 9.0489 | 0.0 | yes |
| moderate | `{"ship.t1.capacity": 40, "ship.t2.capacity": 70, "ship.t3.capacity": 120, "ship.t4.capacity": 200}` | 8 | 1.0 | 1.0 | 8.4944 | 0.0 |  |
| linear | `{"ship.t1.capacity": 40, "ship.t2.capacity": 80, "ship.t3.capacity": 120, "ship.t4.capacity": 160}` | 8 | 1.0 | 1.0 | 8.2865 | 0.0 |  |
| diminishing | `{"ship.t1.capacity": 40, "ship.t2.capacity": 65, "ship.t3.capacity": 85, "ship.t4.capacity": 100}` | 8 | 1.0482 | 1.0 | 7.521 | 0.0 |  |
| top_trimmed | `{"ship.t1.capacity": 40, "ship.t2.capacity": 80, "ship.t3.capacity": 160, "ship.t4.capacity": 200}` | 8 | 1.0 | 1.0 | 8.6267 | 0.0 |  |
| geometric_1_5 | `{"ship.t1.capacity": 40, "ship.t2.capacity": 60, "ship.t3.capacity": 90, "ship.t4.capacity": 135}` | 8 | 1.0 | 1.0 | 7.933 | 0.0 |  |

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

## moderate

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 830,502 | 837,826 (822,300..852,761) | 723,973 | 966,981 | 1.0 | {"4": 100} | 18,778 | 0.0 |
| arbitrage__eager | 100/100 | 854,309 | 861,131 (846,370..876,457) | 743,345 | 985,704 | 1.0 | {"4": 100} | 20,618 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,970..263,186) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 854,309 | 861,131 (845,992..876,895) | 743,345 | 985,704 | 1.0 | {"4": 100} | 20,618 | 0.0 |
| hybrid | 100/100 | 1,165,348 | 1,163,415 (1,142,798..1,187,090) | 951,698 | 1,343,967 | 1.0 | {"4": 100} | 47,584 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,186,565 | 1,183,795 (1,162,424..1,205,430) | 974,382 | 1,379,675 | 1.0 | {"4": 100} | 47,704 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,186,565 | 1,183,795 (1,160,657..1,205,528) | 974,382 | 1,379,675 | 1.0 | {"4": 100} | 47,704 | 0.0 |
| news__pb1 | 100/100 | 855,902 | 860,513 (844,201..876,343) | 738,648 | 983,200 | 1.0 | {"4": 100} | 20,864 | 0.0 |
| route_optimizer__pb1 | 100/100 | 869,497 | 879,333 (863,530..895,070) | 757,013 | 1,020,328 | 1.0 | {"4": 100} | 21,800 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -235,279 (0-100, p=0.0); arbitrage__eager -368,209 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -368,209 (0-100, p=0.0); hybrid -387,663 (0-100, p=0.0); inventory_optimizer__eager -406,855 (0-100, p=0.0); inventory_optimizer__pb1 -406,855 (0-100, p=0.0); news__pb1 -358,013 (0-100, p=0.0); route_optimizer__pb1 -369,603 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 607,305, mean CI [593597.731, 617891.666], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 607,305, mean CI [594911.382, 618164.436], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 935,941, mean CI [907836.796, 948995.668], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 935,941, mean CI [907640.335, 949816.602], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 626,975, mean CI [609960.566, 637752.296], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 606,027, mean CI [593115.038, 617462.652], 100-0, p=0.0
- hybrid − arbitrage__never: median 921,068, mean CI [888364.726, 928467.762], 100-0, p=0.0
- aggressive − arbitrage__never: median 575,435, mean CI [570408.122, 594031.524], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9376, "2": 0.0085, "3": 0.021, "4": 0.0329}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.981, "2": 0.019}, "3": {"1": 0.9335, "2": 0.0135, "3": 0.053}, "4": {"1": 0.7282, "2": 0.0156, "3": 0.0688, "4": 0.1874}}, "commodity_effective_number": 8.4944, "commodity_hhi": 0.117724, "country_effective_number": 3.5583, "route_effective_number": 7.9637, "top_route_share": 0.1986}

## linear

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 725,506 | 726,698 (713,606..740,940) | 619,695 | 854,355 | 1.0 | {"4": 100} | 16,468 | 0.0 |
| arbitrage__eager | 100/100 | 728,549 | 725,788 (711,311..739,760) | 618,456 | 835,885 | 1.0 | {"4": 100} | 17,010 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (246,704..262,889) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 728,549 | 724,537 (710,355..737,850) | 615,836 | 835,885 | 1.0 | {"3": 1, "4": 99} | 17,016 | 0.0 |
| hybrid | 100/100 | 1,008,180 | 1,015,270 (994,496..1,034,629) | 855,825 | 1,193,078 | 1.0 | {"4": 100} | 41,345 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,019,698 | 1,027,176 (1,008,948..1,045,988) | 897,022 | 1,169,961 | 1.0 | {"4": 100} | 40,505 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,019,698 | 1,027,176 (1,009,462..1,045,866) | 897,022 | 1,169,961 | 1.0 | {"4": 100} | 40,505 | 0.0 |
| news__pb1 | 100/100 | 741,794 | 728,910 (714,736..742,554) | 606,492 | 840,791 | 1.0 | {"3": 2, "4": 98} | 17,025 | 0.0 |
| route_optimizer__pb1 | 100/100 | 749,684 | 752,703 (738,783..765,751) | 649,980 | 866,672 | 1.0 | {"4": 100} | 18,811 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -348,270 (0-100, p=0.0); arbitrage__eager -491,494 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -491,494 (0-100, p=0.0); hybrid -536,091 (0-100, p=0.0); inventory_optimizer__eager -572,779 (0-100, p=0.0); inventory_optimizer__pb1 -572,779 (0-100, p=0.0); news__pb1 -486,343 (0-100, p=0.0); route_optimizer__pb1 -493,609 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 458,652, mean CI [459955.215, 480948.634], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 458,652, mean CI [457915.26, 480657.936], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 757,618, mean CI [755126.955, 788759.835], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 757,618, mean CI [756402.011, 788042.448], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 493,995, mean CI [485505.651, 509048.746], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 473,738, mean CI [462888.656, 485075.423], 100-0, p=0.0
- hybrid − arbitrage__never: median 763,323, mean CI [743354.693, 778522.518], 100-0, p=0.0
- aggressive − arbitrage__never: median 465,811, mean CI [461714.212, 481906.275], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.934, "2": 0.0082, "3": 0.0219, "4": 0.0359}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9806, "2": 0.0194}, "3": {"1": 0.9294, "2": 0.012, "3": 0.0586}, "4": {"1": 0.7057, "2": 0.0162, "3": 0.0713, "4": 0.2068}}, "commodity_effective_number": 8.2865, "commodity_hhi": 0.120678, "country_effective_number": 3.5609, "route_effective_number": 7.9627, "top_route_share": 0.1965}

## diminishing

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 509,251 | 513,024 (501,118..525,161) | 420,619 | 597,465 | 1.0 | {"4": 100} | 10,904 | 0.0 |
| arbitrage__eager | 100/100 | 514,836 | 506,392 (495,943..517,467) | 419,466 | 601,011 | 1.0 | {"4": 100} | 11,518 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,200..263,621) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 467,207 | 458,226 (447,487..469,157) | 380,268 | 540,150 | 1.0 | {"3": 100} | 10,174 | 0.0 |
| hybrid | 100/100 | 668,429 | 669,417 (655,828..683,681) | 561,100 | 783,242 | 1.0 | {"3": 99, "4": 1} | 25,631 | 0.0 |
| inventory_optimizer__eager | 100/100 | 786,802 | 777,514 (761,954..791,411) | 642,657 | 902,603 | 1.0 | {"4": 100} | 28,601 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 750,635 | 754,031 (737,738..770,482) | 607,183 | 914,288 | 1.0 | {"3": 60, "4": 40} | 27,085 | 0.0 |
| news__pb1 | 100/100 | 463,882 | 459,738 (448,690..470,471) | 379,653 | 551,512 | 1.0 | {"3": 100} | 10,128 | 0.0 |
| route_optimizer__pb1 | 100/100 | 470,706 | 474,150 (463,278..484,377) | 404,953 | 566,529 | 1.0 | {"3": 100} | 12,466 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -555,225 (0-100, p=0.0); arbitrage__eager -709,848 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -758,803 (0-100, p=0.0); hybrid -890,589 (0-100, p=0.0); inventory_optimizer__eager -820,358 (0-100, p=0.0); inventory_optimizer__pb1 -835,582 (0-100, p=0.0); news__pb1 -753,148 (0-100, p=0.0); route_optimizer__pb1 -765,945 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 250,528, mean CI [243822.417, 258855.57], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 201,922, mean CI [197561.65, 208900.869], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 523,884, mean CI [507791.164, 536906.886], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 497,432, mean CI [483314.423, 514713.414], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 213,589, mean CI [209493.878, 227689.758], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 202,506, mean CI [198338.299, 210884.896], 100-0, p=0.0
- hybrid − arbitrage__never: median 410,125, mean CI [402306.931, 426334.275], 100-0, p=0.0
- aggressive − arbitrage__never: median 256,182, mean CI [250461.988, 265398.919], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9211, "2": 0.0073, "3": 0.0252, "4": 0.0465}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9826, "2": 0.0174}, "3": {"1": 0.9137, "2": 0.0116, "3": 0.0748}, "4": {"1": 0.627, "2": 0.0155, "3": 0.0813, "4": 0.2762}}, "commodity_effective_number": 7.521, "commodity_hhi": 0.132961, "country_effective_number": 3.6038, "route_effective_number": 8.1762, "top_route_share": 0.1918}

## top_trimmed

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 835,984 | 841,996 (829,045..856,737) | 732,455 | 977,089 | 1.0 | {"4": 100} | 19,392 | 0.0 |
| arbitrage__eager | 100/100 | 868,398 | 872,202 (857,061..887,570) | 755,774 | 1,011,085 | 1.0 | {"4": 100} | 21,226 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,454..262,974) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 868,398 | 870,048 (853,577..886,566) | 741,568 | 1,011,085 | 1.0 | {"3": 2, "4": 98} | 21,101 | 0.0 |
| hybrid | 100/100 | 1,187,216 | 1,181,758 (1,159,131..1,202,516) | 981,624 | 1,363,994 | 1.0 | {"4": 100} | 47,966 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,188,445 | 1,186,252 (1,162,962..1,209,583) | 977,674 | 1,371,949 | 1.0 | {"4": 100} | 48,206 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,188,445 | 1,186,252 (1,163,267..1,208,869) | 977,674 | 1,371,949 | 1.0 | {"4": 100} | 48,206 | 0.0 |
| news__pb1 | 100/100 | 870,466 | 869,079 (852,450..884,460) | 741,963 | 1,005,001 | 1.0 | {"3": 2, "4": 98} | 21,461 | 0.0 |
| route_optimizer__pb1 | 100/100 | 895,982 | 900,499 (885,307..917,773) | 795,581 | 1,037,612 | 1.0 | {"3": 1, "4": 99} | 22,383 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -232,068 (0-100, p=0.0); arbitrage__eager -358,788 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -359,171 (0-100, p=0.0); hybrid -375,902 (0-100, p=0.0); inventory_optimizer__eager -405,190 (0-100, p=0.0); inventory_optimizer__pb1 -405,190 (0-100, p=0.0); news__pb1 -351,865 (0-100, p=0.0); route_optimizer__pb1 -340,332 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 616,548, mean CI [604582.538, 630858.419], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 616,548, mean CI [602366.683, 628504.396], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 934,073, mean CI [911686.503, 949537.361], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 934,073, mean CI [912113.14, 949745.254], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 649,368, mean CI [630633.949, 660806.376], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 619,199, mean CI [600159.964, 627798.095], 100-0, p=0.0
- hybrid − arbitrage__never: median 931,489, mean CI [906228.205, 945636.943], 100-0, p=0.0
- aggressive − arbitrage__never: median 577,031, mean CI [574942.907, 597977.822], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9383, "2": 0.0088, "3": 0.021, "4": 0.0319}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9797, "2": 0.0203}, "3": {"1": 0.9323, "2": 0.0143, "3": 0.0534}, "4": {"1": 0.7288, "2": 0.0164, "3": 0.0701, "4": 0.1847}}, "commodity_effective_number": 8.6267, "commodity_hhi": 0.115919, "country_effective_number": 3.5687, "route_effective_number": 8.0285, "top_route_share": 0.1968}

## geometric_1_5

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 639,159 | 645,284 (632,726..658,261) | 541,599 | 750,163 | 1.0 | {"4": 100} | 13,557 | 0.0 |
| arbitrage__eager | 100/100 | 637,078 | 635,073 (621,302..648,016) | 526,537 | 737,248 | 1.0 | {"4": 100} | 14,458 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,481..263,145) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 637,078 | 635,073 (621,362..647,823) | 526,537 | 737,248 | 1.0 | {"4": 100} | 14,458 | 0.0 |
| hybrid | 100/100 | 897,155 | 895,362 (879,769..910,940) | 768,096 | 1,011,501 | 1.0 | {"4": 100} | 35,693 | 0.0 |
| inventory_optimizer__eager | 100/100 | 928,051 | 936,234 (921,537..951,648) | 807,578 | 1,063,195 | 1.0 | {"4": 100} | 36,495 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 928,051 | 936,234 (919,300..952,132) | 807,578 | 1,063,195 | 1.0 | {"4": 100} | 36,495 | 0.0 |
| news__pb1 | 100/100 | 637,195 | 635,230 (621,896..648,028) | 529,741 | 735,934 | 1.0 | {"4": 100} | 14,109 | 0.0 |
| route_optimizer__pb1 | 100/100 | 642,368 | 636,454 (623,655..649,968) | 529,343 | 752,753 | 1.0 | {"4": 100} | 16,598 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -422,559 (0-100, p=0.0); arbitrage__eager -592,762 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -592,762 (0-100, p=0.0); hybrid -661,090 (0-100, p=0.0); inventory_optimizer__eager -655,943 (0-100, p=0.0); inventory_optimizer__pb1 -655,943 (0-100, p=0.0); news__pb1 -574,870 (0-100, p=0.0); route_optimizer__pb1 -611,320 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 375,695, mean CI [370348.053, 388617.671], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 375,695, mean CI [370209.763, 389467.026], 100-0, p=0.0
- inventory_optimizer__eager − arbitrage__never: median 683,843, mean CI [666233.528, 695952.634], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 683,843, mean CI [666495.018, 696641.101], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 390,220, mean CI [368673.601, 393124.99], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 379,116, mean CI [370148.104, 389148.971], 100-0, p=0.0
- hybrid − arbitrage__never: median 633,238, mean CI [626659.01, 654133.996], 100-0, p=0.0
- aggressive − arbitrage__never: median 380,482, mean CI [381077.453, 399382.215], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9285, "2": 0.0083, "3": 0.0233, "4": 0.0399}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9816, "2": 0.0184}, "3": {"1": 0.9257, "2": 0.0125, "3": 0.0618}, "4": {"1": 0.6817, "2": 0.0169, "3": 0.0752, "4": 0.2262}}, "commodity_effective_number": 7.933, "commodity_hhi": 0.126056, "country_effective_number": 3.5668, "route_effective_number": 8.0303, "top_route_share": 0.1994}
