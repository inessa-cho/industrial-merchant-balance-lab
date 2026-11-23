#!/usr/bin/env python3
"""Generate the PROPOSED round-002 experiment specs (drafts for owner review; not approved, not in specs/).

    python3 reports/round-002-planning/specs/make_specs.py

Every spec uses exploratory seeds 2000-2099 (offset 1000), disjoint from round-001's 1000-1199 so that
round-002 does not tune on the seeds round-001 conclusions came from, while all arms inside round-002 share
seeds (paired comparisons and cross-experiment consistency checks). Pins are unchanged, except A2, which
needs the proposed Agent Lab change and therefore a new Agent Lab pin before it can run.
"""
import json
from pathlib import Path

OUT = Path(__file__).parent
DEPS = {"engine_commit": "6cecf127da334d58f899dff865d5860c98337513", "agent_lab_commit": "55dc337d7c9519cc33bf4ce57a581a681e560e38"}
SEEDS = {"set": "exploratory", "count": 100, "offset": 1000}

POLICIES = {   # upgrade policy only; every other config key stays the logic's own default
    "never": {"upgrade_policy": "never"},
    "eager": {"upgrade_policy": "eager", "upgrade_reserve_fraction": 0.2},
    "pb1": {"upgrade_policy": "benefit", "upgrade_payback": 1.0, "upgrade_reserve_fraction": 0.2},
    "pb3": {"upgrade_policy": "benefit", "upgrade_payback": 3.0, "upgrade_reserve_fraction": 0.2},
    "wc": {"upgrade_policy": "benefit", "upgrade_payback": 1.0, "upgrade_reserve_fraction": 1.0},
}
LOGICS = ["arbitrage", "news", "inventory_optimizer", "route_optimizer", "hybrid"]


def agent(logic, pol, extra=None):
    return {"name": logic, "label": f"{logic}__{pol}", "config": {**POLICIES.get(pol, {}), **(extra or {})}}


def spec(eid, kind, refs, text, design, agents, comparisons, notes, probes=True, deps=DEPS):
    return {"spec_schema_version": "1.0", "experiment_id": eid, "version": 1, "kind": kind,
            "question": {"refs": refs, "text": text}, "dependencies": deps,
            "baseline": {"name": "baseline", "description": "engine 0.3.0 default configuration (provisional numeric baselines)"},
            "design": design, "agents": agents, "seeds": SEEDS, "agent_seed_policy": "per_label_and_engine_seed", "repetitions": 1,
            "instrumentation": {"run": True, "economy_probe": probes},
            "retention": {"store_records": True, "store_daily": True, "keep_traces": False},
            "retry": {"max_attempts": 2}, "completion": {"min_completion_rate": 1.0}, "comparisons": comparisons, "notes": notes,
            "limits": {"max_games": 0, "max_actions_per_day": 150, "max_total_actions": 6000}}


def with_limit(s, sets, n_agents):
    games = sets * n_agents * SEEDS["count"] + (sets * SEEDS["count"] if s["instrumentation"]["economy_probe"] else 0)
    s["limits"]["max_games"] = games
    return s


specs = {}

# A1: same trading logic under five upgrade policies (configuration only; no Agent Lab change)
a1 = [agent(l, p) for l in LOGICS for p in POLICIES]
specs["r002-a1-upgrade-policy"] = with_limit(spec(
    "r002-a1-upgrade-policy", "ablation", ["OP-BAL-07", "OP-EVAL-02", "OP-SHIP-01"],
    "Separate trading logic from ship-upgrade policy: five trading logics x {never, eager, payback 1.0, payback 3.0, payback 1.0 with working-capital reserve = starting cash}.",
    {"method": "baseline"}, a1,
    [{"a": f"{l}__{p}", "b": f"{l}__never"} for l in LOGICS for p in ("eager", "pb1", "pb3", "wc")],
    "Upgrade keys only (upgrade_policy, upgrade_payback, upgrade_reserve_fraction); all other keys are each logic's defaults. "
    "arbitrage__never/news__never/inventory_optimizer__never/route_optimizer__never equal the round-001 agents; hybrid__pb1 differs from "
    "hybrid only in upgrade_payback (1.0 vs 1.2)."), 1, len(a1))

