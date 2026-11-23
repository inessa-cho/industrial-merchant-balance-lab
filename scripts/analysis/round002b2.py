#!/usr/bin/env python3
"""Round-002 batch-2 analysis (C1, C1b, D2, A2) with the batch-1 stores as paired references (read-only).

    python3 scripts/analysis/round002b2.py OUT_DIR [--stores runs] [--skip-a2]

* Capacity x price grid: cells (baseline | linear | moderate) x (tier-3/4 price x1 | x2) assembled from B1, B2, C1 and
  C1b, which share seeds and agent configurations. Every cross-experiment pairing is backed by a game-by-game
  identity check of the games that two experiments have in common.
* Upgrade advantage per logic against the same logic's never-upgrade arm in A1 (never-upgrade games are identical in
  every set: tier-1 capacity and price never change; checked).
* A2 (Agent Lab 0.2.0): cost-of-delay curve and tier caps; its default-timing arms are checked game by game against
  the identical A1 arms run with Agent Lab 0.1.0.
* D2: opportunity-adjusted use of new goods per economy variant, from deterministic replays under each set's
  overrides (probe seeds for opportunity; agent games for use, checked against stored net worth).
"""
import argparse, json, sys
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
from im_balance_lab.analysis import aggregate, evaluate  # noqa: E402
from round001 import load, nw, pair, ranks, per_run, agent_table, r4  # noqa: E402
import svg  # noqa: E402

EXP = {"a1": "r002-a1-upgrade-policy", "b1": "r002-b1-capacity-curves", "b2": "r002-b2-tier34-price",
       "c1": "r002-c1-capacity-x-price", "c1b": "r002-c1b-capacity-wc", "d2": "r002-d2-unlock-economy", "a2": "r002-a2-upgrade-timing"}
GRID = {("baseline", "x1"): ("b1", "baseline"), ("linear", "x1"): ("b1", "linear"), ("moderate", "x1"): ("b1", "moderate"),
        ("baseline", "x2"): ("b2", "t34_price_x2"), ("linear", "x2"): ("c1", "linear__t34_price_x2"), ("moderate", "x2"): ("c1", "moderate__t34_price_x2")}
WC_GRID = {("baseline", "x1"): ("a1", "baseline"), ("linear", "x1"): ("c1b", "linear"), ("moderate", "x1"): ("c1b", "moderate"),
           ("linear", "x2"): ("c1", "linear__t34_price_x2"), ("moderate", "x2"): ("c1", "moderate__t34_price_x2")}
LOGIC_OF = lambda l: l.split("__")[0]


def basic(path):
    st, by = load(path)
    agg = aggregate(st)
    sets = {}
    for name, s in agg["sets"].items():
        extra = {l: per_run(d) for l, d in by.get(name, {}).items()}
        sets[name] = {"values": s["values"], "config_fingerprint": s["config_fingerprint"], "agents": agent_table(s, extra),
                      "diversity": s["diversity"], "economy": s["economy"], "strategy": s["strategy"]}
    return st, by, {"plan_id": agg["plan_id"], "counts": st.counts(), "integrity": st.integrity() or "ok", "deps": st.get_meta("deps"),
                    "sets": sets, "evaluation": evaluate(agg)}


def same_games(a, b):
    """Count games (same engine seed) whose net worth and full record (minus runtime and agent config/version) differ."""
    bad = 0
    for s, r in a.items():
        x, y = dict(r["record"]), dict(b[s]["record"])
        for z in (x, y):
            z.pop("runtime", None)
            z["agent"] = {k: v for k, v in z["agent"].items() if k not in ("config", "agent_lab_version")}
            z.pop("balance_lab", None)
            z.pop("run_id", None)          # run ids include the plan (spec, agent config, dependency commits)
            z["engine"] = {k: v for k, v in z["engine"].items() if k != "config_fingerprint"}   # identifies the parameter set, not the game
        bad += (r["net_worth"] != b[s]["net_worth"]) or x != y
    return {"games": len(a), "mismatches": bad}


