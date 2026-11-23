# r002-c1-capacity-x-price

- Previous round: round-001
- Hypothesis: Capacity x tier-3/4 price for the shortlisted curves (linear, moderate) at tier-3/4 price x2: does a higher price make upgrade timing and working capital matter while upgrades stay clearly attractive?
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-c1-capacity-x-price (v1, interaction)

**Question:** Capacity x tier-3/4 price for the shortlisted curves (linear, moderate) at tier-3/4 price x2: does a higher price make upgrade timing and working capital matter while upgrades stay clearly attractive?

- OP-SHIP-01 (register text): Tier count and cargo capacity per tier
- OP-SHIP-02 (register text): Upgrade cost (new ship price) per tier
- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.

Plan `p-cfb9c49cef02ce3605f27758`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `c0ea0f492d63e3820abc57c5647088351356b280`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 3300, "incomplete": 0, "failed": 0, "error": 0, "total": 3300}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 10 | 1.0365 | 1.0 | 9.1882 | 0.0 | yes |
| linear__t34_price_x2 | `{"ship.t1.capacity": 40, "ship.t2.capacity": 80, "ship.t3.capacity": 120, "ship.t3.price": 52000, "ship.t4.capacity": 160, "ship.t4.price": 140000}` | 10 | 1.0208 | 1.0 | 7.8377 | 0.0 | yes |
| moderate__t34_price_x2 | `{"ship.t1.capacity": 40, "ship.t2.capacity": 70, "ship.t3.capacity": 120, "ship.t3.price": 52000, "ship.t4.capacity": 200, "ship.t4.price": 140000}` | 9 | 1.0455 | 1.0 | 8.1197 | 0.0 |  |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 1,066,676 | 1,073,959 (1,057,205..1,090,982) | 950,643 | 1,227,750 | 1.0 | {"4": 100} | 25,590 | 0.0 |
| arbitrage__eager | 100/100 | 1,206,249 | 1,224,065 (1,206,558..1,240,585) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,036..263,062) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 1,206,249 | 1,224,065 (1,207,725..1,242,014) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__wc | 100/100 | 1,229,520 | 1,248,271 (1,230,594..1,266,875) | 1,121,284 | 1,425,144 | 2.0 | {"4": 100} | 33,108 | 0.0 |
| hybrid | 100/100 | 1,550,708 | 1,554,539 (1,530,843..1,575,401) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| hybrid__wc | 100/100 | 1,594,775 | 1,599,367 (1,578,209..1,622,004) | 1,420,467 | 1,783,389 | 1.0 | {"4": 100} | 69,121 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,599,342 | 1,597,050 (1,568,784..1,624,000) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,657,699 | 1,658,174 (1,630,109..1,683,295) | 1,402,697 | 1,876,185 | 2.0 | {"4": 100} | 71,381 | 0.0 |
| news__pb1 | 100/100 | 1,222,415 | 1,219,459 (1,200,725..1,238,382) | 1,084,368 | 1,374,750 | 1.0 | {"4": 100} | 34,036 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,241,805 | 1,249,072 (1,229,322..1,269,868) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
- arbitrage__eager − arbitrage__never: median 957,865, mean CI [954171.513, 984091.466], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 957,865, mean CI [953197.809, 984890.851], 100-0, p=0.0
- arbitrage__wc − arbitrage__never: median 981,389, mean CI [977451.117, 1009980.031], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 1,335,753, mean CI [1315580.115, 1366430.576], 100-0, p=0.0
- inventory_optimizer__wc − arbitrage__never: median 1,398,422, mean CI [1382052.056, 1424332.529], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 977,025, mean CI [973470.954, 1013740.7], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 959,802, mean CI [948601.261, 981056.17], 100-0, p=0.0
- hybrid − arbitrage__never: median 1,298,806, mean CI [1279717.178, 1320294.042], 100-0, p=0.0
- hybrid__wc − arbitrage__never: median 1,338,313, mean CI [1324786.781, 1363855.92], 100-0, p=0.0
- aggressive − arbitrage__never: median 808,396, mean CI [805402.756, 834591.316], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__eager: median 0, mean CI [0.0, 0.0], 0-0, p=None
- arbitrage__wc − arbitrage__pb1: median 21,095, mean CI [17009.265, 30763.776], 86-14, p=0.0
- inventory_optimizer__wc − inventory_optimizer__pb1: median 60,901, mean CI [47924.643, 74497.578], 86-14, p=0.0
- hybrid__wc − hybrid: median 39,247, mean CI [30011.252, 60352.293], 70-26, p=8e-06

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9425, "2": 0.0111, "3": 0.0207, "4": 0.0257}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9733, "2": 0.0267}, "3": {"1": 0.9301, "2": 0.016, "3": 0.0539}, "4": {"1": 0.7672, "2": 0.0199, "3": 0.0659, "4": 0.1471}}, "commodity_effective_number": 9.1882, "commodity_hhi": 0.108835, "country_effective_number": 3.5565, "route_effective_number": 7.9355, "top_route_share": 0.2104}

