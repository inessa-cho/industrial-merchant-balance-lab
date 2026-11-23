# r002-d2-unlock-economy

- Previous round: round-001
- Hypothesis: Is low use of tier-2/3 goods an economy effect? (a) double their market stock; (b) move the core exporter hub B to producer price level (K 0.80) for tier-2/3 goods, giving core-country spreads comparable to tier-1 bulk goods.
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-d2-unlock-economy (v1, sensitivity)

**Question:** Is low use of tier-2/3 goods an economy effect? (a) double their market stock; (b) move the core exporter hub B to producer price level (K 0.80) for tier-2/3 goods, giving core-country spreads comparable to tier-1 bulk goods.

- OP-BAL-03 (register text): Late-game dominance: whether tier-4 goods (chipmaking equipment, power transformers, humanoid and construction machinery) crowd out every earlier good once Feronica opens.
- OP-DATA-06 (register text): Baseline

Plan `p-26ffc374efbfe367d79a9c7c`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `c0ea0f492d63e3820abc57c5647088351356b280`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 2100, "incomplete": 0, "failed": 0, "error": 0, "total": 2100}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 5 | 1.0458 | 1.0 | 9.5283 | 0.0 |  |
| newgoods_stock_x2 | `{}` | 5 | 1.0335 | 1.0 | 9.769 | 0.0 | yes |
| newgoods_core_hub_k080 | `{}` | 5 | 1.0336 | 1.0 | 9.5847 | 0.0 |  |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1 | 100/100 | 1,206,249 | 1,224,065 (1,207,725..1,242,014) | 1,107,253 | 1,386,418 | 1.0 | {"4": 100} | 32,097 | 0.0 |
| diversified | 100/100 | 181,230 | 183,268 (179,818..186,694) | 157,757 | 214,608 | - | {"1": 100} | 7,370 | 0.0 |
| hybrid | 100/100 | 1,550,708 | 1,554,539 (1,530,843..1,575,401) | 1,379,265 | 1,750,259 | 1.0 | {"4": 100} | 66,789 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,599,342 | 1,597,050 (1,568,784..1,624,000) | 1,363,801 | 1,821,545 | 1.0 | {"4": 100} | 67,982 | 0.0 |
| inventory_optimizer__pb1__explore_bonus | 100/100 | 1,672,513 | 1,663,842 (1,636,652..1,689,598) | 1,440,468 | 1,885,987 | 1.0 | {"4": 100} | 73,394 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,241,805 | 1,249,072 (1,229,322..1,269,868) | 1,108,073 | 1,419,966 | 1.0 | {"4": 100} | 32,888 | 0.0 |

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.00924, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.418335, "2": 0.451529, "3": 0.452864, "4": 0.471017}, "country_price_dispersion_cv": 0.146577, "inventory_ratio": 0.999774, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9352, "2": 0.0119, "3": 0.0239, "4": 0.029}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9696, "2": 0.0304}, "3": {"1": 0.9202, "2": 0.0171, "3": 0.0627}, "4": {"1": 0.7453, "2": 0.019, "3": 0.0735, "4": 0.1622}}, "commodity_effective_number": 9.5283, "commodity_hhi": 0.10495, "country_effective_number": 3.624, "route_effective_number": 8.6999, "top_route_share": 0.156}

