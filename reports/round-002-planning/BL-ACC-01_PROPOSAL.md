# BL-ACC-01: Proposed Acceptance Thresholds (for review, NOT final)

Status: **proposal only**.

- **ID.** `BL-ACC-01` is a Balance Lab-local identifier; the engine's open-parameter register is unchanged.
- **What it is.** These are **diagnostic criteria for an exploratory single-player strategy game**, not release requirements. Strategies may legitimately differ in return, risk, skill and difficulty, so the goal is not equal profitability.
- **Status of each item.** None is adopted. Every item is labelled either **diagnostic warning** (raises a flag for human review) or **proposed acceptance requirement** (a candidate pass/fail gate, still subject to owner approval after round-002).
- **A flag is not a change.** No flag authorizes a parameter or rule change by itself.
- **Source.** All baseline measurements come from round-001 (`experiments/round-001/`): exploratory seeds 1000–1199, engine 0.3.0, Agent Lab 0.1.0. The unlock-use figures come from the follow-up analysis in [UNLOCK_INVESTIGATION.md](UNLOCK_INVESTIGATION.md).
- **Changes since round-001 §14.** Three items are revised below after the deeper analysis:
  - .1 gains a lower bound;
  - .5 now counts trading logics, not agents;
  - .7 is now opportunity-relative instead of a fixed share.

**Common definitions.**

- *Non-baseline agents* are all agents except `passive`, `random` and `local`.
- *Paired ratio* is the median over shared engine seeds of NW(a) / NW(b), with a percentile-bootstrap 95% CI (1,000 deterministic resamples).
- *NW* is final net worth: cash + Day-60 cargo valuation + house + car + ship − debt.
- *Trading logic* is the Agent Lab planner configuration excluding the upgrade keys (`upgrade_policy`, `upgrade_payback`, `upgrade_reserve_fraction`).

## Summary

| ID | Name | Proposed threshold | Round-001 baseline | Type |
|---|---|---|---|---|
| BL-ACC-01.1 | Upgrade necessity | paired ratio upgrade / no-upgrade ≤ 3.0 (review band 2.0–3.5), and ≥ 1.5 | 4.80 (arbitrage logic) | Proposed acceptance requirement (after round-002 A1) |
| BL-ACC-01.2 | Upgrade timing | median first-upgrade day ≥ 3 (review 2–5) | Day 1 | Diagnostic warning |
| BL-ACC-01.3 | Leader margin | best / second median ≤ 1.5 | 1.28 | Diagnostic warning |
| BL-ACC-01.4 | Rank dominance | report only | 0.995 | Diagnostic (no threshold) |
| BL-ACC-01.5 | Viable trading logics | ≥ 4 distinct trading logics within 0.5 × best median, under the same upgrade policy | 3 agents (all upgraders) | Proposed acceptance requirement (after round-002 A1) |
| BL-ACC-01.6 | Commodity concentration | effective number ≥ 6 and largest share ≤ 30% | 8.57 / 23.2% | Proposed acceptance requirement |
| BL-ACC-01.7 | Unlock use relative to opportunity | warn if, for any unlock tier, the best non-baseline agent's use / opportunity ratio < 0.5 | tier 2: 0.66 (best agent; most 0.14–0.38); tier 3: 1.13; tier 4: ≥ 3 | Diagnostic warning |
| BL-ACC-01.8 | Early-profit share | median share of realized profit on Days 1–30 ≤ 0.6 | 0.52 | Diagnostic warning |
| BL-ACC-01.9 | Loss-rounding immunity | review if a sub-threshold strategy reaches ≥ 0.8 × arbitrage | 0.52 | Diagnostic warning |
| BL-ACC-01.10 | Insurance expected value | insured / uninsured paired ratio within 0.95–1.02 at baseline risk | 0.969 | Diagnostic warning |
| BL-ACC-01.11 | Day-60 valuation | held-value gain / NW ≤ 2% (best public-information variant) | 0.57% | Diagnostic warning |
| BL-ACC-01.12 | Severe setbacks | share of non-baseline runs below start cash ≤ 5%; also report the 10th-percentile Day-10 NW | 0.0; Day-10 p10 34–83 k | Diagnostic warning |
| BL-ACC-01.13 | Skill gap | deferred until a novice agent exists | 146 (with `local`) | Diagnostic (deferred) |

## Details

### BL-ACC-01.1 Upgrade necessity

