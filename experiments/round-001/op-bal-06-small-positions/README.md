# op-bal-06-small-positions

- Previous round: none
- Hypothesis: Do many sub-threshold positions avoid accident losses? Concentrated vs capped positions under higher accident risk, matched seeds.
- Rationale: 
- Decision: none (evidence only; human review required)

# op-bal-06-small-positions (v1, interaction)

**Question:** Do many sub-threshold positions avoid accident losses? Concentrated vs capped positions under higher accident risk, matched seeds.

- OP-BAL-06 (register text): Small-position accident losses. The loss is `floor(quantity × loss_rate)` per commodity, so a position below `1 / loss_rate` units (4 at the 25% baseline) loses nothing. Spreading cargo across many small positions may reduce or eliminate accident losses. Measure whether this becomes a dominant or exploitable strategy. The loss algorithm stays unchanged in this phase (OP-INS-03 resolved).
- OP-INS-02 (register text): Accident probability per move
- OP-INS-03 (register text): Loss rate when an accident occurs (the deterministic per-commodity floor model is resolved)

Plan `p-070e3c58fb7dd8684fdf2f8d`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `7cad647bf13bce71c1a95f092fbfa49f38a55bea`. Seeds: 1000..1059 (60). Runs: {"planned": 0, "running": 0, "completed": 1920, "incomplete": 0, "failed": 0, "error": 0, "total": 1920}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 4 | 1.7422 | None | 8.2723 | 0.0 | yes |
| insurance.accident_p=0.04,insurance.loss_rate=0.5 | `{"insurance.accident_p": 0.04, "insurance.loss_rate": 0.5}` | 4 | 1.7291 | None | 8.3018 | 0.0 | yes |
| insurance.accident_p=0.15,insurance.loss_rate=0.25 | `{"insurance.accident_p": 0.15, "insurance.loss_rate": 0.25}` | 4 | 1.6928 | None | 8.2568 | 0.0 | yes |
| insurance.accident_p=0.15,insurance.loss_rate=0.5 | `{"insurance.accident_p": 0.15, "insurance.loss_rate": 0.5}` | 4 | 1.5162 | None | 8.355 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage | 60/60 | 256,696 | 259,520 (250,863..268,842) | 203,139 | 335,248 | - | {"1": 60} | 5,544 | 0.0 |
| cons_uninsured | 60/60 | 238,467 | 239,368 (232,472..246,036) | 200,693 | 282,467 | - | {"1": 60} | 6,244 | 0.0 |
| conservative | 60/60 | 231,873 | 232,437 (226,023..238,747) | 196,411 | 276,239 | - | {"1": 60} | 6,104 | 0.0 |
| div_frac20 | 60/60 | 182,580 | 182,542 (177,685..187,193) | 151,376 | 215,044 | - | {"1": 60} | 7,673 | 0.0 |
| div_units1 | 60/60 | 47,973 | 48,326 (47,568..49,086) | 43,928 | 53,219 | - | {"1": 60} | 0 | 0.0 |
| div_units3 | 60/60 | 122,937 | 123,286 (121,402..125,295) | 111,884 | 137,614 | - | {"1": 60} | 0 | 0.0 |
| inventory_optimizer | 60/60 | 447,220 | 453,259 (441,469..464,832) | 389,025 | 540,264 | - | {"1": 60} | 14,794 | 0.0 |
- div_units3 − arbitrage: median -135,823, mean CI [-145590.6867, -127627.0217], 0-60, p=0.0
- div_units1 − arbitrage: median -208,430, mean CI [-220617.2567, -203002.0967], 0-60, p=0.0
- conservative − cons_uninsured: median -7,407, mean CI [-8098.3483, -5685.0183], 6-54, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9093, "2": 0.0156, "3": 0.0287, "4": 0.0464}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9521, "2": 0.0479}, "3": {"1": 0.8632, "2": 0.03, "3": 0.1068}, "4": {"1": 0.5693, "2": 0.0296, "3": 0.0929, "4": 0.3083}}, "commodity_effective_number": 8.2723, "commodity_hhi": 0.120885, "country_effective_number": 3.6402, "route_effective_number": 8.7332, "top_route_share": 0.1695}