## newgoods_stock_x2

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1 | 100/100 | 1,206,210 | 1,224,717 (1,206,883..1,243,972) | 1,108,473 | 1,387,514 | 1.0 | {"4": 100} | 31,953 | 0.0 |
| diversified | 100/100 | 181,230 | 183,268 (179,768..186,510) | 157,757 | 214,608 | - | {"1": 100} | 7,370 | 0.0 |
| hybrid | 100/100 | 1,566,383 | 1,557,770 (1,532,033..1,582,588) | 1,358,518 | 1,733,985 | 1.0 | {"4": 100} | 67,366 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,632,580 | 1,622,636 (1,595,693..1,650,632) | 1,408,112 | 1,865,469 | 1.0 | {"4": 100} | 69,477 | 0.0 |
| inventory_optimizer__pb1__explore_bonus | 100/100 | 1,687,298 | 1,683,840 (1,659,406..1,709,921) | 1,435,905 | 1,919,089 | 1.0 | {"4": 100} | 75,075 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,232,785 | 1,241,643 (1,220,131..1,263,384) | 1,078,257 | 1,421,367 | 1.0 | {"4": 100} | 33,305 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage__pb1 374 (54-39, p=0.146177); diversified 0 (0-0, p=None); hybrid 3,823 (52-48, p=0.764353); inventory_optimizer__pb1 24,470 (70-30, p=7.9e-05); inventory_optimizer__pb1__explore_bonus 17,710 (77-23, p=0.0); route_optimizer__pb1 -4,003 (48-52, p=0.764353)

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.00924, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.418335, "2": 0.451529, "3": 0.452864, "4": 0.471017}, "country_price_dispersion_cv": 0.146577, "inventory_ratio": 0.999786, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9172, "2": 0.0161, "3": 0.0391, "4": 0.0277}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9599, "2": 0.0401}, "3": {"1": 0.8765, "2": 0.0234, "3": 0.1}, "4": {"1": 0.7058, "2": 0.0258, "3": 0.118, "4": 0.1505}}, "commodity_effective_number": 9.769, "commodity_hhi": 0.102365, "country_effective_number": 3.6486, "route_effective_number": 8.8397, "top_route_share": 0.1531}

## newgoods_core_hub_k080

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__pb1 | 100/100 | 1,208,783 | 1,226,184 (1,207,993..1,246,291) | 1,105,861 | 1,405,797 | 1.0 | {"4": 100} | 32,462 | 0.0 |
| diversified | 100/100 | 182,147 | 182,765 (179,594..185,951) | 158,474 | 209,435 | - | {"1": 100} | 7,387 | 0.0 |
| hybrid | 100/100 | 1,564,928 | 1,555,926 (1,534,629..1,577,214) | 1,366,487 | 1,741,934 | 1.0 | {"4": 100} | 66,116 | 0.0 |
| inventory_optimizer__pb1 | 100/100 | 1,613,893 | 1,607,927 (1,581,319..1,635,749) | 1,376,022 | 1,868,695 | 1.0 | {"4": 100} | 68,515 | 0.0 |
| inventory_optimizer__pb1__explore_bonus | 100/100 | 1,668,060 | 1,668,658 (1,639,793..1,693,873) | 1,440,364 | 1,885,755 | 1.0 | {"4": 100} | 73,898 | 0.0 |
| route_optimizer__pb1 | 100/100 | 1,243,651 | 1,254,284 (1,235,890..1,274,492) | 1,105,304 | 1,428,043 | 1.0 | {"4": 100} | 33,101 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage__pb1 555 (54-37, p=0.092947); diversified 53.3 (51-49, p=0.920411); hybrid 4,872 (53-47, p=0.617299); inventory_optimizer__pb1 7,631 (60-40, p=0.056888); inventory_optimizer__pb1__explore_bonus 3,823 (57-43, p=0.193348); route_optimizer__pb1 3,855 (60-38, p=0.03336)

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.00924, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.418335, "2": 0.454773, "3": 0.459511, "4": 0.477242}, "country_price_dispersion_cv": 0.149471, "inventory_ratio": 0.999774, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9288, "2": 0.0156, "3": 0.0269, "4": 0.0287}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9605, "2": 0.0395}, "3": {"1": 0.9063, "2": 0.0228, "3": 0.0709}, "4": {"1": 0.7327, "2": 0.0251, "3": 0.0822, "4": 0.16}}, "commodity_effective_number": 9.5847, "commodity_hhi": 0.104333, "country_effective_number": 3.617, "route_effective_number": 8.6655, "top_route_share": 0.156}