# A2: delayed and tier-capped upgrades (NEEDS the proposed Agent Lab keys upgrade_not_before_day / upgrade_max_tier)
a2 = [agent("arbitrage", "pb1"), agent("hybrid", "pb1")]
for l in ("arbitrage", "hybrid"):
    for d in (5, 10, 20, 30):
        a2.append({"name": l, "label": f"{l}__pb1_from{d}", "config": {**POLICIES["pb1"], "upgrade_not_before_day": d}})
    for t in (2, 3):
        a2.append({"name": l, "label": f"{l}__pb1_max{t}", "config": {**POLICIES["pb1"], "upgrade_max_tier": t}})
DEPS_AL020 = {**DEPS, "agent_lab_commit": "ec7e67508e38d7819025a62587b7cec3c38d5a34"}   # Agent Lab 0.2.0 (branch agent-lab-0.2.0 only)
specs["r002-a2-upgrade-timing"] = with_limit(spec(
    "r002-a2-upgrade-timing", "ablation", ["OP-BAL-07", "OP-SHIP-01"],
    "Cost-of-delay curve and per-tier contribution: payback-1.0 upgrades allowed from day 1/5/10/20/30, or capped at tier 2/3.",
    {"method": "baseline"}, a2,
    [{"a": f"{l}__pb1", "b": f"{l}__pb1_from{d}"} for l in ("arbitrage", "hybrid") for d in (5, 10, 20, 30)]
    + [{"a": f"{l}__pb1", "b": f"{l}__pb1_max{t}"} for l in ("arbitrage", "hybrid") for t in (2, 3)],
    "Requires Agent Lab 0.2.0 (upgrade_not_before_day, upgrade_max_tier; defaults 1 and 4 reproduce 0.1.0 game for game, regression-verified "
    "on all round-001 stores). Not approved for execution; Flip-2 still runs Agent Lab 0.1.0.",
    probes=False, deps=DEPS_AL020), 1, len(a2))

CURVES = {"moderate": [40, 70, 120, 200], "linear": [40, 80, 120, 160], "diminishing": [40, 65, 85, 100],
          "top_trimmed": [40, 80, 160, 200], "geometric_1_5": [40, 60, 90, 135]}
cap = lambda c: {f"ship.t{i}.capacity": v for i, v in enumerate(c, 1)}
B_AGENTS = [agent("arbitrage", "never"), agent("arbitrage", "eager"), agent("arbitrage", "pb1"), agent("inventory_optimizer", "eager"),
            agent("inventory_optimizer", "pb1"), agent("route_optimizer", "pb1"), agent("news", "pb1"),
            {"name": "hybrid", "label": "hybrid", "config": {}}, {"name": "aggressive", "label": "aggressive", "config": {}}]
specs["r002-b1-capacity-curves"] = with_limit(spec(
    "r002-b1-capacity-curves", "sensitivity", ["OP-SHIP-01", "OP-BAL-07", "OP-BAL-02"],
    "Ship capacity progression at baseline ship prices: baseline [40,80,160,320] vs moderate, linear, diminishing, top-trimmed and geometric-1.5 curves.",
    {"method": "candidates", "sets": [{"name": n, "values": cap(c)} for n, c in CURVES.items()]}, B_AGENTS,
    [{"a": a["label"], "b": "arbitrage__never"} for a in B_AGENTS if a["label"] != "arbitrage__never"],
    "Capacity only (ship prices, values and trade-in unchanged). Tier-1 capacity is 40 in every curve, so never-upgrade games are identical "
    "across sets; arbitrage__never is the in-set anchor. Prices do not depend on capacity, so economy probes are off (they equal A1's).",
    probes=False), 1 + len(CURVES), len(B_AGENTS))

