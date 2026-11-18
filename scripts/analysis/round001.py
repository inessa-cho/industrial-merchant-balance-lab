#!/usr/bin/env python3
"""Round-001 analysis: the four approved priority experiments, read from their merged Mac stores (read-only).

    python3 scripts/analysis/round001.py OUT_DIR [--stores runs]

Writes OUT_DIR/analysis.json (every number the round report quotes) and OUT_DIR/figures/*.svg.
Reuses im_balance_lab.analysis.aggregate/evaluate (provisional thresholds, unchanged) and adds shared-seed
rankings, paired ratios, Day-60 valuation, accident-loss rates and upgrade ablations. Statistics are
deterministic (portable PCG64 bootstrap), so a rerun on any machine gives identical output.
"""
import argparse, json, math, sys
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
from im_balance_lab.analysis import aggregate, evaluate  # noqa: E402
from im_balance_lab.stats import bootstrap_ci, describe, paired  # noqa: E402
from im_balance_lab.store import Store  # noqa: E402
import svg  # noqa: E402

EXPS = {"baseline": "baseline-characterization", "op_bal_07": "op-bal-07-ship-upgrades",
        "op_bal_06": "op-bal-06-small-positions", "op_eval_04": "op-eval-04-day60-valuation"}
BASELINE_AGENTS = {"passive", "random", "local"}
r4 = lambda x: None if x is None else round(x, 4)


def load(path):
    st = Store(path, readonly=True)
    rows = [r for r in st.completed() if r["kind"] == "agent" and r["status"] == "completed"]
    by = {}
    for r in rows:
        by.setdefault(r["set_name"], {}).setdefault(r["agent_label"], {})[r["engine_seed"]] = r
    return st, by


def nw(d):
    return {s: r["net_worth"] for s, r in d.items()}


def ratio_stats(a, b, key):
    """Per-seed ratio a/b (paired): median with bootstrap CI, and the share of seeds where a > b."""
    seeds = sorted(set(a) & set(b))
    rs = [a[s] / b[s] for s in seeds if b[s] > 0]
    if not rs:
        return None
    return {"n": len(rs), "median_ratio": r4(median(rs)), "median_ratio_ci95": bootstrap_ci(rs, "median", key=("ratio",) + key),
            "a_wins_share": r4(sum(a[s] > b[s] for s in seeds) / len(seeds))}


def pair(a, b, key):
    p = paired(a, b, key=key)
    return {"n": p["n"], "mean_diff": p["diff"].get("mean"), "median_diff": p["diff"].get("median"), "mean_diff_ci95": p["mean_ci95"],
            "a_wins": p["a_wins"], "b_wins": p["b_wins"], "sign_test_p": p["sign_test_p"], "ratio": ratio_stats(a, b, key)}


def ranks(agents):
    """Shared-seed ranking: rank 1 = highest net worth on that seed (ties share the better rank)."""
    labels = sorted(agents)
    seeds = sorted(set.intersection(*(set(agents[l]) for l in labels)))
    acc = {l: [] for l in labels}
    for s in seeds:
        vals = {l: agents[l][s]["net_worth"] for l in labels}
        for l in labels:
            acc[l].append(1 + sum(v > vals[l] for v in vals.values()))
    return {"seeds": len(seeds), "agents": {l: {"mean_rank": r4(mean(v)), "median_rank": median(v), "rank1_share": r4(sum(x == 1 for x in v) / len(v)),
                                                "top3_share": r4(sum(x <= 3 for x in v) / len(v)), "worst_rank": max(v), "best_rank": min(v)}
                                            for l, v in acc.items()}}


