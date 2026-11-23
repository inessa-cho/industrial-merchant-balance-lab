# r002-c1b-capacity-wc

- Previous round: round-001
- Hypothesis: Working-capital upgrade arms on the shortlisted capacity curves at baseline prices (complements B1, which lacks these arms).
- Rationale: 
- Decision: none (evidence only; human review required)

# r002-c1b-capacity-wc (v1, ablation)

**Question:** Working-capital upgrade arms on the shortlisted capacity curves at baseline prices (complements B1, which lacks these arms).

- OP-SHIP-01 (register text): Tier count and cargo capacity per tier
- OP-BAL-07 (register text): Ship upgrade credit and capital compounding. After the OP-SHIP-05 credit rule (engine 0.2.0), the reference seed-0 scripted game rose from 24,201 to 515,866 final net worth; the first divergence was the Day 5 upgrade credit (2,952). This is not necessarily a defect, and one seed is not evidence of imbalance. Investigate early upgrade timing, capital accumulation and reinvestment, growth in trading volume, whether early upgrades create dominant strategies, the net worth distribution across many seeds, and sensitivity to ship prices, capacities and starting capital. The rule and its numbers stay unchanged in this phase.

Plan `p-2cc5258fc88b6a6755629d60`. Engine `6cecf127da334d58f899dff865d5860c98337513` 0.3.0, Agent Lab `55dc337d7c9519cc33bf4ce57a581a681e560e38` 0.1.0, Balance Lab 0.1.0 `c0ea0f492d63e3820abc57c5647088351356b280`. Seeds: 2000..2099 (100). Runs: {"planned": 0, "running": 0, "completed": 900, "incomplete": 0, "failed": 0, "error": 0, "total": 900}.

Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.

## Parameter sets

| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |
|---|---|---|---|---|---|---|---|
| baseline | `{}` | 3 | 1.0395 | None | 9.5335 | 0.0 | yes |
| linear | `{"ship.t1.capacity": 40, "ship.t2.capacity": 80, "ship.t3.capacity": 120, "ship.t4.capacity": 160}` | 3 | 1.0029 | None | 8.1936 | 0.0 | yes |
| moderate | `{"ship.t1.capacity": 40, "ship.t2.capacity": 70, "ship.t3.capacity": 120, "ship.t4.capacity": 200}` | 3 | 1.0266 | None | 8.5875 | 0.0 | yes |

## baseline

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__wc | 100/100 | 1,229,520 | 1,248,271 (1,230,594..1,266,875) | 1,121,284 | 1,425,144 | 2.0 | {"4": 100} | 33,108 | 0.0 |
| hybrid__wc | 100/100 | 1,594,775 | 1,599,367 (1,578,209..1,622,004) | 1,420,467 | 1,783,389 | 1.0 | {"4": 100} | 69,121 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,657,699 | 1,658,174 (1,630,109..1,683,295) | 1,402,697 | 1,876,185 | 2.0 | {"4": 100} | 71,381 | 0.0 |

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9361, "2": 0.0113, "3": 0.0238, "4": 0.0289}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.97, "2": 0.03}, "3": {"1": 0.9179, "2": 0.0173, "3": 0.0648}, "4": {"1": 0.7441, "2": 0.0172, "3": 0.0739, "4": 0.1648}}, "commodity_effective_number": 9.5335, "commodity_hhi": 0.104893, "country_effective_number": 3.6096, "route_effective_number": 8.4635, "top_route_share": 0.1866}

## linear

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__wc | 100/100 | 749,312 | 743,780 (729,826..756,480) | 641,694 | 850,338 | 2.0 | {"3": 1, "4": 99} | 17,645 | 0.0 |
| hybrid__wc | 100/100 | 1,061,891 | 1,054,109 (1,036,731..1,072,689) | 913,603 | 1,195,955 | 1.0 | {"4": 100} | 43,194 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,064,974 | 1,069,709 (1,052,122..1,087,201) | 920,498 | 1,223,708 | 2.0 | {"4": 100} | 42,586 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage__wc -500,778 (0-100, p=0.0); hybrid__wc -540,812 (0-100, p=0.0); inventory_optimizer__wc -587,599 (0-100, p=0.0)

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9219, "2": 0.0075, "3": 0.0291, "4": 0.0415}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9783, "2": 0.0217}, "3": {"1": 0.9037, "2": 0.011, "3": 0.0853}, "4": {"1": 0.66, "2": 0.012, "3": 0.0897, "4": 0.2383}}, "commodity_effective_number": 8.1936, "commodity_hhi": 0.122046, "country_effective_number": 3.6046, "route_effective_number": 8.5077, "top_route_share": 0.1746}

## moderate

| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |
|---|---|---|---|---|---|---|---|---|---|
| arbitrage__wc | 100/100 | 882,178 | 884,418 (869,238..899,729) | 769,111 | 1,010,448 | 2.0 | {"4": 100} | 21,012 | 0.0 |
| hybrid__wc | 100/100 | 1,192,721 | 1,200,853 (1,180,019..1,222,620) | 1,023,539 | 1,369,299 | 1.0 | {"4": 100} | 50,017 | 0.0 |
| inventory_optimizer__wc | 100/100 | 1,224,397 | 1,230,101 (1,207,442..1,251,349) | 1,040,612 | 1,392,792 | 2.0 | {"4": 100} | 50,655 | 0.0 |

Paired vs baseline (same engine and agent seeds): arbitrage__wc -366,154 (0-100, p=0.0); hybrid__wc -382,390 (0-100, p=0.0); inventory_optimizer__wc -428,193 (0-100, p=0.0)

Diversity: {"buy_volume_share_by_unlock_tier": {"1": 0.9264, "2": 0.0087, "3": 0.0273, "4": 0.0376}, "buy_volume_share_by_unlock_tier_in_game_tier": {"1": {"1": 1.0}, "2": {"1": 0.9759, "2": 0.0241}, "3": {"1": 0.9086, "2": 0.0138, "3": 0.0776}, "4": {"1": 0.6892, "2": 0.0129, "3": 0.0841, "4": 0.2138}}, "commodity_effective_number": 8.5875, "commodity_hhi": 0.116448, "country_effective_number": 3.6072, "route_effective_number": 8.5038, "top_route_share": 0.1783}