| Field | Content |
|---|---|
| Metric and definition | For each trading logic L: the paired ratio NW(L with upgrade policy P) / NW(L with `upgrade_policy: never`), over shared seeds at the baseline configuration. P is the payback-1.0 benefit policy (`pb1`, the growth agent's rule). The indicator is the **median over trading logics** of these ratios, with the minimum and maximum logic reported. |
| Proposed threshold | Ratio ≤ 3.0 (review band 2.0–3.5) **and** ≥ 1.5. Upgrades should be strongly worthwhile but not the only way to stay near the leader, and should never become pointless. |
| Round-001 baseline | 4.80 [4.70, 4.93] for the arbitrage logic (`growth` vs `growth_noupgrade`). Growth's trading logic is effectively arbitrage's: with upgrades off, it plays the identical game in 525 of 540 OP-BAL-07 runs. Across 9 cash/price cells: 4.35–4.93. The upgrade wins on 100% of seeds. |
| Empirical justification | Upgrade vs no-upgrade is about 4.8×, and the gap between the upgrading and non-upgrading agent families is 4.2–6.1×, so the upgrade decision dominates every other strategic choice measured. A quarter of the current advantage (about 1.5×) is still a large, clearly rewarded decision. About 3× keeps it the most important lever while leaving non-upgrade or late-upgrade play within reach of 0.33×. |
| Agent limitations | Measured for one trading logic only; round-002 A1 extends it to five. The `benefit` heuristic estimates gain from its own realized margin per unit, not an optimal upgrade schedule. No delayed-upgrade agent exists (proposed A2). |
| Classification | **Proposed acceptance requirement**, to be confirmed only after A1 shows whether the ratio is logic-independent. |
| Possible unintended consequences | Optimizing only this ratio can be achieved by making upgrades weak or expensive, which removes a key progression feeling. The lower bound guards against that. It can also be met by strengthening no-upgrade play in ways that change other balance (for example, higher tier-1 capacity). Changing capacity also alters commodity mix and accident exposure, which are checked by .6/.7/.9. |

### BL-ACC-01.2 Upgrade timing

| Field | Content |
|---|---|
| Metric and definition | Median Day of the first ship upgrade, pooled over agents whose policy allows upgrades (round-001: growth, hybrid, aggressive; round-002: every non-`never` A1 arm), on shared seeds. |
| Proposed threshold | ≥ Day 3 (review 2–5). The current provisional value of 5 is retained in the registry as the stricter alternative. |
| Round-001 baseline | Day 1 for all three upgrade agents. Tier-2 price ×4 moves growth to Day 6–7; start cash 2,500 moves it by at most 1 day. |
| Empirical justification | Day 1 means the first decision of the game is effectively forced. Day 3 is reachable by price alone in the round-001 grid, so it is a realistic target; Day 5 would require a large price or capacity change. |
| Agent limitations | Agents upgrade as soon as their rule says it pays back and cash allows. Timing reflects affordability under that heuristic, not the optimal time. An early upgrade may be correct play; the concern is only that it is forced. |
| Classification | **Diagnostic warning.** Timing is a symptom; .1 is the substantive criterion. |
| Possible unintended consequences | Delaying upgrades through high prices or low starting cash makes the early game slower and harsher for new players. Day-1 upgrades are harmless if .1 is met. |

### BL-ACC-01.3 Leader margin

| Field | Content |
|---|---|
| Metric and definition | Ratio of the best to the second-best median NW among non-baseline agents (provisional registry indicator `best_to_second_median_ratio`). |
| Proposed threshold | ≤ 1.5 (keep provisional). |
| Round-001 baseline | 1.28 (hybrid 1.55 M / growth 1.21 M). OP-BAL-06: 1.7 (inventory optimizer vs arbitrage; that roster has no upgraders). |
| Empirical justification | Passes comfortably on the full roster. Hybrid is the designed composite "experienced" agent, and its lead over growth is modest compared with the upgrade effect. |
| Agent limitations | Depends entirely on which agents are in the roster; a composite agent will usually lead. |
| Classification | **Diagnostic warning.** |
| Possible unintended consequences | Can be met by adding a near-duplicate of the leader, or by weakening skill expression. Read it with .4 and .5, never alone. |

### BL-ACC-01.4 Rank dominance

| Field | Content |
|---|---|
| Metric and definition | Share of shared seeds on which the best agent ranks first; also the mean rank of every agent. |
| Proposed threshold | **Report only.** No pass/fail. |
| Round-001 baseline | 0.995 (hybrid first on 199 of 200 seeds). Family ordering is the same on almost every seed. |
| Empirical justification | A deterministic skill ordering is expected when one agent combines all components. Low between-seed dispersion (IQR/median 0.10–0.21) also means seeds rarely change outcomes, which bears on replay variety, a design question. |
| Agent limitations | All agents are fixed heuristics, so there is no adaptive or learning play. |
| Classification | **Diagnostic** (reporting only). |
| Possible unintended consequences | A threshold here would reward injecting randomness to make outcomes less predictable, which conflicts with a skill-based game. |

### BL-ACC-01.5 Viable trading logics

| Field | Content |
|---|---|
| Metric and definition | Number of **distinct trading logics** (not agents) whose median NW is ≥ 0.5 × the best median, **with all logics evaluated under the same upgrade policy** (A1 `pb1` arms). Also reported under `never`. |
| Proposed threshold | ≥ 4 of the 5 A1 logics (arbitrage, news, inventory optimizer, route optimizer, hybrid). |
| Round-001 baseline | 3 agents (hybrid, growth, aggressive): exactly the only three that upgrade. Not yet measurable per logic. |
| Empirical justification | Round-001's count measured the upgrade decision, not trading diversity. Among non-upgraders, inventory optimizer leads at 1.77× arbitrage, and the others are at 0.72–1.19× arbitrage. If that spread persists under equal upgrade policy, 4 of 5 logics would clear 0.5 × best. |
| Agent limitations | Only five planner logics; several share most components (arbitrage and news differ only in news weight). |
| Classification | **Proposed acceptance requirement**, measurable after A1. |
| Possible unintended consequences | Counting agents rather than logics is gameable by adding variants. Even counting logics, a threshold can push toward homogenizing returns, contrary to the intent that strategies differ. |

### BL-ACC-01.6 Commodity concentration

| Field | Content |
|---|---|
| Metric and definition | Over all non-baseline agents pooled: 1/HHI of buy volume by commodity (effective number), and the largest single commodity's share of buy volume. |
| Proposed threshold | Effective number ≥ 6 **and** largest share ≤ 30%. |
| Round-001 baseline | 8.57 and 23.2% (LNG). Next: AI accelerators 15.2%, crude oil 12.5%, EVs 10.6%. |
| Empirical justification | Moderate concentration is plausible: bulk goods with deep stock naturally carry volume. 30% leaves headroom over the observed 23% while flagging a single-commodity game. |
| Agent limitations | Pooled shares weight high-volume agents (upgraders) heavily. Allocation heuristics (relative versus absolute margin) shape the mix. |
| Classification | **Proposed acceptance requirement** (soft). |
| Possible unintended consequences | Tuning for an even mix would erase commodity identity: bulk versus scarce, cheap versus valuable. No usage quotas are implied. |

### BL-ACC-01.7 Unlock use relative to opportunity (revised)

| Field | Content |
|---|---|
| Metric and definition | For unlock tier t ∈ {2, 3, 4}, over Days ≥ unlock day of t (31, 41, 51) to 60:<br>*use* = share of the agent's buy volume spent on tier-t goods;<br>*opportunity* = share of the total single-trip opportunity value held by tier-t goods, where a trip buys all stock at the cheapest open market and sells at the dearest. Both come from round-001 seeds (opportunity from deterministic probe replays).<br>Indicator: use / opportunity, per agent. |
| Proposed threshold | Warn if, for any tier, the **best** non-baseline agent's ratio is < 0.5, meaning no strategy finds the new goods worth half their apparent opportunity. Agent-by-agent ratios are reported for interpretation, not judged. |
| Round-001 baseline | Opportunity shares: tier 2: 8.8%, tier 3: 13.9%, tier 4: 10.3%.<br>Use / opportunity:<br>• tier 2: 0.14–0.38, diversified 0.66;<br>• tier 3: 0.02–0.69, inventory optimizer 1.13;<br>• tier 4: 0.58–3.85.<br>(The fixed-share version in round-001 §14 was 3.1% / 5.6% / 19.3%.) |
| Empirical justification | A fixed share (round-001 proposed ≥ 10%) would be an arbitrary quota. Comparing use with available opportunity distinguishes "the goods are not worth it" from "the agents miss them". The investigation found tier-2/3 opportunity is concentrated in the late countries D–F, which agents under-visit. |
| Agent limitations | The opportunity measure is an upper-bound proxy: it ignores travel sequencing, capacity competition and cash. Agents know only prices they observed. |
| Classification | **Diagnostic warning.** |
| Possible unintended consequences | Boosting new goods to pass this (larger spreads or stock) can make the late game dominate (.8) or break commodity identity (.6). |

### BL-ACC-01.8 Early-profit share

| Field | Content |
|---|---|
| Metric and definition | Median over non-baseline agents of each agent's median share of realized trading profit earned on Days 1–30. |
| Proposed threshold | ≤ 0.6 (keep provisional). |
| Round-001 baseline | 0.52 (range 0.44 for growth to 0.55 for conservative). |
| Empirical justification | It passes. Compounding naturally shifts profit later, and a value above 0.6 would mean the late tiers add little. |
| Agent limitations | Realized profit excludes held cargo value and asset changes. |
| Classification | **Diagnostic warning.** |
| Possible unintended consequences | Driving it down too far rewards a late-game snowball, and early decisions would stop mattering. |

### BL-ACC-01.9 Loss-rounding immunity

| Field | Content |
|---|---|
| Metric and definition | Paired ratio NW(best strategy that keeps positions at or below the lossless threshold `ceil(1/loss_rate) − 1` units) / NW(arbitrage) at baseline accident parameters. |
| Proposed threshold | Review if ≥ 0.8 (that is, if the immunity starts paying for itself). |
| Round-001 baseline | 0.42–0.52 (`div_units3`, by cell); `div_units1` 0.19–0.23. |
| Empirical justification | The `floor()` immunity is real but costs more capacity than it saves. 0.8 would indicate a strategy close enough to mainstream play for the edge to matter. |
| Agent limitations | No agent combines a large core position with sub-threshold satellites, the most plausible use. |
| Classification | **Diagnostic warning.** The structural rule is retained. |
| Possible unintended consequences | None directly. Treating any immunity as a defect would push toward a structural change that is out of scope. |

### BL-ACC-01.10 Insurance expected value

| Field | Content |
|---|---|
| Metric and definition | Paired ratio NW(conservative, insured) / NW(conservative, uninsured: `insurance_risk_aversion: 0`) at baseline accident and premium parameters. |
| Proposed threshold | Within 0.95–1.02. |
| Round-001 baseline | 0.969 [0.965, 0.973]. It turns positive only at high risk (1.024 at accident p 0.15; 1.13 at 0.15 / loss 0.5). |
| Empirical justification | A mild negative expected value is normal for insurance bought to reduce variance. Below about 0.95 insurance becomes a trap; above about 1.02 it becomes mandatory. |
| Agent limitations | One trading logic only. The conservative agent's caps and margins differ from the high-volume agents that carry most accident exposure. Hybrid, a heavy insurer, wasn't ablated. |
| Classification | **Diagnostic warning.** The insurance structure is retained. |
| Possible unintended consequences | Tuning to exactly break-even makes the decision irrelevant; keeping the band allows a real trade-off. |

### BL-ACC-01.11 Day-60 valuation

| Field | Content |
|---|---|
| Metric and definition | Mean held-value gain (Day-60 scoring value minus purchase cost of cargo still held) / NW, for the best-performing public-information Day-60 variant. |
| Proposed threshold | ≤ 2%. |
| Round-001 baseline | 0.57% (`hyb_d60_buy5`); 0.42–0.44% for the arbitrage buy variants. Holding is worse than liquidating (−1.6%). |
| Empirical justification | It is far below any level where final valuation would dominate trading. 2% leaves margin but would catch a large future change. |
| Agent limitations | **No oracle agent.** A player who knows the exact scoring mean is unmeasured, so this criterion is validated only for public-information play. |
| Classification | **Diagnostic warning.** The valuation rule is retained. |
| Possible unintended consequences | Tightening the rule to suppress even small final-day gains would penalize legitimate end-game planning. |

### BL-ACC-01.12 Severe setbacks

| Field | Content |
|---|---|
| Metric and definition | Share of non-baseline runs ending below starting cash. Also the 10th-percentile NW at Day 10, per agent, as an early-difficulty indicator. |
| Proposed threshold | ≤ 5% (keep provisional). Day-10 p10 is reported, with no threshold. |
| Round-001 baseline | 0.0 (0 of 2,200 runs). Day-10 p10 ranges from 34 k (diversified) to 83 k (aggressive), against 5 k starting cash. The lowest non-baseline 5th-percentile final NW is 155 k. |
| Empirical justification | The current game never fails for competent heuristics. That is a **difficulty** observation, not a balance failure. |
| Agent limitations | The agents avoid all distress-prone behavior. There is no novice agent that makes plausible mistakes. |
| Classification | **Diagnostic warning.** |
| Possible unintended consequences | Adding risk only to produce setbacks would degrade play. Difficulty should be judged with human testing, not this number. |

### BL-ACC-01.13 Skill gap

| Field | Content |
|---|---|
| Metric and definition | Median NW of the designated experienced agent (`hybrid`) / median NW of the designated inexperienced agent. |
| Proposed threshold | **Deferred.** The provisional range is [3, 100]. |
| Round-001 baseline | 146 (with `local`, which only trades in its starting country). |
| Empirical justification | `local` is not a credible novice proxy, so the ratio is uninformative. |
| Agent limitations | A "novice" agent (plausible mistakes: late selling, over-diversifying, occasional bad trades) is needed. That is an Agent Lab addition and is not proposed for round-002. |
| Classification | **Diagnostic** (deferred). |
| Possible unintended consequences | Tuning toward a bad proxy would misdirect the economy. |