def per_run(d):
    """Extra per-run quantities, summarized per agent."""
    out = {"cargo_share": [], "held_gain": [], "held_gain_share": [], "loss_units_per_1000_bought": [], "loss_value_per_1000_buy_volume": [],
           "accidents": [], "accidents_with_loss_share": [], "premiums": [], "compensation": [], "net_insurance": [], "units_lost": [],
           "first_upgrade_day": [], "nw_day10": [], "nw_day20": [], "nw_day30": [], "debt_max": [], "interest": [], "house": [], "car": [],
           "realized_profit": [], "commodities_traded": []}
    for r in d.values():
        rec, m = r["record"], (r["metrics"] or {}).get("run") or {}
        n = r["net_worth"]
        hg = sum((c.get("held_value_gain") or 0) for c in m.get("commodities", {}).values())
        out["cargo_share"].append(rec["components"]["cargo"] / n if n > 0 else None)
        out["held_gain"].append(hg)
        out["held_gain_share"].append(hg / n if n > 0 else None)
        act = rec["activity"]
        out["loss_units_per_1000_bought"].append(1000 * rec["accidents"]["units_lost"] / act["units_bought"] if act["units_bought"] else None)
        out["loss_value_per_1000_buy_volume"].append(1000 * m.get("loss_value_at_cost", 0) / act["buy_volume"] if act["buy_volume"] else None)
        out["accidents"].append(rec["accidents"]["count"])
        out["units_lost"].append(rec["accidents"]["units_lost"])
        out["premiums"].append(rec["insurance"]["premiums_paid"])
        out["compensation"].append(rec["insurance"]["compensation_received"])
        out["net_insurance"].append(rec["insurance"]["compensation_received"] - rec["insurance"]["premiums_paid"])
        out["first_upgrade_day"].append(rec["ship"]["first_upgrade_day"])
        daily = {row[0]: row[1] for row in m.get("daily", [])}
        for dd in (10, 20, 30):
            out[f"nw_day{dd}"].append(daily.get(dd))
        out["debt_max"].append(rec["finance"]["max_debt"])
        out["interest"].append(rec["finance"]["interest_paid"])
        out["house"].append(bool(rec["assets"]["house_held"]))
        out["car"].append(bool(rec["assets"]["car_held"]))
        out["realized_profit"].append(act["realized_trading_profit"])
        out["commodities_traded"].append(sum(1 for c in m.get("commodities", {}).values() if c["bought"]))
    res = {}
    for k, v in out.items():
        if k in ("house", "car"):
            res[k + "_share"] = r4(sum(v) / len(v)) if v else None
        else:
            dsc = describe(v)
            res[k] = {x: dsc.get(x) for x in ("n", "mean", "median", "p10", "p90")}
    return res


def agent_table(agg_set, extra):
    t = {}
    for l, a in agg_set["agents"].items():
        q = a["net_worth"]
        t[l] = {"n": a["completed"], "incomplete": a["incomplete"], "failed": a["failed"],
                "net_worth": {k: q.get(k) for k in ("mean", "median", "sd", "p05", "p10", "p25", "p75", "p90", "p95", "min", "max")},
                "median_ci95": a["net_worth_median_ci95"], "mean_ci95": a["net_worth_mean_ci95"],
                "iqr_over_median": r4((q["p75"] - q["p25"]) / q["median"]) if q.get("median") else None,
                "severe_setback_share": a["severe_setback_share"], "components_mean": a["components_mean"],
                "first_upgrade_day": {k: a["first_upgrade_day"].get(k) for k in ("n", "median", "p10", "p90")},
                "share_upgrading": a["share_upgrading"], "median_day_reaching_tier": a["median_day_reaching_tier"], "final_tier": a["final_tier"],
                "upgrade_payback_days": {k: a["upgrade_payback_days"].get(k) for k in ("n", "median", "p10", "p90")},
                "upgrades_without_measurable_gain": a["upgrades_without_measurable_gain"],
                "buy_volume_after_over_before_upgrade": {k: a["buy_volume_after_over_before_upgrade"].get(k) for k in ("n", "median")},
                "tier1_profit_share_median": a["tier1_profit_share_median"], "median_net_worth_by_day": a["median_net_worth_by_day"],
                "risk": a["risk"], "assets": a["assets"], "activity_mean": a["activity_mean"], "cargo_utilization_mean": a["cargo_utilization_mean"],
                "constrained_days_mean": a["constrained_days_mean"], "invalid_actions_mean": a["invalid_actions_mean"],
                "runtime_mean_s": a["runtime_mean_s"], "extra": extra[l]}
    return t