PRICE = {"x0.5": (13000, 35000), "x2": (52000, 140000), "x4": (104000, 280000)}
specs["r002-b2-tier34-price"] = with_limit(spec(
    "r002-b2-tier34-price", "sensitivity", ["OP-SHIP-02", "OP-BAL-07"],
    "Tier-3/4 ship prices at baseline capacity (round-001 varied only the tier-2 price): x0.5, x2, x4.",
    {"method": "candidates", "sets": [{"name": f"t34_price_{k}", "values": {"ship.t3.price": a, "ship.t4.price": b}} for k, (a, b) in PRICE.items()]},
    B_AGENTS, [{"a": a["label"], "b": "arbitrage__never"} for a in B_AGENTS if a["label"] != "arbitrage__never"],
    "Price only; ship base values (depreciation basis and trade-in credit) stay at baseline, so the effective cost of each step changes "
    "by the full price change.", probes=False), 1 + len(PRICE), len(B_AGENTS))

# C1 (revised after batch-1 review): two shortlisted capacity curves x tier-3/4 price x1 / x2, richer policy set
C_AGENTS = [agent("arbitrage", "never"), agent("arbitrage", "eager"), agent("arbitrage", "pb1"), agent("arbitrage", "wc"),
            agent("inventory_optimizer", "pb1"), agent("inventory_optimizer", "wc"), agent("route_optimizer", "pb1"), agent("news", "pb1"),
            {"name": "hybrid", "label": "hybrid", "config": {}}, agent("hybrid", "wc"), {"name": "aggressive", "label": "aggressive", "config": {}}]
csets = []
for n in ("linear", "moderate"):
    vals = cap(CURVES[n])
    vals.update({"ship.t3.price": 52000, "ship.t4.price": 140000})
    csets.append({"name": f"{n}__t34_price_x2", "values": vals})
specs["r002-c1-capacity-x-price"] = with_limit(spec(
    "r002-c1-capacity-x-price", "interaction", ["OP-SHIP-01", "OP-SHIP-02", "OP-BAL-07"],
    "Capacity x tier-3/4 price for the shortlisted curves (linear, moderate) at tier-3/4 price x2: does a higher price make upgrade timing and working capital matter while upgrades stay clearly attractive?",
    {"method": "candidates", "sets": csets}, C_AGENTS,
    [{"a": a["label"], "b": "arbitrage__never"} for a in C_AGENTS if a["label"] != "arbitrage__never"]
    + [{"a": "arbitrage__pb1", "b": "arbitrage__eager"}, {"a": "arbitrage__wc", "b": "arbitrage__pb1"}, {"a": "inventory_optimizer__wc", "b": "inventory_optimizer__pb1"},
       {"a": "hybrid__wc", "b": "hybrid"}],
    "Shortlist from batch-1: linear (per-logic upgrade advantage 2.25-2.90x) and moderate (2.57-3.49x); top_trimmed omitted (within 1-4% of moderate). "
    "The x1 price cells of these curves are already measured in B1 for 8 of these agents on the same seeds (identical games); C1b adds the three working-capital "
    "arms there. Baseline capacity at tier-3/4 x2 is in B2. Tier-2 price unchanged (round-001: weak lever).",
    probes=False), 1 + len(csets), len(C_AGENTS))

WC = [agent("arbitrage", "wc"), agent("inventory_optimizer", "wc"), agent("hybrid", "wc")]
specs["r002-c1b-capacity-wc"] = with_limit(spec(
    "r002-c1b-capacity-wc", "ablation", ["OP-SHIP-01", "OP-BAL-07"],
    "Working-capital upgrade arms on the shortlisted capacity curves at baseline prices (complements B1, which lacks these arms).",
    {"method": "candidates", "sets": [{"name": n, "values": cap(CURVES[n])} for n in ("linear", "moderate")]}, WC, [],
    "Pairs with B1 (same seeds, identical eager/pb1/never games) to compare wc against pb1 and eager under each curve.", probes=False), 3, len(WC))