## insurance.accident_p=0.04,insurance.loss_rate=0.5

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage | 60/60 | 249,637 | 252,378 (243,511..261,197) | 199,344 | 322,513 | - | {"1": 60} | 11,336 | 0.0 |
| cons_uninsured | 60/60 | 230,224 | 232,577 (225,510..239,012) | 191,754 | 279,293 | - | {"1": 60} | 12,460 | 0.0 |
| conservative | 60/60 | 229,886 | 229,774 (223,441..235,701) | 193,677 | 274,494 | - | {"1": 60} | 12,399 | 0.0 |
| div_frac20 | 60/60 | 171,444 | 173,073 (168,287..178,304) | 137,501 | 204,134 | - | {"1": 60} | 15,768 | 0.0 |
| div_units1 | 60/60 | 47,973 | 48,326 (47,594..49,127) | 43,928 | 53,219 | - | {"1": 60} | 0 | 0.0 |
| div_units3 | 60/60 | 111,546 | 112,867 (110,206..115,384) | 97,689 | 127,907 | - | {"1": 60} | 8,727 | 0.0 |
| inventory_optimizer | 60/60 | 431,658 | 435,247 (423,281..447,167) | 368,719 | 516,652 | - | {"1": 60} | 30,920 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage -7,525 (4-56, p=0.0); cons_uninsured -6,927 (9-51, p=0.0); conservative -2,737 (11-49, p=1e-06); div_frac20 -9,014 (3-57, p=0.0); div_units1 0 (0-0, p=None); div_units3 -10,306 (1-59, p=0.0); inventory_optimizer -16,258 (2-58, p=0.0)
- div_units3 − arbitrage: median -138,270, mean CI [-148294.9767, -130606.6833], 0-60, p=0.0
- div_units1 − arbitrage: median -201,323, mean CI [-213188.555, -195038.25], 0-60, p=0.0
- conservative − cons_uninsured: median -3,751, mean CI [-3987.7683, -1503.7], 14-46, p=4.2e-05

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9073, "2": 0.016, "3": 0.0291, "4": 0.0476}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9515, "2": 0.0485}, "3": {"1": 0.8612, "2": 0.0317, "3": 0.1071}, "4": {"1": 0.5655, "2": 0.0302, "3": 0.0945, "4": 0.3098}}, "commodity_effective_number": 8.3018, "commodity_hhi": 0.120456, "country_effective_number": 3.6418, "route_effective_number": 8.7532, "top_route_share": 0.1681}

