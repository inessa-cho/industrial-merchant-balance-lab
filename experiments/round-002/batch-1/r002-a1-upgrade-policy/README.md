# r002-a1-upgrade-policy

- Previous round: round-001
- Hypothesis: Separate trading logic from ship-upgrade policy: five trading logics x {never, eager, payback 1.0, payback 3.0, payback 1.0 with working-capital reserve = starting cash}.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-a1-upgrade-policy (v1, ablation)

**Question:** Separate trading logic from ship-upgrade policy: five trading logics x {never, eager, payback 1.0, payback 3.0, payback 1.0 with working-capital reserve = starting cash}.

- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.
- OP-EVAL-02 (register text): Starting cash
- OP-SHIP-01 (register text): Tier count and cargo capacity per tier

Plan `p-5cc5c416b8c79574a792fca2`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `4b366b2dbc33f9bc921fc85a31a764c980074309`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 2600, "incomplete": 0, "failed": 0, "error": 0, "total": 2600}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 20 | 1.0365 | None | 9.4166 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__eager | 100/100 | 1,206,249 | 1,224,065 (1,206,558..1,240,585) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__never | 100/100 | 250,242 | 255,080 (247,036..263,062) | 201,040 | 323,329 | - | {"1": 100} | 5,441 | 0.0 |
| arbitrage__pb1 | 100/100 | 1,206,249 | 1,224,065 (1,207,725..1,242,014) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__pb3 | 100/100 | 1,206,249 | 1,224,065 (1,206,262..1,243,292) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__wc | 100/100 | 1,229,520 | 1,248,271 (1,230,594..1,266,875) | 1,121,284 | 1,425,144 | 2.0 | {"4": 100} | 33,108 | 0.0 |
| hybrid__eager | 100/100 | 1,558,080 | 1,545,309 (1,521,161..1,570,669) | 1,345,463 | 1,740,729 | 1.0 | {"4": 100} | 66,345 | 0.0 |
| hybrid__never | 100/100 | 381,922 | 378,469 (370,356..386,622) | 311,529 | 435,248 | - | {"1": 100} | 15,116 | 0.0 |
| hybrid__pb1 | 100/100 | 1,550,708 | 1,554,539 (1,531,881..1,579,042) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| hybrid__pb3 | 100/100 | 1,550,708 | 1,554,539 (1,530,823..1,577,047) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| hybrid__wc | 100/100 | 1,594,775 | 1,599,367 (1,578,209..1,622,004) | 1,420,467 | 1,783,389 | 1.0 | {"4": 100} | 69,121 | 0.0 |
| inventory_optimizer__eager | 100/100 | 1,599,342 | 1,597,050 (1,570,027..1,625,069) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__never | 100/100 | 464,315 | 463,934 (455,627..472,826) | 391,539 | 548,385 | - | {"1": 100} | 14,056 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,599,342 | 1,597,050 (1,568,784..1,624,000) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__pb3 | 100/100 | 1,599,342 | 1,597,050 (1,570,186..1,623,828) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,657,699 | 1,658,174 (1,630,109..1,683,295) | 1,402,697 | 1,876,185 | 2.0 | {"4": 100} | 71,381 | 0.0 |
| news__eager | 100/100 | 1,222,415 | 1,219,459 (1,201,943..1,235,935) | 1,084,368 | 1,374,750 | 1.0 | {"4": 100} | 34,036 | 0.0 |
| news__never | 100/100 | 250,344 | 260,342 (251,931..268,973) | 203,186 | 349,661 | - | {"1": 100} | 5,416 | 0.0 |
| news__pb1 | 100/100 | 1,222,415 | 1,219,459 (1,200,725..1,238,382) | 1,084,368 | 1,374,750 | 1.0 | {"4": 100} | 34,036 | 0.0 |
| news__pb3 | 100/100 | 1,222,415 | 1,219,459 (1,202,081..1,237,073) | 1,084,368 | 1,374,750 | 1.0 | {"4": 100} | 34,036 | 0.0 |
| news__wc | 100/100 | 1,242,304 | 1,248,312 (1,231,609..1,267,228) | 1,120,016 | 1,428,465 | 2.0 | {"4": 100} | 34,610 | 0.0 |
| route_optimizer__eager | 100/100 | 1,241,805 | 1,249,072 (1,227,310..1,269,686) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
| route_optimizer__never | 100/100 | 301,993 | 305,814 (297,926..314,105) | 241,495 | 366,330 | - | {"1": 100} | 7,522 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,241,805 | 1,249,072 (1,229,322..1,269,868) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
| route_optimizer__pb3 | 100/100 | 1,241,805 | 1,249,072 (1,227,265..1,268,108) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
| route_optimizer__wc | 100/100 | 1,272,534 | 1,285,188 (1,266,949..1,305,889) | 1,139,105 | 1,462,370 | 2.0 | {"4": 100} | 33,974 | 0.0 |
- arbitrage__eager − arbitrage__never: median 957,865, mean CI [954171.513, 984091.466], 100-0, p=0.0
- arbitrage__pb1 − arbitrage__never: median 957,865, mean CI [953197.809, 984890.851], 100-0, p=0.0
- arbitrage__pb3 − arbitrage__never: median 957,865, mean CI [953970.895, 985889.394], 100-0, p=0.0
- arbitrage__wc − arbitrage__never: median 981,389, mean CI [977451.117, 1009980.031], 100-0, p=0.0
- news__eager − news__never: median 951,894, mean CI [943128.529, 974547.867], 100-0, p=0.0
- news__pb1 − news__never: median 951,894, mean CI [943396.886, 974767.554], 100-0, p=0.0
- news__pb3 − news__never: median 951,894, mean CI [942964.183, 974959.513], 100-0, p=0.0
- news__wc − news__never: median 972,603, mean CI [972976.348, 1004438.922], 100-0, p=0.0
- inventory_optimizer__eager − inventory_optimizer__never: median 1,135,158, mean CI [1109121.845, 1156881.477], 100-0, p=0.0
- inventory_optimizer__pb1 − inventory_optimizer__never: median 1,135,158, mean CI [1108737.348, 1157451.886], 100-0, p=0.0
- inventory_optimizer__pb3 − inventory_optimizer__never: median 1,135,158, mean CI [1111122.987, 1154337.082], 100-0, p=0.0
- inventory_optimizer__wc − inventory_optimizer__never: median 1,194,035, mean CI [1173383.823, 1215775.195], 100-0, p=0.0
- route_optimizer__eager − route_optimizer__never: median 931,958, mean CI [920177.832, 965211.96], 100-0, p=0.0
- route_optimizer__pb1 − route_optimizer__never: median 931,958, mean CI [923726.021, 965731.83], 100-0, p=0.0
- route_optimizer__pb3 − route_optimizer__never: median 931,958, mean CI [922725.413, 964558.61], 100-0, p=0.0
- route_optimizer__wc − route_optimizer__never: median 982,751, mean CI [959503.16, 1000452.493], 100-0, p=0.0
- hybrid__eager − hybrid__never: median 1,166,725, mean CI [1145502.943, 1188924.957], 100-0, p=0.0
- hybrid__pb1 − hybrid__never: median 1,180,222, mean CI [1153015.722, 1196652.257], 100-0, p=0.0
- hybrid__pb3 − hybrid__never: median 1,180,222, mean CI [1154001.057, 1197377.309], 100-0, p=0.0
- hybrid__wc − hybrid__never: median 1,228,824, mean CI [1200300.748, 1240199.859], 100-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.00924, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.418335, "2": 0.451529, "3": 0.452864, "4": 0.471017}, "country_price_dispersion_cv": 0.146577, "inventory_ratio": 0.999774, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9374, "2": 0.0114, "3": 0.0227, "4": 0.0285}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9717, "2": 0.0283}, "3": {"1": 0.9241, "2": 0.0163, "3": 0.0596}, "4": {"1": 0.7479, "2": 0.0195, "3": 0.0711, "4": 0.1615}}, "commodity_effective_number": 9.4166, "commodity_hhi": 0.106196, "country_effective_number": 3.5859, "route_effective_number": 8.1781, "top_route_share": 0.1872}
