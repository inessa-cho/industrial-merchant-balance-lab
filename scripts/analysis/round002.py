#!/usr/bin/env python3
"""Round-002 batch-1 analysis (A1, B1, B2, D1), read from the merged Mac stores (read-only).

    python3 scripts/analysis/round002.py OUT_DIR [--stores runs]

Writes OUT_DIR/analysis.json and OUT_DIR/figures/*.svg. Reuses the round-001 helpers (paired ratios with
deterministic bootstrap CIs, shared-seed ranks, per-run quantities). D1 exploration windows and
opportunity-adjusted utilization use deterministic replays (unlock_investigation.py) of the D1 games and of
the D1 economy-probe seeds; every replay is checked against the stored net worth.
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

EXP = {"a1": "r002-a1-upgrade-policy", "b1": "r002-b1-capacity-curves", "b2": "r002-b2-tier34-price", "d1": "r002-d1-unlock-exploration"}
LOGICS = ["arbitrage", "news", "inventory_optimizer", "route_optimizer", "hybrid"]
POLICIES = ["never", "eager", "pb1", "pb3", "wc"]
START = 5000


def store(stores, k):
    return stores / f"{EXP[k]}-flip2" / "state.sqlite"


def basic(path):
    st, by = load(path)
    agg = aggregate(st)
    sets = {}
    for name, s in agg["sets"].items():
        extra = {l: per_run(d) for l, d in by.get(name, {}).items()}
        sets[name] = {"values": s["values"], "config_fingerprint": s["config_fingerprint"], "agents": agent_table(s, extra),
                      "diversity": s["diversity"], "economy": s["economy"], "strategy": s["strategy"]}
    return st, by, agg, {"plan_id": agg["plan_id"], "counts": st.counts(), "integrity": st.integrity() or "ok", "deps": st.get_meta("deps"),
                         "spec": st.get_meta("spec")["experiment_id"], "sets": sets, "evaluation": evaluate(agg)}


def viable(meds, frac=0.5):
    best = max(meds.values())
    return sorted(l for l, m in meds.items() if m >= frac * best)


def a1(by, res):
    b = by["baseline"]
    out = {"ratio_vs_never": {}, "by_policy": {}}
    for l in LOGICS:
        for p in POLICIES[1:]:
            out["ratio_vs_never"][f"{l}__{p}"] = pair(nw(b[f"{l}__{p}"]), nw(b[f"{l}__never"]), ("a1", l, p))
    for p in POLICIES:
        labels = {l: f"{l}__{p}" for l in LOGICS}
        meds = {l: res["sets"]["baseline"]["agents"][lab]["net_worth"]["median"] for l, lab in labels.items()}
        order = sorted(meds, key=lambda l: -meds[l])
        rk = ranks({l: b[lab] for l, lab in labels.items()})
        out["by_policy"][p] = {"medians": meds, "order": order, "viable_logics_0_5": viable(meds),
                               "leader_margin": r4(meds[order[0]] / meds[order[1]]),
                               "best_vs_second": pair(nw(b[labels[order[0]]]), nw(b[labels[order[1]]]), ("a1", p, "lead")),
                               "ranks": rk["agents"], "rank1_share_best": rk["agents"][order[0]]["rank1_share"]}
    # best policy per logic on shared seeds
    out["best_policy_per_logic"] = {}
    for l in LOGICS:
        meds = {p: res["sets"]["baseline"]["agents"][f"{l}__{p}"]["net_worth"]["median"] for p in POLICIES}
        rk = ranks({p: b[f"{l}__{p}"] for p in POLICIES})
        out["best_policy_per_logic"][l] = {"medians": meds, "best": max(meds, key=meds.get), "policy_ranks": rk["agents"],
                                           "pb1_vs_eager": pair(nw(b[f"{l}__pb1"]), nw(b[f"{l}__eager"]), ("a1", l, "pb1-eager")),
                                           "wc_vs_pb1": pair(nw(b[f"{l}__wc"]), nw(b[f"{l}__pb1"]), ("a1", l, "wc-pb1")),
                                           "pb3_vs_pb1": pair(nw(b[f"{l}__pb3"]), nw(b[f"{l}__pb1"]), ("a1", l, "pb3-pb1"))}
    return out


def setwise(by, res, key, anchor="arbitrage__never"):
    """B1/B2: per set, each agent paired vs the same agent in the baseline set, and vs the in-set never-upgrade anchor."""
    base = "baseline"
    out = {}
    for name, d in by.items():
        o = {"vs_baseline_set": {}, "vs_anchor": {}, "medians": {}, "order": None}
        for l, runs in d.items():
            o["medians"][l] = res["sets"][name]["agents"][l]["net_worth"]["median"]
            if name != base:
                o["vs_baseline_set"][l] = pair(nw(runs), nw(by[base][l]), (key, name, "base", l))
            if l != anchor:
                o["vs_anchor"][l] = pair(nw(runs), nw(d[anchor]), (key, name, "anchor", l))
        up = {l: m for l, m in o["medians"].items() if l != anchor}
        o["order"] = sorted(up, key=lambda l: -up[l])
        o["viable_0_5_upgrading"] = viable(up)
        out[name] = o
    names = list(out)
    ref = out[base]["order"]
    for n in names:
        o = out[n]["order"]
        out[n]["kendall_tau_vs_baseline_order"] = r4(_kendall(ref, o))
    return out


def _kendall(a, b):
    pos = {x: i for i, x in enumerate(b)}
    n, c, d = len(a), 0, 0
    for i in range(n):
        for j in range(i + 1, n):
            s = pos[a[i]] - pos[a[j]]
            c += s < 0
            d += s > 0
    return (c - d) / (c + d) if c + d else None


def cross_logic(bys, R):
    """B1/B2: each logic's upgrading arm paired against the SAME logic's never-upgrade arm from A1.

    Valid because never-upgrade games depend only on tier-1 capacity and price, which no B1/B2 set changes;
    checked here game by game (arbitrage__never exists in A1 and in every B set)."""
    a1n = bys["a1"]["baseline"]
    out = {}
    for key in ("b1", "b2"):
        if key not in bys:
            continue
        chk = {n: sum(a1n["arbitrage__never"][s]["net_worth"] != r["net_worth"] for s, r in d["arbitrage__never"].items()) for n, d in bys[key].items()}
        o = {"identity_check_mismatches": chk, "sets": {}}
        for n, d in bys[key].items():
            o["sets"][n] = {}
            for l, runs in d.items():
                logic = l.split("__")[0] if "__" in l else l
                never = f"{logic}__never"
                if l == "arbitrage__never" or never not in a1n:
                    continue
                o["sets"][n][l] = pair(nw(runs), nw(a1n[never]), (key, n, "own-never", l))
        out[key] = o
    return out


def d1(by, res, path, n_replay):
    import unlock_investigation as U
    b = by["baseline"]
    labels = sorted(b)
    groups = {}
    for l in labels:
        logic, var = l.rsplit("__", 1)
        groups.setdefault(logic, {})[var] = l
    seeds = sorted(next(iter(b.values())))
    hists, content = U.replay(seeds)
    mkt, windows, windows_raw = U.market_stats(hists, content)
    opp = {}
    for t in ("2", "3", "4"):
        tot = sum(v for gt, w in windows_raw.items() if gt >= int(t) for v in w.values())
        new = sum(v for gt, w in windows_raw.items() if gt >= int(t) for c, v in w.items() if mkt[c]["unlock_tier"] == int(t))
        opp[t] = r4(new / tot) if tot else None
    st_tx, mismatch = U.replay_agents(str(path), labels, n_replay)
    use = U.window_use(st_tx, content)
    eff = {}
    for l, games in st_tx.items():
        moves = [sum(1 for x in tx if x["type"] == "travel") for tx in games]
        eff[l] = {"moves_per_game": round(mean(moves), 1)}
    out = {"opportunity_share": opp, "use": use, "use_over_opportunity": {l: {t: (r4(v / opp[t]) if v is not None and opp[t] else None) for t, v in r.items() if t in "234"} for l, r in use.items()},
           "replayed_games": sum(len(v) for v in st_tx.values()), "replay_net_worth_mismatches": mismatch, "groups": groups, "comparisons": {}, "efficiency": {}}
    for logic, vs in groups.items():
        dflt = vs["default"]
        for var, l in vs.items():
            a = res["sets"]["baseline"]["agents"][l]
            out["efficiency"][l] = {"moves_per_game_replayed": eff[l]["moves_per_game"], "actions_mean": a["activity_mean"]["actions"],
                                    "moves_mean": a["activity_mean"]["moves"], "buy_volume_mean": a["activity_mean"]["buy_volume"],
                                    "realized_profit_mean": a["activity_mean"]["realized_trading_profit"],
                                    "profit_per_move": round(a["activity_mean"]["realized_trading_profit"] / a["activity_mean"]["moves"], 1) if a["activity_mean"]["moves"] else None,
                                    "cargo_utilization": a["cargo_utilization_mean"], "country_visits": res["sets"]["baseline"]["agents"][l].get("country_visits")}
            if var != "default":
                out["comparisons"][f"{l} vs {dflt}"] = pair(nw(b[l]), nw(b[dflt]), ("d1", l))
    # per-agent D/E/F visit totals from instrumentation (D, E and F exist only after their unlock day)
    vis = {}
    for l, d in b.items():
        acc = {}
        for r in d.values():
            for k, v in ((r["metrics"] or {}).get("run") or {}).get("country_visits", {}).items():
                acc[k] = acc.get(k, 0) + v
        tot = sum(acc.values()) or 1
        vis[l] = {k: round(acc.get(k, 0) / len(d), 2) for k in "ABCDEF"} | {"share_DEF": r4(sum(acc.get(k, 0) for k in "DEF") / tot)}
    out["visits_per_game"] = vis
    # per-commodity profit per unit for new goods
    npu = {}
    for l, d in b.items():
        acc = {}
        for r in d.values():
            for cid, c in ((r["metrics"] or {}).get("run") or {}).get("commodities", {}).items():
                t = content.commodities[cid]["unlock_tier"]
                if t > 1:
                    a = acc.setdefault(str(t), [0, 0.0, 0.0])
                    a[0] += c["bought"]
                    a[1] += c["realized_profit"] + (c.get("held_value_gain") or 0)
                    a[2] += c["buy_vol"]
        npu[l] = {t: {"units_per_game": round(a[0] / len(d), 1), "profit_per_unit": round(a[1] / a[0], 1) if a[0] else None,
                      "profit_per_game": round(a[1] / len(d), 1)} for t, a in sorted(acc.items())}
    out["new_goods_profit"] = npu
    return out


def bl_acc(R):
    """The 13 BL-ACC-01 provisional items, measured on round-002 batch-1 where the batch measures them."""
    A = R["a1"]
    ab = A["basic"]["sets"]["baseline"]["agents"]
    pb1 = [A["analysis"]["ratio_vs_never"][f"{l}__pb1"]["ratio"]["median_ratio"] for l in LOGICS]
    up_days = []
    st, by = load(R["_paths"]["a1"])
    for l, d in by["baseline"].items():
        if not l.endswith("__never"):
            up_days += [r["record"]["ship"]["first_upgrade_day"] for r in d.values() if r["record"]["ship"]["first_upgrade_day"]]
    real = [l for l in ab]
    t1 = [ab[l]["tier1_profit_share_median"] for l in real if ab[l]["tier1_profit_share_median"] is not None]
    nwall = [r["net_worth"] for d in by["baseline"].values() for r in d.values()]
    d10 = {l: ab[l]["extra"]["nw_day10"]["p10"] for l in real}
    hg = {l: ab[l]["extra"]["held_gain_share"]["mean"] for l in real}
    div = A["basic"]["sets"]["baseline"]["diversity"]
    top = max(div["commodity_buy_volume_share"].values())
    pol = A["analysis"]["by_policy"]
    uo = R["d1"]["analysis"]["use_over_opportunity"]
    best_uo = {t: max((v[t] for v in uo.values() if v.get(t) is not None), default=None) for t in "234"}
    dflt_uo = {l: v for l, v in uo.items() if l.endswith("default")}
    rows = [
        ("BL-ACC-01.1", "Upgrade necessity", "paired pb1/never ≤ 3.0 and ≥ 1.5", {"median_over_logics": r4(median(pb1)), "min": min(pb1), "max": max(pb1), "per_logic": dict(zip(LOGICS, pb1))},
         "flag" if not 1.5 <= median(pb1) <= 3.0 else "within"),
        ("BL-ACC-01.2", "Upgrade timing", "median first-upgrade day ≥ 3", {"median_first_upgrade_day_all_upgrading_arms": median(up_days)}, "flag" if median(up_days) < 3 else "within"),
        ("BL-ACC-01.3", "Leader margin", "best/second median ≤ 1.5", {"pb1_logics": pol["pb1"]["leader_margin"], "never_logics": pol["never"]["leader_margin"]},
         "flag" if pol["pb1"]["leader_margin"] > 1.5 else "within"),
        ("BL-ACC-01.4", "Rank dominance", "report only", {"pb1_rank1_share_best": pol["pb1"]["rank1_share_best"], "best": pol["pb1"]["order"][0]}, "report"),
        ("BL-ACC-01.5", "Viable trading logics (same policy)", "≥ 4 of 5 within 0.5 × best", {"pb1": pol["pb1"]["viable_logics_0_5"], "never": pol["never"]["viable_logics_0_5"],
                                                                                               "eager": pol["eager"]["viable_logics_0_5"]},
         "flag" if len(pol["pb1"]["viable_logics_0_5"]) < 4 else "within"),
        ("BL-ACC-01.6", "Commodity concentration", "effective number ≥ 6, top share ≤ 30%", {"effective_number": div["commodity_effective_number"], "top_share": top},
         "flag" if div["commodity_effective_number"] < 6 or top > 0.3 else "within"),
        ("BL-ACC-01.7", "Unlock use / opportunity", "best agent ≥ 0.5 per tier", {"best_agent_ratio": best_uo, "default_exploration_agents": dflt_uo},
         "flag" if any(v is not None and v < 0.5 for v in best_uo.values()) else "within"),
        ("BL-ACC-01.8", "Early-profit share", "median ≤ 0.6", {"median_over_a1_agents": r4(median(t1))}, "flag" if median(t1) > 0.6 else "within"),
        ("BL-ACC-01.9", "Loss-rounding immunity", "review if ≥ 0.8", {"not_measured_in_batch_1": True, "round_001": 0.52}, "not measured"),
        ("BL-ACC-01.10", "Insurance EV", "0.95–1.02", {"not_measured_in_batch_1": True, "round_001": 0.969}, "not measured"),
        ("BL-ACC-01.11", "Day-60 valuation", "held gain / NW ≤ 2%", {"max_mean_over_a1_agents": max(v for v in hg.values() if v is not None)},
         "flag" if max(v for v in hg.values() if v is not None) > 0.02 else "within"),
        ("BL-ACC-01.12", "Severe setbacks", "≤ 5% below start cash", {"share_below_start": r4(sum(x < START for x in nwall) / len(nwall)), "day10_p10_min": min(d10.values()),
                                                                     "day10_p10_max": max(d10.values())}, "flag" if sum(x < START for x in nwall) / len(nwall) > 0.05 else "within"),
        ("BL-ACC-01.13", "Skill gap", "deferred", {"not_measured": "no novice agent; local not in round-002"}, "deferred"),
    ]
    return [{"id": a, "name": b, "provisional_threshold": c, "observed": d, "provisional_flag": e} for a, b, c, d, e in rows]


def figures(R, out):
    f = out / "figures"
    f.mkdir(parents=True, exist_ok=True)
    A = R["a1"]["analysis"]
    cells = {(l, p): (A["ratio_vs_never"][f"{l}__{p}"]["ratio"]["median_ratio"]) for l in LOGICS for p in POLICIES[1:]}
    (f / "a1_ratio_vs_never.svg").write_text(svg.heatmap(LOGICS, POLICIES[1:], cells, "A1: net worth vs the same logic without upgrades (median paired ratio)",
                                                          "100 shared seeds. eager = immediate; pb1/pb3 = payback 1.0/3.0; wc = payback 1.0 keeping full starting cash.",
                                                          fmt=lambda v: f"×{v:.2f}"))
    ab = R["a1"]["basic"]["sets"]["baseline"]["agents"]
    rows = [(f"{l} | {p}", ab[f"{l}__{p}"]["net_worth"]) for l in LOGICS for p in POLICIES]
    (f / "a1_net_worth.svg").write_text(svg.hbox(rows, "A1: final net worth by trading logic and upgrade policy", "net worth, credits, log scale (box p25-p75, whisker p05-p95)", ref=5000, lw=210))
    fu = {(l, p): ab[f"{l}__{p}"]["first_upgrade_day"].get("median") for l in LOGICS for p in POLICIES[1:]}
    (f / "a1_first_upgrade_day.svg").write_text(svg.heatmap(LOGICS, POLICIES[1:], fu, "A1: median first-upgrade day", "n/a = no run upgraded.",
                                                             fmt=lambda v: f"day {v:g}"))
    for key, title in (("b1", "B1: capacity curve"), ("b2", "B2: tier-3/4 price")):
        S = R[key]["analysis"]
        sets = [n for n in S if n != "baseline"]
        agents = [l for l in S["baseline"]["medians"] if l != "arbitrage__never"]
        cells = {(a, n): (S[n]["vs_baseline_set"][a]["ratio"]["median_ratio"] - 1) * 100 for a in agents for n in sets}
        (f / f"{key}_vs_baseline.svg").write_text(svg.heatmap(agents, sets, cells, f"{title}: net worth vs baseline set, same agent and seed (median paired change)",
                                                              "100 shared seeds.", fmt=lambda v: f"{v:+.0f}%"))
        cells = {(a, n): S[n]["vs_anchor"][a]["ratio"]["median_ratio"] for a in agents for n in ["baseline"] + sets}
        (f / f"{key}_vs_never.svg").write_text(svg.heatmap(agents, ["baseline"] + sets, cells, f"{title}: upgrade advantage (agent / arbitrage never, median paired ratio)",
                                                           "Never-upgrade games are identical in every set (tier-1 capacity and price unchanged).", fmt=lambda v: f"×{v:.2f}"))
    for key, title in (("b1", "B1: capacity curve"), ("b2", "B2: tier-3/4 price")):
        C = R["cross_logic_vs_own_never"][key]["sets"]
        sets = list(C)
        agents = sorted(C["baseline"])
        cells = {(a, n): C[n][a]["ratio"]["median_ratio"] for a in agents for n in sets if a in C[n]}
        (f / f"{key}_vs_own_never.svg").write_text(svg.heatmap(agents, sets, cells, f"{title}: upgrade advantage per logic (vs the same logic without upgrades)",
                                                               "Median paired ratio over 100 shared seeds; never-upgrade arms from A1 (identical games).", fmt=lambda v: f"×{v:.2f}"))
    B = R["b1"]["basic"]["sets"]
    for agent in ("hybrid", "arbitrage__pb1"):
        series = [(n, [(int(d), v) for d, v in sorted(B[n]["agents"][agent]["median_net_worth_by_day"].items(), key=lambda x: int(x[0]))]) for n in B]
        (f / f"b1_trajectory_{agent.replace('__', '_')}.svg").write_text(svg.lines(series, f"B1: median net-worth estimate by day, {agent}", "day", "credits (log)"))
    D = R["d1"]["analysis"]
    rows = []
    for l in sorted(D["use_over_opportunity"]):
        rows.append((l, D["visits_per_game"][l]["share_DEF"] * 100, None))
    (f / "d1_def_visits.svg").write_text(svg.hbar(rows, "D1: share of visits to the late countries D-F", "% of all country visits", fmt=lambda v: f"{v:.1f}%", lw=260))
    rows = [(f"{l} | tier {t}", v, None) for l in sorted(D["use_over_opportunity"]) for t, v in D["use_over_opportunity"][l].items() if t in "23" and v is not None]
    (f / "d1_use_over_opportunity.svg").write_text(svg.hbar(rows, "D1: new-goods use / opportunity (tiers 2 and 3)", "ratio (1 = proportional to opportunity)",
                                                            fmt=lambda v: f"{v:.2f}", lw=300))
    return sorted(p.name for p in f.iterdir())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--stores", default=str(ROOT / "runs"))
    ap.add_argument("--d1-replay-seeds", type=int, default=100)
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    out, stores = Path(a.out), Path(a.stores)
    out.mkdir(parents=True, exist_ok=True)
    R = {"_paths": {k: str(store(stores, k)) for k in EXP}}
    bys = {}
    for k in a.only or EXP:
        st, by, agg, b = basic(store(stores, k))
        bys[k] = by
        R[k] = {"basic": b}
        if k == "a1":
            R[k]["analysis"] = a1(by, b)
        elif k in ("b1", "b2"):
            R[k]["analysis"] = setwise(by, b, k)
        elif k == "d1":
            R[k]["analysis"] = d1(by, b, store(stores, k), a.d1_replay_seeds)
    if "a1" in bys:
        R["cross_logic_vs_own_never"] = cross_logic(bys, R)
    if not a.only:
        R["bl_acc_01"] = bl_acc(R)
        R["figures"] = figures(R, out)
    R.pop("_paths")
    (out / "analysis.json").write_text(json.dumps(R, indent=1, sort_keys=True, default=str) + "\n")
    print(json.dumps({k: {"plan_id": v["basic"]["plan_id"], "counts": v["basic"]["counts"]} for k, v in R.items() if k in EXP}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