def grid(B, BY):
    a1n = BY["a1"]["baseline"]
    checks = {}
    # games shared between experiments must be identical
    for key in ("c1", "c1b"):
        if key in BY:
            for l, d in BY[key]["baseline"].items():
                ref = BY["b1"]["baseline"].get(l) or a1n.get(l)
                if ref:
                    checks[f"{key}/baseline/{l}"] = same_games(d, ref)
    for (cap, price), (k, s) in GRID.items():
        if k in BY:
            checks[f"never-anchor {cap}/{price}"] = same_games(BY[k][s]["arbitrage__never"], a1n["arbitrage__never"])
    cells = {}
    for (cap, price), (k, s) in GRID.items():
        if k not in BY:
            continue
        d = dict(BY[k][s])
        ag = dict(B[k]["sets"][s]["agents"])
        wk = WC_GRID.get((cap, price))
        if wk and wk[0] in BY:
            for l in ("arbitrage__wc", "inventory_optimizer__wc", "hybrid__wc"):
                if l in BY[wk[0]][wk[1]]:
                    d[l] = BY[wk[0]][wk[1]][l]
                    ag[l] = B[wk[0]]["sets"][wk[1]]["agents"][l]
        c = {"source": f"{k}/{s}", "agents": {}}
        for l, runs in d.items():
            g = ag[l]
            never = f"{LOGIC_OF(l)}__never"
            c["agents"][l] = {"median": g["net_worth"]["median"], "p10": g["net_worth"]["p10"], "p90": g["net_worth"]["p90"],
                              "first_upgrade_day": g["first_upgrade_day"].get("median"), "day_tier": g["median_day_reaching_tier"],
                              "final_tier": g["final_tier"], "payback": g["upgrade_payback_days"].get("median"),
                              "buy_volume": g["activity_mean"]["buy_volume"], "max_debt": g["risk"]["max_debt_mean"],
                              "nw_day": g["median_net_worth_by_day"],
                              "vs_own_never": pair(nw(runs), nw(a1n[never]), ("grid", cap, price, l)) if l != "arbitrage__never" and never in a1n else None}
        pc = {}
        for a, b_ in (("arbitrage__pb1", "arbitrage__eager"), ("arbitrage__wc", "arbitrage__pb1"), ("arbitrage__wc", "arbitrage__eager"), ("inventory_optimizer__pb1", "inventory_optimizer__eager"),
                      ("inventory_optimizer__wc", "inventory_optimizer__pb1"), ("hybrid__wc", "hybrid")):
            if a in d and b_ in d:
                pc[f"{a} vs {b_}"] = pair(nw(d[a]), nw(d[b_]), ("grid", cap, price, a, b_))
        c["policy"] = pc
        up = {l: v["median"] for l, v in c["agents"].items() if l != "arbitrage__never" and not l.endswith("__wc")}
        c["order"] = sorted(up, key=lambda l: -up[l])
        best = max(up.values())
        c["viable_0_5"] = sorted(l for l, m in up.items() if m >= 0.5 * best)
        logics = {"arbitrage": "arbitrage__pb1", "news": "news__pb1", "inventory_optimizer": "inventory_optimizer__pb1",
                  "route_optimizer": "route_optimizer__pb1", "hybrid": "hybrid"}
        adv = [c["agents"][lab]["vs_own_never"]["ratio"]["median_ratio"] for lab in logics.values() if lab in c["agents"]]
        c["advantage_range_pb1_logics"] = [min(adv), max(adv)] if adv else None
        c["diversity"] = {k2: B[k]["sets"][s]["diversity"][k2] for k2 in ("commodity_effective_number", "country_effective_number", "top_route_share")}
        c["top_commodity_share"] = max(B[k]["sets"][s]["diversity"]["commodity_buy_volume_share"].values())
        c["tier1_profit_share"] = B[k]["sets"][s]["strategy"].get("tier1_profit_share")
        cells[f"{cap}|{price}"] = c
    return {"identity_checks": checks, "cells": cells}


