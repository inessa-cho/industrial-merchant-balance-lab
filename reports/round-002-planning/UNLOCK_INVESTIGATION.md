# Newly Unlocked Commodities: Utilization versus Opportunity (round-001 follow-up)

Analysis of existing round-001 evidence only. No new experiment was run, and no Flip-2 jobs were submitted.

**Method.** `scripts/analysis/unlock_investigation.py`, output in [unlock_investigation.json](unlock_investigation.json).

- **Agent outcomes.** Per-commodity buys, volume and profit come from the round-001 baseline store: 14 agents × 200 seeds (1000–1199).
- **Market opportunity.** Round-001 stored only aggregate probe metrics, so the 200 round-001 baseline economy-probe games were **replayed deterministically** on the Mac to recover per-commodity, per-day prices and generated stock.
  - Prices do not depend on player actions, so these are exactly the markets every round-001 agent faced.
  - The replay uses the privileged `DiagnosticAccess` on the harness side only.
- **Timing.** Per-day buy timing comes from deterministic replays of 40 seeds × 8 agents (320 games). Every replay reproduced the stored net worth exactly (0 mismatches).

**Unlock schedule (structural, unchanged).**

| Tier | Days | Goods | Country that unlocks |
|---|---|---|---|
| 2 | 31 | lithium, tungsten/antimony, rare-earth magnets | D (Dalmora) |
| 3 | 41 | nickel, wind turbines, coal | E (Estovia) |
| 4 | 51 | humanoid robots, chipmaking equipment, power transformers, construction machinery | F (Feronica) |

Countries A, B and C also open markets for most new goods at their tier. Travel is uniform: one move to any active country, no cost beyond the insurance premium.

## 1. Utilization relative to availability

| Commodity | Tier | Days available | Open markets (mean) | Countries | Stock per market (mean) | Buy-volume share (all agents) | Share per available day ¹ | Realized profit per unit bought |
|---|---|---|---|---|---|---|---|---|
| *tier-1 reference: crude oil* | 1 | 60 | 4.0 | ABCDEF | 170 | 12.5% | 12.5% | 39.5 |
| *tier-1 reference: LNG* | 1 | 60 | 3.5 | ABCEF | 99 | 23.2% | 23.2% | 61.4 |
| *tier-1 reference: steel* | 1 | 60 | 4.0 | ABCDEF | 204 | 3.4% | 3.4% | 25.7 |
| lithium | 2 | 30 | 4.0 | ABCD | 63 | 0.45% | 0.90% | 38.7 |
| rare-earth magnets | 2 | 30 | 4.3 | ABCDF | 43 | 0.51% | 1.02% | 41.8 |
| tungsten/antimony | 2 | 30 | 4.3 | ABCDF | 39 | 0.22% | 0.44% | 25.7 |
| coal | 3 | 20 | 5.5 | ABCDEF | 177 | 0.42% | 1.27% | 28.8 |
| nickel | 3 | 20 | 3.5 | ABEF | 62 | 0.22% | 0.66% | 53.5 |
| wind turbines | 3 | 20 | 4.5 | ABCEF | 11.5 | 1.17% | 3.52% | 126.5 |
| power transformers | 4 | 10 | 4.0 | BCEF | 13.5 | 1.50% | 8.97% | 202.0 |
| chipmaking equipment | 4 | 10 | 4.0 | ABCF | 7.3 | 1.24% | 7.46% | 198.7 |
| construction machinery | 4 | 10 | 5.0 | BCDEF | 18.8 | 0.31% | 1.86% | 76.7 |
| humanoid robots | 4 | 10 | 3.0 | BCF | 20.0 | 0.14% | 0.86% | 42.1 |

¹ Share divided by (days available / 60). The tier-1 average is 6.3% per commodity.

- **Tier 2 is clearly under-used:** 0.4–1.0% per available day, against a 6.3% tier-1 average.
- **Tier 3 is under-used except for wind turbines:** 0.7–1.3% per available day, against 3.5% for wind turbines.
- **Tier 4 is reported separately:** power transformers and chipmaking equipment are used at above the tier-1 average per available day (7.5–9.0%). Construction machinery and humanoid robots are low (0.9–1.9%).

## 2. Inventory, price dispersion and per-slot profit

A *trip value* is (dearest − cheapest local price that day) × stock at the cheapest market: the profit of one buy-all-and-carry. "Core" means countries A, B and C, which receive about 89% of all visits.

