# r002-a2-upgrade-timing

- Previous round: round-001
- Hypothesis: Cost-of-delay curve and per-tier contribution: payback-1.0 upgrades allowed from day 1/5/10/20/30, or capped at tier 2/3.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-a2-upgrade-timing (v1, ablation)

**Question:** Cost-of-delay curve and per-tier contribution: payback-1.0 upgrades allowed from day 1/5/10/20/30, or capped at tier 2/3.

- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.
- OP-SHIP-01 (register text): Tier count and cargo capacity per tier

Plan `p-8ef3e561c65870b006d486a6`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `ec7e67508e38d7819025a62587b7cec3c38d5a34` 0.2.0, Balance Lab 0.1.0 `525a5835f68674c603d0f92ef59187eb3b4bd02f`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 1400, "incomplete": 0, "failed": 0, "error": 0, "total": 1400}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 11 | 1.001 | None | 9.4929 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1 | 100/100 | 1,206,249 | 1,224,065 (1,207,725..1,242,014) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__pb1_from10 | 100/100 | 1,191,059 | 1,204,268 (1,184,190..1,224,529) | 1,064,001 | 1,398,449 | 10.0 | {"4": 100} | 29,928 | 0.0 |
| arbitrage__pb1_from20 | 100/100 | 1,038,355 | 1,039,312 (1,022,647..1,053,635) | 910,779 | 1,174,424 | 20.0 | {"4": 100} | 25,877 | 0.0 |
| arbitrage__pb1_from30 | 100/100 | 863,506 | 862,961 (847,227..877,386) | 734,986 | 996,497 | 30.0 | {"4": 100} | 20,350 | 0.0 |
| arbitrage__pb1_from5 | 100/100 | 1,205,886 | 1,222,078 (1,204,923..1,238,422) | 1,099,795 | 1,396,791 | 5.0 | {"4": 100} | 32,083 | 0.0 |
| arbitrage__pb1_max2 | 100/100 | 448,175 | 446,192 (435,641..456,774) | 361,893 | 528,328 | 1.0 | {"2": 100} | 9,671 | 0.0 |
| arbitrage__pb1_max3 | 100/100 | 766,041 | 757,509 (744,170..771,679) | 642,007 | 857,924 | 1.0 | {"3": 100} | 17,377 | 0.0 |
| hybrid__pb1 | 100/100 | 1,550,708 | 1,554,539 (1,531,881..1,579,042) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| hybrid__pb1_from10 | 100/100 | 1,481,688 | 1,478,020 (1,456,602..1,503,540) | 1,303,062 | 1,672,443 | 10.0 | {"4": 100} | 63,705 | 0.0 |
| hybrid__pb1_from20 | 100/100 | 1,303,417 | 1,311,025 (1,290,690..1,331,675) | 1,154,135 | 1,471,077 | 20.0 | {"4": 100} | 58,888 | 0.0 |
| hybrid__pb1_from30 | 100/100 | 1,094,743 | 1,095,250 (1,078,968..1,111,686) | 975,013 | 1,229,615 | 30.0 | {"4": 100} | 46,712 | 0.0 |
| hybrid__pb1_from5 | 100/100 | 1,549,207 | 1,553,401 (1,531,362..1,574,093) | 1,386,049 | 1,712,143 | 5.0 | {"4": 100} | 66,269 | 0.0 |
| hybrid__pb1_max2 | 100/100 | 645,313 | 650,659 (636,520..664,329) | 537,498 | 766,378 | 1.0 | {"2": 100} | 25,639 | 0.0 |
| hybrid__pb1_max3 | 100/100 | 1,042,010 | 1,044,892 (1,025,907..1,063,356) | 915,945 | 1,186,737 | 1.0 | {"3": 100} | 43,416 | 0.0 |
- arbitrage__pb1 − arbitrage__pb1_from5: median 598, mean CI [-4755.273, 7921.694], 52-48, p=0.764353
- arbitrage__pb1 − arbitrage__pb1_from10: median 21,553, mean CI [8264.668, 30657.239], 69-31, p=0.000183
- arbitrage__pb1 − arbitrage__pb1_from20: median 187,290, mean CI [173148.571, 196830.711], 99-1, p=0.0
- arbitrage__pb1 − arbitrage__pb1_from30: median 360,796, mean CI [345451.47, 376141.628], 100-0, p=0.0
- hybrid__pb1 − hybrid__pb1_from5: median -1,035, mean CI [-13122.143, 15718.65], 49-51, p=0.920411
- hybrid__pb1 − hybrid__pb1_from10: median 71,579, mean CI [55838.351, 95060.842], 80-20, p=0.0
- hybrid__pb1 − hybrid__pb1_from20: median 240,993, mean CI [222617.387, 262591.989], 100-0, p=0.0
- hybrid__pb1 − hybrid__pb1_from30: median 466,804, mean CI [436244.34, 481695.692], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__pb1_max2: median 770,884, mean CI [763889.857, 792125.157], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__pb1_max3: median 463,867, mean CI [455575.644, 478170.421], 100-0, p=0.0
- hybrid__pb1 − hybrid__pb1_max2: median 909,245, mean CI [882480.264, 926524.888], 100-0, p=0.0
- hybrid__pb1 − hybrid__pb1_max3: median 504,435, mean CI [492424.04, 526523.118], 100-0, p=0.0

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9256, "2": 0.0127, "3": 0.0269, "4": 0.0348}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.972, "2": 0.028}, "3": {"1": 0.9134, "2": 0.0183, "3": 0.0683}, "4": {"1": 0.7318, "2": 0.019, "3": 0.0717, "4": 0.1775}}, "commodity_effective_number": 9.4929, "commodity_hhi": 0.105342, "country_effective_number": 3.5297, "route_effective_number": 7.6167, "top_route_share": 0.2221}