def experiment(key, stores):
    spec = json.loads((ROOT / "specs" / SPEC_FILE_OF[key]).read_text())
    path = stores / f"{EXPS[key]}-flip2" / "state.sqlite"
    st, by = load(path)
    agg = aggregate(st)
    ev = evaluate(agg)
    sets = {}
    for name, s in agg["sets"].items():
        extra = {l: per_run(d) for l, d in by.get(name, {}).items()}
        sets[name] = {"values": s["values"], "config_fingerprint": s["config_fingerprint"], "agents": agent_table(s, extra),
                      "ranks": ranks(by[name]) if by.get(name) else None, "diversity": s["diversity"], "economy": s["economy"],
                      "strategy": s["strategy"],
                      "comparisons": {f"{c['a']} vs {c['b']}": pair(nw(by[name][c["a"]]), nw(by[name][c["b"]]), (key, name, c["a"], c["b"]))
                                      for c in spec.get("comparisons", []) if c["a"] in by.get(name, {}) and c["b"] in by.get(name, {})}}
    base = next(iter(agg["sets"]))
    for name in list(sets)[1:]:
        sets[name]["paired_vs_baseline_set"] = {l: pair(nw(by[name][l]), nw(by[base][l]), (key, name, base, l)) for l in sorted(by.get(name, {})) if l in by[base]}
    return st, by, {"experiment_id": spec["experiment_id"], "spec_file": f"specs/{SPEC_FILE_OF[key]}", "plan_id": agg["plan_id"], "counts": st.counts(),
                    "integrity": st.integrity() or "ok", "deps": st.get_meta("deps"), "seeds": _seed_range(st), "sets": sets, "evaluation": ev}


def _seed_range(st):
    es = sorted(st.get_meta("seeds"))
    return {"count": len(es), "first": es[0], "last": es[-1], "contiguous": es == list(range(es[0], es[-1] + 1))}


SPEC_FILE_OF = {"baseline": "baseline-characterization.json", "op_bal_07": "op-bal-07-ship-upgrades.json",
                "op_bal_06": "op-bal-06-small-positions.json", "op_eval_04": "op-bal-05-op-eval-04-day60-valuation.json"}


def figures(res, by_all, out):
    f = out / "figures"
    f.mkdir(parents=True, exist_ok=True)
    b = res["baseline"]["sets"]["baseline"]
    order = sorted(b["agents"], key=lambda l: -b["agents"][l]["net_worth"]["median"])
    (f / "baseline_net_worth.svg").write_text(svg.hbox(
        [(l, b["agents"][l]["net_worth"]) for l in order], "Baseline: final net worth by agent (200 exploratory seeds)",
        "net worth, credits, log scale (box p25-p75, line median, whisker p05-p95; dashed = starting cash 5,000)", ref=5000))
    rk = b["ranks"]["agents"]
    (f / "baseline_rank.svg").write_text(svg.hbar(
        [(l, rk[l]["mean_rank"], None) for l in sorted(rk, key=lambda l: rk[l]["mean_rank"])],
        "Baseline: mean rank across shared seeds (1 = best of 14)", "mean rank (lower is better)", fmt=lambda v: f"{v:.2f}"))
    traj = []
    for l in ("hybrid", "route_optimizer", "growth", "arbitrage", "aggressive", "conservative", "diversified", "local"):
        if l in b["agents"]:
            traj.append((l, [(int(d), v) for d, v in sorted(b["agents"][l]["median_net_worth_by_day"].items(), key=lambda x: int(x[0]))]))
    (f / "baseline_trajectory.svg").write_text(svg.lines(traj, "Baseline: median net-worth estimate by day", "day", "credits (log)"))
    sh = b["diversity"]["commodity_buy_volume_share"]
    top = list(sh.items())[:15]
    (f / "baseline_commodity_share.svg").write_text(svg.hbar(
        [(c, v * 100, None) for c, v in top], "Baseline: share of buy volume by commodity (top 15, all agents)", "% of buy volume",
        fmt=lambda v: f"{v:.1f}%"))
    # OP-BAL-07: growth vs growth_noupgrade median ratio per grid cell; and growth median vs baseline cell
    e = res["op_bal_07"]["sets"]
    cash, price = [2500, 5000, 10000], [9000, 18000, 36000]
    cells = {}
    for name, s in e.items():
        v = s["values"] or {}
        c, p = v.get("start.cash", 5000), v.get("ship.t2.price", 9000)
        cmpk = "growth vs growth_noupgrade"
        if cmpk in s["comparisons"] and s["comparisons"][cmpk]["ratio"]:
            cells[(f"start cash {c:,}", f"tier-2 price {p:,}")] = (s["comparisons"][cmpk]["ratio"]["median_ratio"] - 1) * 100
    (f / "op_bal_07_upgrade_value.svg").write_text(svg.heatmap(
        [f"start cash {c:,}" for c in cash], [f"tier-2 price {p:,}" for p in price], cells,
        "OP-BAL-07: growth vs growth_noupgrade, median paired net-worth gain (%)",
        "Same trading logic, upgrades on vs off, matched seeds (60 per cell). Baseline cell = start cash 5,000 / tier-2 price 9,000.", fmt=lambda v: f"+{v:,.0f}%" if v >= 0 else f"{v:,.0f}%"))
    fu = {}
    for name, s in e.items():
        v = s["values"] or {}
        c, p = v.get("start.cash", 5000), v.get("ship.t2.price", 9000)
        g = s["agents"].get("growth", {}).get("first_upgrade_day", {})
        fu[(f"start cash {c:,}", f"tier-2 price {p:,}")] = g.get("median")
    (f / "op_bal_07_first_upgrade_day.svg").write_text(svg.heatmap(
        [f"start cash {c:,}" for c in cash], [f"tier-2 price {p:,}" for p in price], fu,
        "OP-BAL-07: growth agent, median first-upgrade day", "Day 1 = upgrade on the first day.", fmt=lambda v: f"day {v:g}"))
    # OP-BAL-06: units lost per 1000 bought, by agent, baseline vs high-risk set
    e6 = res["op_bal_06"]["sets"]
    rows = []
    for name, s in e6.items():
        for l in ("arbitrage", "inventory_optimizer", "div_frac20", "div_units3", "div_units1", "conservative", "cons_uninsured"):
            if l in s["agents"]:
                rows.append((f"{_short(s['values'])} | {l}", s["agents"][l]["extra"]["loss_units_per_1000_bought"]["mean"] or 0, None))
    (f / "op_bal_06_loss_rate.svg").write_text(svg.hbar(rows, "OP-BAL-06: units lost to accidents per 1,000 units bought",
                                                       "mean units lost per 1,000 bought (baseline: accident_p 0.04, loss_rate 0.25)", fmt=lambda v: f"{v:.1f}", lw=300))
    # OP-EVAL-04: paired difference vs arbitrage / hybrid
    e4 = res["op_eval_04"]["sets"]["baseline"]["comparisons"]
    rows = [(k, v["mean_diff"], tuple(v["mean_diff_ci95"]) if v["mean_diff_ci95"] else None) for k, v in e4.items()]
    (f / "op_eval_04_paired.svg").write_text(svg.hbar(rows, "OP-EVAL-04: Day-60 policy, paired net-worth difference (mean, 95% CI)",
                                                     "credits, a minus b on the same seed", lw=230))
    return sorted(p.name for p in f.iterdir())