PB1_LOGICS = {"arbitrage": "arbitrage__pb1", "news": "news__pb1", "inventory_optimizer": "inventory_optimizer__pb1",
              "route_optimizer": "route_optimizer__pb1", "hybrid": "hybrid"}
START = 5000


def bl_acc(R, B, BY):
    """BL-ACC-01 provisional items measured on batch 2 (per capacity x price cell, A2 and D2). Flags are diagnostics only."""
    cells = {}
    for (cap, price), (k, s) in GRID.items():
        if k not in BY:
            continue
        c = R["grid"]["cells"][f"{cap}|{price}"]
        ag = B[k]["sets"][s]["agents"]
        adv = {lg: c["agents"][lab]["vs_own_never"]["ratio"]["median_ratio"] for lg, lab in PB1_LOGICS.items() if lab in c["agents"]}
        meds = sorted((c["agents"][lab]["median"] for lab in PB1_LOGICS.values() if lab in c["agents"]), reverse=True)
        best = meds[0]
        up_days = [r["record"]["ship"]["first_upgrade_day"] for l, d in BY[k][s].items() if not l.endswith("__never")
                   for r in d.values() if r["record"]["ship"]["first_upgrade_day"]]
        nwall = [r["net_worth"] for d in BY[k][s].values() for r in d.values()]
        t1 = [a["tier1_profit_share_median"] for a in ag.values() if a["tier1_profit_share_median"] is not None]
        hg = [a["extra"]["held_gain_share"]["mean"] for a in ag.values() if a["extra"]["held_gain_share"]["mean"] is not None]
        d10 = [a["extra"]["nw_day10"]["p10"] for a in ag.values()]
        cells[f"{cap}|{price}"] = {
            "1_upgrade_advantage": {"median_over_logics": r4(median(adv.values())), "min": min(adv.values()), "max": max(adv.values()), "per_logic": adv},
            "2_first_upgrade_day_median": median(up_days) if up_days else None,
            "3_leader_margin_pb1_logics": r4(meds[0] / meds[1]),
            "5_viable_pb1_logics": sorted(lg for lg, lab in PB1_LOGICS.items() if lab in c["agents"] and c["agents"][lab]["median"] >= 0.5 * best),
            "6_commodity": {"effective_number": c["diversity"]["commodity_effective_number"], "top_share": c["top_commodity_share"]},
            "8_tier1_profit_share_median_over_agents": r4(median(t1)),
            "11_held_gain_share_max_mean": max(hg),
            "12_share_below_start": r4(sum(x < START for x in nwall) / len(nwall)), "12_day10_p10_range": [min(d10), max(d10)]}
    out = {"cells": cells}
    if "a2" in R:
        out["a2_first_upgrade_day"] = {f"{lg}/from{d}": R["a2"]["logics"][lg]["delay"][d]["first_upgrade_day"] for lg in R["a2"]["logics"] for d in R["a2"]["logics"][lg]["delay"]}
    out["d2_best_use_over_opportunity"] = {st: {t: max(a["use_over_opportunity"][t] for a in v["agents"].values() if a["use_over_opportunity"].get(t) is not None) for t in "234"}
                                           for st, v in R["d2"]["sets"].items()}
    out["d2_commodity"] = {st: {"effective_number": v["diversity"]["commodity_effective_number"], "top_share": v["diversity"]["top_share"]} for st, v in R["d2"]["sets"].items()}
    return out


