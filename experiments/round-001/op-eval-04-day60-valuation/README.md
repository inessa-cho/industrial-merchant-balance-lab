# op-eval-04-day60-valuation

- Previous round: none
- Hypothesis: Does buying below the cross-country Day 60 mean and holding give excessive guaranteed gains? Same strategy with Day-60 policies varied.
- Rationale: 
- Decision: none (evidence only; human review required)

# op-eval-04-day60-valuation (v1, ablation)

**Question:** Does buying below the cross-country Day 60 mean and holding give excessive guaranteed gains? Same strategy with Day-60 policies varied.

- OP-BAL-05 (register text): Day 60 cargo valuation gap. Tracked as **OP-EVAL-04**; listed here so all content-dataset balance questions are in one place.
- OP-EVAL-04 (register text): Day-60 buy-and-hold gap: cargo bought below the cross-country mean on Day 60 is valued at the mean. The valuation formula (OP-EVAL-01) stays unchanged; Balance Lab measures the magnitude and proposes a change only if it materially damages balance.

Plan `p-d907d8dcfe0d67c57b8f4eb2`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `7cad647bf13bce71c1a95f092fbfa49f38a55bea`. Seeds: 1000..1099 (100). Runs: {"planned": 0, "running": 0, "completed": 800, "incomplete": 0, "failed": 0, "error": 0, "total": 800}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 2 | 1.0007 | 1.0 | 8.8264 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arb_d60_buy15 | 100/100 | 256,283 | 259,821 (252,903..266,552) | 206,479 | 329,614 | - | {"1": 100} | 5,704 | 0.0 |
| arb_d60_buy5 | 100/100 | 256,594 | 259,837 (252,865..266,983) | 206,479 | 329,614 | - | {"1": 100} | 5,708 | 0.0 |
| arb_d60_hold | 100/100 | 250,456 | 254,111 (247,426..260,854) | 202,347 | 326,926 | - | {"1": 100} | 5,665 | 0.0 |
| arb_d60_sellall | 100/100 | 254,200 | 259,063 (252,564..266,401) | 205,967 | 328,378 | - | {"1": 100} | 5,687 | 0.0 |
| arbitrage | 100/100 | 254,186 | 259,229 (252,045..266,061) | 205,923 | 328,667 | - | {"1": 100} | 5,700 | 0.0 |
| hyb_d60_buy5 | 100/100 | 1,548,031 | 1,554,828 (1,534,039..1,575,235) | 1,392,264 | 1,712,815 | 1.0 | {"4": 100} | 74,947 | 0.0 |
| hybrid | 100/100 | 1,546,956 | 1,550,245 (1,529,099..1,570,258) | 1,384,392 | 1,712,352 | 1.0 | {"4": 100} | 75,190 | 0.0 |
- arb_d60_buy5 − arbitrage: median 831, mean CI [171.96, 1031.87], 80-20, p=0.0
- arb_d60_buy15 − arbitrage: median 831, mean CI [71.977, 1021.261], 80-20, p=0.0
- arb_d60_hold − arb_d60_sellall: median -4,007, mean CI [-5545.422, -4329.787], 0-100, p=0.0
- hyb_d60_buy5 − hybrid: median 4,100, mean CI [2632.499, 6309.203], 73-27, p=5e-06

Economy probe: {"abs_direct_effect": 0.066625, "abs_residual_daily_move": 0.009251, "abs_supply_chain_effect": 0.006733, "best_spread_by_tier": {"1": 0.413472, "2": 0.451666, "3": 0.452238, "4": 0.47174}, "country_price_dispersion_cv": 0.146009, "inventory_ratio": 0.999721, "lower_bound_saturation": 0.0, "news_reader": {"detection_rate": 0.375, "direction_accuracy_when_detected": 0.7222, "spurious_per_episode": 1.833333}, "probes": 100, "upper_bound_saturation": 0.0, "zero_inventory_share": 0.0}

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9274, "2": 0.0143, "3": 0.0234, "4": 0.035}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9616, "2": 0.0384}, "3": {"1": 0.9041, "2": 0.0252, "3": 0.0707}, "4": {"1": 0.724, "2": 0.0197, "3": 0.0648, "4": 0.1915}}, "commodity_effective_number": 8.8264, "commodity_hhi": 0.113297, "country_effective_number": 3.4876, "route_effective_number": 7.0767, "top_route_share": 0.2585}