## insurance.accident_p=0.15,insurance.loss_rate=0.25

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage | 60/60 | 234,902 | 238,952 (231,275..246,418) | 182,737 | 300,645 | - | {"1": 60} | 21,593 | 0.0 |
| cons_uninsured | 60/60 | 219,375 | 217,710 (212,045..224,114) | 184,749 | 258,584 | - | {"1": 60} | 23,531 | 0.0 |
| conservative | 60/60 | 224,856 | 223,594 (217,517..229,469) | 187,356 | 263,521 | - | {"1": 60} | 23,402 | 0.0 |
| div_frac20 | 60/60 | 158,053 | 160,074 (155,106..164,776) | 130,033 | 188,707 | - | {"1": 60} | 28,000 | 0.0 |
| div_units1 | 60/60 | 47,973 | 48,326 (47,589..49,039) | 43,928 | 53,219 | - | {"1": 60} | 0 | 0.0 |
| div_units3 | 60/60 | 122,937 | 123,286 (121,147..125,330) | 111,884 | 137,614 | - | {"1": 60} | 0 | 0.0 |
| inventory_optimizer | 60/60 | 397,640 | 406,774 (395,070..419,194) | 345,996 | 501,970 | - | {"1": 60} | 54,716 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage -19,466 (1-59, p=0.0); cons_uninsured -23,087 (2-58, p=0.0); conservative -9,594 (9-51, p=0.0); div_frac20 -22,526 (0-60, p=0.0); div_units1 0 (0-0, p=None); div_units3 0 (0-0, p=None); inventory_optimizer -45,896 (1-59, p=0.0)
- div_units3 − arbitrage: median -113,668, mean CI [-124073.47, -108510.435], 0-60, p=0.0
- div_units1 − arbitrage: median -186,364, mean CI [-198561.0883, -182681.5933], 0-60, p=0.0
- conservative − cons_uninsured: median 5,194, mean CI [4440.83, 7487.2467], 54-6, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9068, "2": 0.0161, "3": 0.0284, "4": 0.0488}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9496, "2": 0.0504}, "3": {"1": 0.8653, "2": 0.0316, "3": 0.1031}, "4": {"1": 0.5544, "2": 0.0298, "3": 0.094, "4": 0.3219}}, "commodity_effective_number": 8.2568, "commodity_hhi": 0.121113, "country_effective_number": 3.639, "route_effective_number": 8.7536, "top_route_share": 0.1658}

## insurance.accident_p=0.15,insurance.loss_rate=0.5

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage | 60/60 | 207,479 | 208,232 (200,658..216,351) | 156,423 | 254,307 | - | {"1": 60} | 42,964 | 0.0 |
| cons_uninsured | 60/60 | 185,824 | 187,654 (181,861..193,892) | 154,076 | 237,177 | - | {"1": 60} | 48,456 | 0.0 |
| conservative | 60/60 | 211,837 | 212,724 (206,759..218,668) | 179,674 | 251,047 | - | {"1": 60} | 48,422 | 0.0 |
| div_frac20 | 60/60 | 130,778 | 129,395 (123,862..135,082) | 93,128 | 164,765 | - | {"1": 60} | 57,930 | 0.0 |
| div_units1 | 60/60 | 47,973 | 48,326 (47,578..49,118) | 43,928 | 53,219 | - | {"1": 60} | 0 | 0.0 |
| div_units3 | 60/60 | 89,962 | 89,268 (86,554..91,766) | 74,738 | 105,023 | - | {"1": 60} | 31,406 | 0.0 |
| inventory_optimizer | 60/60 | 321,192 | 331,125 (318,230..345,555) | 254,582 | 425,714 | - | {"1": 60} | 114,464 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage -49,162 (0-60, p=0.0); cons_uninsured -51,270 (1-59, p=0.0); conservative -19,901 (1-59, p=0.0); div_frac20 -53,627 (0-60, p=0.0); div_units1 0 (0-0, p=None); div_units3 -33,920 (0-60, p=0.0); inventory_optimizer -118,682 (0-60, p=0.0)
- div_units3 − arbitrage: median -119,954, mean CI [-125163.055, -112053.625], 0-60, p=0.0
- div_units1 − arbitrage: median -160,198, mean CI [-167044.7283, -152724.2517], 0-60, p=0.0
- conservative − cons_uninsured: median 23,347, mean CI [22788.4683, 27420.305], 60-0, p=0.0

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009261, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.41454, "2": 0.453525, "3": 0.453436, "4": 0.471868}, "country_price_dispersion_cv": 0.146268, "inventory_ratio": 0.999507, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 60, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9035, "2": 0.0171, "3": 0.0296, "4": 0.0498}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9493, "2": 0.0507}, "3": {"1": 0.86, "2": 0.035, "3": 0.105}, "4": {"1": 0.5555, "2": 0.0318, "3": 0.0964, "4": 0.3162}}, "commodity_effective_number": 8.355, "commodity_hhi": 0.119689, "country_effective_number": 3.6246, "route_effective_number": 8.6773, "top_route_share": 0.1621}