def a2(B, BY):
    d = BY["a2"]["baseline"]
    ag = B["a2"]["sets"]["baseline"]["agents"]
    a1 = BY["a1"]["baseline"]
    out = {"cross_version_identity": {l: same_games(d[l], a1[l]) for l in ("arbitrage__pb1", "hybrid__pb1") if l in d and l in a1}, "logics": {}}
    for logic in ("arbitrage", "hybrid"):
        base = f"{logic}__pb1"
        o = {"delay": {}, "cap": {}}
        for day in (1, 5, 10, 20, 30):
            lab = base if day == 1 else f"{base}_from{day}"
            g = ag[lab]
            o["delay"][str(day)] = {"median": g["net_worth"]["median"], "vs_day1": pair(nw(d[lab]), nw(d[base]), ("a2", lab)) if day > 1 else None,
                                    "vs_never": pair(nw(d[lab]), nw(a1[f"{logic}__never"]), ("a2n", lab)),
                                    "first_upgrade_day": g["first_upgrade_day"].get("median"), "day_tier": g["median_day_reaching_tier"],
                                    "final_tier": g["final_tier"], "nw_day": g["median_net_worth_by_day"]}
        for t in (2, 3):
            lab = f"{base}_max{t}"
            g = ag[lab]
            o["cap"][str(t)] = {"median": g["net_worth"]["median"], "vs_uncapped": pair(nw(d[lab]), nw(d[base]), ("a2c", lab)),
                                "vs_never": pair(nw(d[lab]), nw(a1[f"{logic}__never"]), ("a2cn", lab)), "final_tier": g["final_tier"],
                                "day_tier": g["median_day_reaching_tier"]}
        never = median(nw(a1[f"{logic}__never"]).values())
        full = o["delay"]["1"]["median"]
        o["tier_contribution_of_median_gain"] = {"tier2_only": r4((o["cap"]["2"]["median"] - never) / (full - never)),
                                                 "tier3_increment": r4((o["cap"]["3"]["median"] - o["cap"]["2"]["median"]) / (full - never)),
                                                 "tier4_increment": r4((full - o["cap"]["3"]["median"]) / (full - never))}
        out["logics"][logic] = o
    return out


def d2(B, BY, path, n_replay):
    import unlock_investigation as U
    from im_balance_lab.deps import load as dload
    from industrial_merchant import DiagnosticAccess
    im, al, _ = dload()
    from im_balance_lab.store import Store
    st = Store(path, readonly=True)
    sets = {ps["name"]: ps for ps in st.parameter_sets()}
    by = BY["d2"]
    seeds = sorted(next(iter(by["baseline"].values())))
    out = {"sets": {}}
    for name, ps in sets.items():
        ctx = al.runner.EngineContext(overrides=ps["overrides"] or None)
        agent = al.registry.create("passive", {}, 0)
        hists = []
        for s in seeds:
            box = {}

            def instr(game, day, box=box):
                if game.is_finished():
                    box["h"] = DiagnosticAccess(game).price_history()
            al.runner.run_game(agent, s, ctx, instrument=instr, run_id=f"d2-probe-{s}")
            hists.append(box["h"])
        mkt, windows, raw = U.market_stats(hists, ctx.content)
        opp = {}
        for t in ("2", "3", "4"):
            tot = sum(v for gt, w in raw.items() if gt >= int(t) for v in w.values())
            new = sum(v for gt, w in raw.items() if gt >= int(t) for c, v in w.items() if mkt[c]["unlock_tier"] == int(t))
            opp[t] = r4(new / tot) if tot else None
        tx, mismatch = {}, 0
        for l, d in by[name].items():
            for s in sorted(d)[:n_replay]:
                r = d[s]
                ag = al.registry.create(r["agent_name"], r["record"]["agent"]["config"], r["agent_seed"])
                box = {}

                def ins(game, day, box=box):
                    if game.is_finished():
                        box["tx"] = DiagnosticAccess(game).transactions()
                rec = al.runner.run_game(ag, s, ctx, instrument=ins, run_id=r["run_id"])
                mismatch += rec["net_worth"] != r["net_worth"]
                tx.setdefault(l, []).append(box["tx"])
        use = U.window_use(tx, ctx.content)
        agents = B["d2"]["sets"][name]["agents"]
        o = {"opportunity_share": opp, "replay_mismatches": mismatch, "replayed": sum(len(v) for v in tx.values()), "agents": {}}
        for l, d in by[name].items():
            g = agents[l]
            vis = {}
            for r in d.values():
                for k, v in ((r["metrics"] or {}).get("run") or {}).get("country_visits", {}).items():
                    vis[k] = vis.get(k, 0) + v
            tv = sum(vis.values()) or 1
            newp = {}
            for r in d.values():
                for cid, c in ((r["metrics"] or {}).get("run") or {}).get("commodities", {}).items():
                    t = ctx.content.commodities[cid]["unlock_tier"]
                    if t > 1:
                        newp[str(t)] = newp.get(str(t), 0.0) + c["realized_profit"] + (c.get("held_value_gain") or 0)
            o["agents"][l] = {"median": g["net_worth"]["median"],
                              "vs_baseline_set": pair(nw(d), nw(by["baseline"][l]), ("d2", name, l)) if name != "baseline" else None,
                              "use": use[l], "use_over_opportunity": {t: (r4(use[l][t] / opp[t]) if use[l].get(t) is not None and opp[t] else None) for t in "234"},
                              "share_DEF_visits": r4(sum(vis.get(k, 0) for k in "DEF") / tv),
                              "new_goods_profit_per_game": {t: round(v / len(d), 1) for t, v in sorted(newp.items())},
                              "moves_mean": g["activity_mean"]["moves"], "profit_per_move": round(g["activity_mean"]["realized_trading_profit"] / g["activity_mean"]["moves"], 1)}
        dv = B["d2"]["sets"][name]["diversity"]
        bulk = sum(dv["commodity_buy_volume_share"].get(c, 0) for c in ("crude_oil", "lng", "steel"))
        o["diversity"] = {"commodity_effective_number": dv["commodity_effective_number"], "top_share": max(dv["commodity_buy_volume_share"].values()),
                          "tier1_bulk_share": r4(bulk), "unlock_tier_share": dv["buy_volume_share_by_unlock_tier"], "tier1_profit_share": B["d2"]["sets"][name]["strategy"].get("tier1_profit_share")}
        o["market"] = {c: {k2: mkt[c][k2] for k2 in ("days31_60_rel_spread_core_ABC", "days31_60_trip_value_all_open", "days31_60_trip_value_core_ABC", "stock_per_market_mean")}
                       for c in mkt if mkt[c]["unlock_tier"] in (2, 3)}
        out["sets"][name] = o
    return out


