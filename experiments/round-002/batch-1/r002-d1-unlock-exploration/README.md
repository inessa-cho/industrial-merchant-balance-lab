# r002-d1-unlock-exploration

- Previous round: round-001
- Hypothesis: Do agents under-use newly unlocked goods because they under-explore the late countries D-F? Same logic with stronger exploration.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-d1-unlock-exploration (v1, ablation)

**Question:** Do agents under-use newly unlocked goods because they under-explore the late countries D-F? Same logic with stronger exploration.

- OP-BAL-03 (register text): Late-game dominance: whether tier-4 goods (chipmaking equipment, power transformers, humanoid and construction machinery) crowd out every earlier good once Feronica opens.
- OP-GAME-01 (register text): Structural

Plan `p-3b446156295d1d24f9ccc5be`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `4b366b2dbc33f9bc921fc85a31a764c980074309`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 1300, "incomplete": 0, "failed": 0, "error": 0, "total": 1300}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 12 | 1.0307 | None | 9.4514 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1__default | 100/100 | 1,206,249 | 1,224,065 (1,207,304..1,243,079) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| arbitrage__pb1__explore_bonus | 100/100 | 1,231,496 | 1,245,613 (1,226,948..1,263,710) | 1,112,449 | 1,401,391 | 1.0 | {"4": 100} | 33,151 | 0.0 |
| arbitrage__pb1__explore_fresh | 100/100 | 1,079,781 | 1,082,873 (1,065,932..1,098,985) | 940,149 | 1,232,951 | 1.0 | {"4": 100} | 32,803 | 0.0 |
| hybrid__default | 100/100 | 1,550,708 | 1,554,539 (1,531,343..1,576,562) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| hybrid__explore_bonus | 100/100 | 1,530,700 | 1,525,061 (1,501,932..1,547,332) | 1,361,763 | 1,700,271 | 1.0 | {"4": 100} | 66,454 | 0.0 |
| hybrid__explore_fresh | 100/100 | 1,505,281 | 1,496,085 (1,474,595..1,515,245) | 1,309,479 | 1,647,481 | 1.0 | {"4": 100} | 66,176 | 0.0 |
| inventory_optimizer__pb1__default | 100/100 | 1,599,342 | 1,597,050 (1,569,544..1,624,709) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__pb1__explore_bonus | 100/100 | 1,672,513 | 1,663,842 (1,636,652..1,689,598) | 1,440,468 | 1,885,987 | 1.0 | {"4": 100} | 73,394 | 0.0 |
| inventory_optimizer__pb1__explore_fresh | 100/100 | 1,622,728 | 1,623,930 (1,601,770..1,648,494) | 1,435,119 | 1,777,741 | 1.0 | {"4": 100} | 74,997 | 0.0 |
| route_optimizer__pb1__default | 100/100 | 1,241,805 | 1,249,072 (1,227,866..1,269,828) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |
| route_optimizer__pb1__explore_bonus | 100/100 | 1,195,512 | 1,195,667 (1,178,593..1,212,201) | 1,045,371 | 1,335,235 | 1.0 | {"4": 100} | 35,236 | 0.0 |
| route_optimizer__pb1__explore_fresh | 100/100 | 1,143,070 | 1,138,468 (1,122,957..1,154,185) | 1,011,242 | 1,283,580 | 1.0 | {"4": 100} | 34,770 | 0.0 |
- arbitrage__pb1__explore_bonus − arbitrage__pb1__default: median 29,753, mean CI [10769.297, 31544.403], 70-30, p=7.9e-05
- arbitrage__pb1__explore_fresh − arbitrage__pb1__default: median -145,867, mean CI [-153213.016, -130483.876], 1-99, p=0.0
- inventory_optimizer__pb1__explore_bonus − inventory_optimizer__pb1__default: median 65,973, mean CI [47011.987, 86896.787], 72-28, p=1.3e-05
- inventory_optimizer__pb1__explore_fresh − inventory_optimizer__pb1__default: median 17,071, mean CI [3282.374, 49844.698], 58-42, p=0.133211
- route_optimizer__pb1__explore_bonus − route_optimizer__pb1__default: median -54,524, mean CI [-69405.621, -37298.109], 23-77, p=0.0
- route_optimizer__pb1__explore_fresh − route_optimizer__pb1__default: median -119,100, mean CI [-128546.315, -93001.409], 12-88, p=0.0
- hybrid__explore_bonus − hybrid__default: median -32,782, mean CI [-49056.282, -10513.046], 34-66, p=0.00179
- hybrid__explore_fresh − hybrid__default: median -71,402, mean CI [-77529.624, -38489.661], 22-78, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.00924, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.418335, "2": 0.451529, "3": 0.452864, "4": 0.471017}, "country_price_dispersion_cv": 0.146577, "inventory_ratio": 0.999774, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9299, "2": 0.0146, "3": 0.0258, "4": 0.0298}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9624, "2": 0.0376}, "3": {"1": 0.9101, "2": 0.0216, "3": 0.0683}, "4": {"1": 0.7281, "2": 0.0229, "3": 0.0805, "4": 0.1684}}, "commodity_effective_number": 9.4514, "commodity_hhi": 0.105804, "country_effective_number": 3.7806, "route_effective_number": 9.2341, "top_route_share": 0.1743}