| Commodity | Tier | Base price | Relative spread, Days 31–60 (all open / core A–C) | Trip value, Days 31–60 (all open / core A–C) | Best pair involves D, E or F |
|---|---|---|---|---|---|
| crude oil | 1 | 88 | 46% / 46% | 14.5 k / 14.5 k | 11% |
| LNG | 1 | 120 | 56% / 52% | 13.1 k / 12.4 k | 44% |
| steel | 1 | 75 | 49% / 48% | 12.5 k / 12.3 k | 18% |
| copper | 1 | 115 | 43% / 30% | 7.6 k / 5.8 k | 95% |
| lithium | 2 | 150 | 46% / **25%** | 4.6 k / **2.1 k** | **100%** |
| rare-earth magnets | 2 | 85 | 56% / 39% | 3.7 k / 2.2 k | 99% |
| tungsten/antimony | 2 | 58 | 60% / 41% | 2.0 k / 1.2 k | 100% |
| coal | 3 | 110 | 43% / 32% | 8.9 k / 7.1 k | 94% |
| nickel | 3 | 160 | 45% / **18%** | 6.0 k / **2.2 k** | **100%** |
| wind turbines | 3 | 380 | 40% / 30% | 2.9 k / 1.8 k | 91% |
| power transformers | 4 | 400 | 54% / 36% | 5.5 k / 3.1 k | 100% |
| chipmaking equipment | 4 | 520 | 64% / 28% | 4.3 k / 1.4 k | 100% |
| construction machinery | 4 | 230 | 44% / **9%** | 3.1 k / **0.5 k** | 100% |
| humanoid robots | 4 | 120 | 48% / 31% | 1.3 k / 0.7 k | 100% |

**Findings.**

1. **The opportunity sits in the late countries.**
   - The new goods' cheap sources are the producer markets in D/E (base K 0.78–0.84). Their best spreads need D, E or F on 91–100% of days.
   - Within A–C, spreads roughly halve: lithium 46% → 25%, nickel 45% → 18%, construction machinery 44% → 9%.
2. **Per-trip value is limited.**
   - Tier-2/3 goods' trip values (2–9 k) are below the tier-1 bulk goods (12.5–14.5 k), even counting D–F.
   - With a tier-4 ship (320 units), capacity is filled first by bulk goods with deep stock (crude 170, steel 204 per market).
   - The new goods are therefore rational second-rank fillers. Their low share is partly correct play.
3. **Tier-4 goods are scarce but valuable.**
   - They carry the highest absolute spread per unit (chipmaking 265, transformers 242 credits), but stock is only 7–20 per market.
   - Capacity-bound agents that rank by credits per slot take them first, which explains their above-average use.

## 3. Agent behavior: use versus opportunity

For tier t: *use* is the share of the agent's buy volume on tier-t goods over Days ≥ unlock day of t; *opportunity* is the tier-t share of total trip value over the same days (8.8% / 13.9% / 10.3%). The table gives use / opportunity, where 1.0 means proportional. It also gives the share of moves to each new country after it unlocks (an even spread over five destinations would be about 20%).

| Agent (allocation) | Tier 2 | Tier 3 | Tier 4 | Visits to D after Day 31 | E after Day 41 | F after Day 51 |
|---|---|---|---|---|---|---|
| arbitrage (relative margin) | 0.18 | 0.04 | 2.33 | 9.9% | 8.7% | 14.4% |
| news (relative margin) | 0.19 | 0.02 | 2.30 | 10.0% | 8.6% | 13.8% |
| growth (relative margin, upgrades) | 0.14 | 0.28 | 0.90 | 9.0% | 8.3% | 12.5% |
| aggressive (top-1, upgrades) | 0.19 | 0.09 | 0.58 | 9.7% | 8.5% | 14.9% |
| route optimizer (3-move plans) | 0.38 | 0.21 | 3.32 | 5.3% | 6.5% | 20.9% |
| inventory optimizer (credits per slot) | 0.19 | **1.13** | 3.85 | 13.4% | 12.4% | 10.7% |
| diversified (position caps) | **0.66** | 0.69 | 2.89 | 10.1% | 9.0% | 11.3% |
| hybrid (route + credits per slot, upgrades) | 0.35 | 0.57 | 1.79 | 12.0% | 9.5% | 12.2% |

- **Agent limitations explain part of the gap.**
  - Every agent visits D and E at half or less of an even spread, although travel costs the same.
  - Agents rely on their own dated observations. A country they have never visited has no prices in memory and is reached only through the small exploration bonus (`explore_bonus_fraction` 0.01, `explore_age_days` 4).
  - Relative-margin allocators almost ignore tier-3 goods (0.02–0.04), whose core-country relative spreads are low. The credits-per-slot allocator uses them in proportion (1.13).
  - Tier-2 goods are under-used by every logic. The best is diversified (0.66), which buys them only because its position caps force it to spread.
- **The economy explains the rest.**
  - Because the opportunity is placed in D–F, using new goods well requires a route change.
  - Their stock per market is modest compared with tier-1 bulk goods.
  - Within the core, tier-2 spreads are 25–41%, against 46–52% for the top tier-1 bulk goods.
  - Under the current content, even a perfect agent would rank most tier-2/3 goods behind crude, LNG and steel for capacity.
- **Tier 4 is not under-used.** High per-unit value and Day-51 availability make it attractive to capacity-bound agents: use 0.6–3.9× opportunity.

## 4. Implications (no quotas; proposals only)

- **Agent-side test** (configuration only, no Agent Lab change): stronger exploration variants of the same logics (round-002 **D1**). If new-good use and D–F visits rise without loss of NW, part of the gap is an agent artifact.
- **Economy-side tests** (experiment-local runtime `content_overrides`, which require explicit approval; the content dataset is not modified), in round-002 **D2**:
  - double the market stock of tier-2/3 goods;
  - move the core exporter hub B to producer price level (K 0.80) for tier-2/3 goods, so that core-country spreads become comparable with tier-1 bulk goods.
- **No change to unlock timing, commodity data or the structural rules is proposed.**