def figures(R, out):
    f = out / "figures"
    f.mkdir(parents=True, exist_ok=True)
    G = R["grid"]["cells"]
    caps, prices = ["baseline", "linear", "moderate"], ["x1", "x2"]
    for lab, title in (("arbitrage__pb1", "arbitrage (pb1)"), ("inventory_optimizer__pb1", "inventory optimizer (pb1)"), ("hybrid", "hybrid")):
        cells = {(c, p): G[f"{c}|{p}"]["agents"][lab]["vs_own_never"]["ratio"]["median_ratio"] for c in caps for p in prices if f"{c}|{p}" in G}
        (f / f"grid_advantage_{lab.split('__')[0]}.svg").write_text(svg.heatmap(caps, [f"tier-3/4 price {p}" for p in prices],
            {(c, f"tier-3/4 price {p}"): v for (c, p), v in cells.items()}, f"Capacity x price: upgrade advantage, {title}",
            "Median paired ratio vs the same logic without upgrades (100 shared seeds).", fmt=lambda v: f"×{v:.2f}"))
    cells = {}
    for c in caps:
        for p in prices:
            k = f"{c}|{p}"
            if k in G and "arbitrage__wc vs arbitrage__pb1" in G[k]["policy"]:
                cells[(c, f"tier-3/4 price {p}")] = (G[k]["policy"]["arbitrage__wc vs arbitrage__pb1"]["ratio"]["median_ratio"] - 1) * 100
    (f / "grid_wc_vs_pb1_arbitrage.svg").write_text(svg.heatmap(caps, [f"tier-3/4 price {p}" for p in prices], cells,
        "Working capital: arbitrage wc vs pb1 (median paired change)", "wc = payback 1.0 keeping the full starting cash; n/a = not measured.",
        fmt=lambda v: f"{v:+.1f}%"))
    rows = [(f"{c} | {p} | {a}", G[f"{c}|{p}"]["agents"][a]["day_tier"].get("4") or 0, None)
            for c in caps for p in prices for a in ("arbitrage__pb1", "hybrid") if f"{c}|{p}" in G]
    (f / "grid_day_tier4.svg").write_text(svg.hbar(rows, "Capacity x price: median day reaching tier 4 (0 = not reached by half the runs)", "day",
                                                   fmt=lambda v: f"{v:g}", lw=270))
    if "a2" in R:
        for logic in ("arbitrage", "hybrid"):
            D = R["a2"]["logics"][logic]["delay"]
            rows = [(f"from day {d}", (D[d]["vs_day1"]["ratio"]["median_ratio"] - 1) * 100 if D[d]["vs_day1"] else 0.0,
                     tuple((x - 1) * 100 for x in D[d]["vs_day1"]["ratio"]["median_ratio_ci95"]) if D[d]["vs_day1"] else None) for d in ("1", "5", "10", "20", "30")]
            (f / f"a2_delay_{logic}.svg").write_text(svg.hbar(rows, f"A2: cost of delaying upgrades, {logic} (vs upgrading from Day 1)",
                                                              "median paired change in final net worth, % (95% CI)", fmt=lambda v: f"{v:+.1f}%", lw=150))
    D = R["d2"]["sets"]
    rows = []
    for name in D:
        for l in sorted(D[name]["agents"]):
            u = D[name]["agents"][l]["use_over_opportunity"]
            rows.append((f"{name} | {l} | t2", u["2"] or 0, None))
            rows.append((f"{name} | {l} | t3", u["3"] or 0, None))
    (f / "d2_use_over_opportunity.svg").write_text(svg.hbar(rows, "D2: new-goods use / opportunity by economy variant (tiers 2, 3)",
                                                            "ratio (1 = proportional to opportunity)", fmt=lambda v: f"{v:.2f}", lw=420))
    rows = [(f"{name} | {l}", (D[name]["agents"][l]["vs_baseline_set"]["ratio"]["median_ratio"] - 1) * 100,
             tuple((x - 1) * 100 for x in D[name]["agents"][l]["vs_baseline_set"]["ratio"]["median_ratio_ci95"]))
            for name in D if name != "baseline" for l in sorted(D[name]["agents"])]
    (f / "d2_net_worth_change.svg").write_text(svg.hbar(rows, "D2: final net worth vs baseline economy (median paired change, 95% CI)",
                                                        "%", fmt=lambda v: f"{v:+.1f}%", lw=400))
    return sorted(p.name for p in f.iterdir())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--stores", default=str(ROOT / "runs"))
    ap.add_argument("--d2-replay-seeds", type=int, default=100)
    ap.add_argument("--skip-a2", action="store_true")
    a = ap.parse_args()
    out, stores = Path(a.out), Path(a.stores)
    out.mkdir(parents=True, exist_ok=True)
    B, BY = {}, {}
    for k, e in EXP.items():
        if k == "a2" and a.skip_a2:
            continue
        p = stores / f"{e}-flip2" / "state.sqlite"
        _, BY[k], B[k] = basic(p)
    R = {"basic": {k: {kk: v[kk] for kk in ("plan_id", "counts", "integrity", "deps")} for k, v in B.items() if k in ("c1", "c1b", "d2", "a2")},
         "sets": {k: B[k]["sets"] for k in ("c1", "c1b", "d2", "a2") if k in B}}
    R["grid"] = grid(B, BY)
    if "a2" in BY:
        R["a2"] = a2(B, BY)
    R["d2"] = d2(B, BY, stores / f"{EXP['d2']}-flip2" / "state.sqlite", a.d2_replay_seeds)
    R["bl_acc"] = bl_acc(R, B, BY)
    R["figures"] = figures(R, out)
    (out / "analysis.json").write_text(json.dumps(R, indent=1, sort_keys=True, default=str) + "\n")
    print(json.dumps({"basic": R["basic"], "identity_checks": R["grid"]["identity_checks"], "a2_cross_version": R.get("a2", {}).get("cross_version_identity")}, indent=1, default=str))


if __name__ == "__main__":
    sys.exit(main())