# D1: exploration variants (agent configuration only)
EXPL = {"default": {}, "explore_bonus": {"explore_bonus_fraction": 0.05}, "explore_fresh": {"explore_bonus_fraction": 0.05, "explore_age_days": 2}}
d1 = [{"name": l, "label": f"{l}__pb1__{e}" if l != "hybrid" else f"hybrid__{e}", "config": {**(POLICIES["pb1"] if l != "hybrid" else {}), **x}}
      for l in ("arbitrage", "inventory_optimizer", "route_optimizer", "hybrid") for e, x in EXPL.items()]
specs["r002-d1-unlock-exploration"] = with_limit(spec(
    "r002-d1-unlock-exploration", "ablation", ["OP-BAL-03", "OP-GAME-01"],
    "Do agents under-use newly unlocked goods because they under-explore the late countries D-F? Same logic with stronger exploration.",
    {"method": "baseline"}, d1,
    [{"a": a["label"], "b": a["label"].rsplit("__", 1)[0] + "__default"} for a in d1 if not a["label"].endswith("__default")],
    "Exploration keys only (explore_bonus_fraction, explore_age_days); upgrade policy payback 1.0 for the non-hybrid logics so ships grow as in play."), 1, len(d1))

# D2: economy-side (experiment-local content overrides; needs explicit owner approval of raw_overrides use)
im_markets = {   # tier-2/3 markets from the pinned content (base_stock), verified by the generator's caller
    "A/lithium": 30, "A/tungsten_antimony": 22, "A/rare_earth_magnets": 25, "A/nickel": 30, "A/wind_turbines": 6, "A/coal": 80,
    "B/lithium": 72, "B/tungsten_antimony": 54, "B/rare_earth_magnets": 60, "B/nickel": 72, "B/wind_turbines": 14, "B/coal": 80,
    "C/lithium": 54, "C/tungsten_antimony": 11, "C/rare_earth_magnets": 12, "C/wind_turbines": 6, "C/coal": 256,
    "D/lithium": 96, "D/tungsten_antimony": 72, "D/rare_earth_magnets": 80, "D/coal": 256,
    "E/nickel": 96, "E/wind_turbines": 19, "E/coal": 256,
    "F/tungsten_antimony": 22, "F/rare_earth_magnets": 25, "F/nickel": 30, "F/wind_turbines": 14, "F/coal": 80}
stock2 = {"content_overrides": {"market": {k: {"base_stock": 2 * v} for k, v in sorted(im_markets.items())}}}
core_k = {"content_overrides": {"market": {k: {"base_k": 0.80} for k in ("B/lithium", "B/tungsten_antimony", "B/rare_earth_magnets", "B/nickel", "B/wind_turbines")}}}
d2a = [agent("arbitrage", "pb1"), agent("inventory_optimizer", "pb1"),
       {"name": "inventory_optimizer", "label": "inventory_optimizer__pb1__explore_bonus", "config": {**POLICIES["pb1"], "explore_bonus_fraction": 0.05}},
       agent("route_optimizer", "pb1"), {"name": "hybrid", "label": "hybrid", "config": {}}, {"name": "diversified", "label": "diversified", "config": {}}]
specs["r002-d2-unlock-economy"] = with_limit(spec(
    "r002-d2-unlock-economy", "sensitivity", ["OP-BAL-03", "OP-DATA-06"],
    "Is low use of tier-2/3 goods an economy effect? (a) double their market stock; (b) move the core exporter hub B to producer price level (K 0.80) for tier-2/3 goods, giving core-country spreads comparable to tier-1 bulk goods.",
    {"method": "candidates", "sets": [{"name": "newgoods_stock_x2", "values": {}, "raw_overrides": stock2},
                                      {"name": "newgoods_core_hub_k080", "values": {}, "raw_overrides": core_k}]}, d2a,
    [], "Experiment-local runtime content_overrides only; the approved content dataset is not modified. Requires explicit owner approval "
    "because these are content-level values, not registry parameters."), 3, len(d2a))

for name, s in specs.items():
    (OUT / f"{name}.json").write_text(json.dumps(s, indent=1) + "\n")
print("\n".join(f"{n}: max_games {s['limits']['max_games']}" for n, s in specs.items()))