## linear__t34_price_x2

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 617,893 | 623,860 (609,535..638,993) | 513,419 | 748,093 | 1.0 | {"4": 100} | 15,790 | 0.0 |
| arbitrage__eager | 100/100 | 620,902 | 616,771 (602,812..630,860) | 488,906 | 730,428 | 1.0 | {"4": 100} | 15,764 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,071..263,021) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 580,965 | 575,194 (563,859..586,542) | 483,522 | 682,003 | 1.0 | {"3": 100} | 13,549 | 0.0 |
| arbitrage__wc | 100/100 | 587,788 | 581,168 (570,105..592,383) | 491,662 | 682,071 | 2.0 | {"3": 100} | 13,606 | 0.0 |
| hybrid | 100/100 | 850,138 | 839,522 (821,477..855,885) | 693,387 | 978,918 | 1.0 | {"3": 99, "4": 1} | 34,173 | 0.0 |
| hybrid__wc | 100/100 | 839,421 | 851,767 (832,563..872,101) | 720,433 | 1,038,214 | 1.0 | {"3": 90, "4": 10} | 35,676 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 899,642 | 899,611 (880,580..919,348) | 745,560 | 1,056,942 | 1.0 | {"3": 83, "4": 17} | 35,946 | 0.0 |
| inventory_optimizer__wc | 100/100 | 918,376 | 929,852 (909,267..951,120) | 791,114 | 1,111,166 | 2.0 | {"3": 70, "4": 30} | 37,572 | 0.0 |
| news__pb1 | 100/100 | 578,211 | 578,238 (565,514..589,126) | 477,519 | 681,130 | 1.0 | {"3": 100} | 13,631 | 0.0 |
| route_optimizer__pb1 | 100/100 | 583,379 | 580,350 (568,483..591,844) | 487,728 | 663,786 | 1.0 | {"3": 100} | 15,529 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -449,128 (0-100, p=0.0); arbitrage__eager -601,611 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -646,086 (0-100, p=0.0); arbitrage__wc -660,081 (0-100, p=0.0); hybrid -712,551 (0-100, p=0.0); hybrid__wc -748,351 (0-100, p=0.0); inventory_optimizer__pb1 -705,478 (0-100, p=0.0); inventory_optimizer__wc -740,336 (0-100, p=0.0); news__pb1 -634,658 (0-100, p=0.0); route_optimizer__pb1 -663,414 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 363,618, mean CI [348888.268, 371933.173], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 313,890, mean CI [311674.066, 327686.02], 100-0, p=0.0
- arbitrage__wc − arbitrage__never: median 319,361, mean CI [317391.149, 334188.92], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 641,724, mean CI [629318.285, 660501.773], 100-0, p=0.0
- inventory_optimizer__wc − arbitrage__never: median 660,632, mean CI [656653.188, 692305.395], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 323,202, mean CI [316174.897, 334370.616], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 317,505, mean CI [314381.425, 331404.544], 100-0, p=0.0
- hybrid − arbitrage__never: median 589,235, mean CI [569662.964, 598739.528], 100-0, p=0.0
- hybrid__wc − arbitrage__never: median 584,161, mean CI [581404.135, 613282.457], 100-0, p=0.0
- aggressive − arbitrage__never: median 363,372, mean CI [357719.742, 379735.979], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__eager: median -41,239, mean CI [-48566.36, -35300.864], 12-88, p=0.0
- arbitrage__wc − arbitrage__pb1: median 4,933, mean CI [3968.382, 8015.527], 84-16, p=0.0
- inventory_optimizer__wc − inventory_optimizer__pb1: median 21,697, mean CI [18846.537, 42540.59], 75-25, p=1e-06
- hybrid__wc − hybrid: median 3,780, mean CI [-420.073, 26053.267], 59-29, p=0.001824

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9267, "2": 0.0079, "3": 0.0244, "4": 0.0411}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9827, "2": 0.0173}, "3": {"1": 0.9154, "2": 0.0139, "3": 0.0706}, "4": {"1": 0.6708, "2": 0.0154, "3": 0.0763, "4": 0.2375}}, "commodity_effective_number": 7.8377, "commodity_hhi": 0.127588, "country_effective_number": 3.5422, "route_effective_number": 7.8037, "top_route_share": 0.2195}