def consistency(by_all):
    """Baseline-set games repeated across experiments (same agent config, engine seed, agent seed) must be identical."""
    ref = {}
    for k, by in by_all.items():
        for l, d in by.get("baseline", {}).items():
            for seed, r in d.items():
                ref.setdefault((r["agent_name"], json.dumps(r["record"]["agent"]["config"], sort_keys=True), seed, r["agent_seed"]), []).append((k, r["net_worth"]))
    shared = {key: v for key, v in ref.items() if len({e for e, _ in v}) > 1}
    bad = [key for key, v in shared.items() if len({x for _, x in v}) > 1]
    return {"shared_games": len(shared), "mismatched": len(bad), "first_mismatch": list(bad[0]) if bad else None}


def _short(values):
    if not values:
        return "baseline"
    return ", ".join(f"{k.split('.')[-1]}={v}" for k, v in sorted(values.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--stores", default=str(ROOT / "runs"))
    a = ap.parse_args()
    out, stores = Path(a.out), Path(a.stores)
    out.mkdir(parents=True, exist_ok=True)
    res, by_all = {}, {}
    for k in EXPS:
        st, by, r = experiment(k, stores)
        res[k], by_all[k] = r, by
    bb = by_all["baseline"]["baseline"]
    res["baseline"]["sets"]["baseline"]["vs_arbitrage"] = {l: pair(nw(bb[l]), nw(bb["arbitrage"]), ("baseline", "vs_arbitrage", l))
                                                           for l in sorted(bb) if l != "arbitrage"}
    res["cross_experiment_consistency"] = consistency(by_all)
    res["figures"] = figures(res, by_all, out)
    (out / "analysis.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=str) + "\n")
    print(json.dumps({k: {"plan_id": v["plan_id"], "counts": v["counts"], "integrity": v["integrity"]} for k, v in res.items() if k in EXPS}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