## moderate__t34_price_x2

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| aggressive | 100/100 | 715,767 | 717,202 (701,822..732,756) | 597,070 | 856,107 | 1.0 | {"4": 100} | 17,469 | 0.0 |
| arbitrage__eager | 100/100 | 718,505 | 724,661 (709,515..740,011) | 600,708 | 857,809 | 1.0 | {"4": 100} | 18,214 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,948..263,093) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 586,404 | 617,498 (594,276..641,004) | 481,156 | 850,979 | 1.0 | {"3": 72, "4": 28} | 14,928 | 0.0 |
| arbitrage__wc | 100/100 | 594,570 | 630,724 (606,686..655,948) | 486,196 | 858,252 | 2.0 | {"3": 69, "4": 31} | 14,942 | 0.0 |
| hybrid | 100/100 | 1,007,678 | 970,291 (939,373..1,000,341) | 721,475 | 1,180,858 | 1.0 | {"3": 22, "4": 78} | 43,345 | 0.0 |
| hybrid__wc | 100/100 | 1,023,848 | 1,019,596 (995,254..1,042,085) | 830,910 | 1,186,625 | 1.0 | {"3": 2, "4": 98} | 45,672 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,107,396 | 1,109,591 (1,088,489..1,131,194) | 926,103 | 1,297,634 | 1.0 | {"4": 100} | 47,600 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,157,758 | 1,148,126 (1,127,638..1,168,246) | 983,388 | 1,341,679 | 2.0 | {"4": 100} | 48,739 | 0.0 |
| news__pb1 | 100/100 | 593,269 | 626,396 (602,131..651,093) | 475,649 | 845,824 | 1.0 | {"3": 69, "4": 31} | 14,830 | 0.0 |
| route_optimizer__pb1 | 100/100 | 578,492 | 600,354 (581,202..620,778) | 476,715 | 822,709 | 1.0 | {"3": 81, "4": 19} | 15,866 | 0.0 |

Paired vs baseline (same engine and agent seeds): aggressive -355,187 (0-100, p=0.0); arbitrage__eager -493,288 (0-100, p=0.0); arbitrage__never 0 (0-0, p=None); arbitrage__pb1 -625,070 (0-100, p=0.0); arbitrage__wc -629,670 (0-100, p=0.0); hybrid -554,284 (0-100, p=0.0); hybrid__wc -571,452 (0-100, p=0.0); inventory_optimizer__pb1 -486,938 (0-100, p=0.0); inventory_optimizer__wc -508,873 (0-100, p=0.0); news__pb1 -596,462 (0-100, p=0.0); route_optimizer__pb1 -648,247 (0-100, p=0.0)
- arbitrage__eager − arbitrage__never: median 463,347, mean CI [457156.865, 482651.187], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 322,042, mean CI [343310.581, 382027.619], 100-0, p=0.0
- arbitrage__wc − arbitrage__never: median 335,718, mean CI [355357.687, 396059.168], 100-0, p=0.0
- inventory_optimizer__pb1 − arbitrage__never: median 857,982, mean CI [836927.409, 873841.031], 100-0, p=0.0
- inventory_optimizer__wc − arbitrage__never: median 901,613, mean CI [873426.081, 912479.629], 100-0, p=0.0
- route_optimizer__pb1 − arbitrage__never: median 320,893, mean CI [326869.688, 363265.598], 100-0, p=0.0
- news__pb1 − arbitrage__never: median 328,413, mean CI [351185.807, 390864.422], 100-0, p=0.0
- hybrid − arbitrage__never: median 740,935, mean CI [688129.719, 743362.924], 100-0, p=0.0
- hybrid__wc − arbitrage__never: median 776,921, mean CI [744006.401, 785458.56], 100-0, p=0.0
- aggressive − arbitrage__never: median 452,715, mean CI [448444.015, 475019.726], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__eager: median -133,033, mean CI [-120690.093, -92449.337], 1-72, p=0.0
- arbitrage__wc − arbitrage__pb1: median 6,632, mean CI [5095.089, 22141.984], 83-17, p=0.0
- inventory_optimizer__wc − inventory_optimizer__pb1: median 31,036, mean CI [26647.138, 51464.713], 79-21, p=0.0
- hybrid__wc − hybrid: median 11,853, mean CI [26991.385, 75046.559], 60-35, p=0.013379

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9319, "2": 0.0088, "3": 0.0228, "4": 0.0366}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9813, "2": 0.0187}, "3": {"1": 0.9258, "2": 0.0137, "3": 0.0605}, "4": {"1": 0.7176, "2": 0.0157, "3": 0.0674, "4": 0.1993}}, "commodity_effective_number": 8.1197, "commodity_hhi": 0.123157, "country_effective_number": 3.4926, "route_effective_number": 7.5498, "top_route_share": 0.2274}
