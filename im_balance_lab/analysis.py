"""Aggregation, candidate evaluation (provisional thresholds) and Pareto comparison.

All statistics are computed from the store, so aggregation can run any time, including mid-experiment.
Nothing here feeds back into a running game: candidate selection happens between experiments.
"""
import json
from statistics import mean, median

from .deps import ROOT
from .stats import bootstrap_ci, describe, effective_number, hhi, paired

ACCEPT = json.loads((ROOT / "registry/acceptance_provisional.json").read_text())


def aggregate(store, comparisons=None):
    spec = store.get_meta("spec")
    sets = store.parameter_sets()
    start_cash = {}
    for ps in sets:
        start_cash[ps["name"]] = (ps["overrides"].get("start") or {}).get("cash", 5000)
    rows = list(store.completed())
    by = {}
    probes = {}
    for r in rows:
        if r["kind"] == "economy_probe":
            probes.setdefault(r["set_name"], []).append(r)
        else:
            by.setdefault(r["set_name"], {}).setdefault(r["agent_label"], []).append(r)
    from .deps import load
    im, _, _ = load()
    content = im.Content.load(im.Config.load())
    unlock = {c: content.commodities[c]["unlock_tier"] for c in content.commodity_order}
    out = {"plan_id": store.get_meta("plan_id"), "experiment_id": spec["experiment_id"], "counts": store.counts(), "sets": {}}
    for ps in sets:
        name = ps["name"]
        agents = {}
        com_vol, com_profit, com_units, countries, routes = {}, {}, {}, {}, {}
        for label, rs in sorted(by.get(name, {}).items()):
            agents[label] = _agent_summary(rs, start_cash[name], key=(name, label))
            for r in rs:
                m = (r["metrics"] or {}).get("run")
                if not m:
                    continue
                for cid, c in m["commodities"].items():
                    com_vol[cid] = com_vol.get(cid, 0) + c["buy_vol"]
                    com_profit[cid] = com_profit.get(cid, 0) + c["realized_profit"] + (c.get("held_value_gain") or 0)
                    com_units[cid] = com_units.get(cid, 0) + c["bought"]
                for k, v in m["country_visits"].items():
                    countries[k] = countries.get(k, 0) + v
                for k, v in m["routes"].items():
                    routes[k] = routes.get(k, 0) + v
        total_vol = sum(com_vol.values()) or 1
        top_route = max(routes.values()) / sum(routes.values()) if routes else None
        diversity = {
            "commodity_effective_number": effective_number(com_vol), "commodity_hhi": hhi(com_vol),
            "commodity_buy_volume_share": {c: round(v / total_vol, 4) for c, v in sorted(com_vol.items(), key=lambda x: -x[1])},
            "profit_per_slot_by_commodity": {c: round(com_profit[c] / com_units[c], 2) for c in sorted(com_units) if com_units[c]},
            "buy_volume_share_by_unlock_tier": {str(t): round(sum(v for c, v in com_vol.items() if unlock[c] == t) / total_vol, 4) for t in (1, 2, 3, 4)},
            "buy_volume_share_by_unlock_tier_in_game_tier": _tier_split(by.get(name, {})),
            "country_effective_number": effective_number(countries), "country_visits": dict(sorted(countries.items())),
            "route_effective_number": effective_number(routes), "top_route_share": round(top_route, 4) if top_route else None}
        econ = _economy(probes.get(name, []))
        out["sets"][name] = {"values": ps["values"], "config_fingerprint": ps["config_fingerprint"], "agents": agents,
                             "diversity": diversity, "economy": econ, "strategy": _strategy(agents, by.get(name, {}))}
    base = sets[0]["name"]
    for ps in sets[1:]:
        out["sets"][ps["name"]]["paired_vs_baseline"] = {
            label: paired(_nw_by_seed(by[ps["name"]][label]), _nw_by_seed(by.get(base, {}).get(label, [])), key=(ps["name"], base, label))
            for label in sorted(by.get(ps["name"], {})) if label in by.get(base, {})}
    comps = comparisons if comparisons is not None else spec.get("comparisons", [])
    for ps in sets:
        b = by.get(ps["name"], {})
        out["sets"][ps["name"]]["comparisons"] = [{"a": c["a"], "b": c["b"], **paired(_nw_by_seed(b.get(c["a"], [])), _nw_by_seed(b.get(c["b"], [])),
                                                    key=(ps["name"], c["a"], c["b"]))} for c in comps]
    return out


def _tier_split(rows_by_label):
    """For each game tier, the share of buy volume going to commodities of each unlock tier (OP-BAL-03)."""
    acc = {}
    for rs in rows_by_label.values():
        for r in rs:
            m = (r["metrics"] or {}).get("run") or {}
            for k, v in m.get("buy_volume_by_game_tier_and_unlock_tier", {}).items():
                gt, ut = k.split("/")
                acc.setdefault(gt, {}).setdefault(ut, 0.0)
                acc[gt][ut] += v
    return {gt: {ut: round(v / sum(d.values()), 4) for ut, v in sorted(d.items())} for gt, d in sorted(acc.items()) if sum(d.values())}


def _nw_by_seed(rs):
    return {(r["engine_seed"], r["record"]["balance_lab"]["rep"]): r["net_worth"] for r in rs if r["status"] == "completed"}


def _agent_summary(rs, start_cash, key):
    done = [r for r in rs if r["status"] == "completed"]
    nw = [r["net_worth"] for r in done]
    rec = [r["record"] for r in done]
    met = [r["metrics"]["run"] for r in done if r["metrics"] and r["metrics"].get("run")]
    tier_day = {t: [next((d for d, tt in m["upgrade_days"] if tt >= t), None) for m in met] for t in (2, 3, 4)}
    daily = [m["daily"] for m in met if m.get("daily")]
    traj = {}
    for d in (5, 10, 20, 30, 40, 50, 60):
        vals = [row[1] for dl in daily for row in dl if row[0] == d]
        if vals:
            traj[str(d)] = round(median(vals), 1)
    payback, vol_ratio = [], []
    for r, m in zip(done, met):
        dl = {row[0]: row for row in m.get("daily", [])}
        for up in r["record"]["ship"]["upgrades"]:
            d = up["day"]
            before = [dl[x][1] - dl[x - 1][1] for x in range(max(2, d - 3), d) if x in dl and x - 1 in dl]
            after = [dl[x][1] - dl[x - 1][1] for x in range(d + 1, d + 4) if x in dl and x - 1 in dl]
            if after and before:
                gain = sum(after) / len(after) - sum(before) / len(before)
                payback.append(round(up["cost"] / gain, 2) if gain > 0 else None)
            vb = [dl[x][5] for x in range(max(1, d - 3), d) if x in dl and len(dl[x]) > 5]
            va = [dl[x][5] for x in range(d + 1, d + 4) if x in dl and len(dl[x]) > 5]
            if vb and va and sum(vb) > 0:
                vol_ratio.append(round((sum(va) / len(va)) / (sum(vb) / len(vb)), 3))
    pt = [m["realized_profit_by_tier"] for m in met]
    tier1_share = [p["1"] / sum(p.values()) for p in pt if sum(p.values()) > 0]
    return {
        "games": len(rs), "completed": len(done), "incomplete": sum(r["status"] == "incomplete" for r in rs),
        "failed": sum(r["status"] == "failed" for r in rs),
        "net_worth": describe(nw), "net_worth_mean_ci95": bootstrap_ci(nw, "mean", key=key + ("mean",)),
        "net_worth_median_ci95": bootstrap_ci(nw, "median", key=key + ("median",)),
        "components_mean": {k: round(mean(x["components"][k] for x in rec), 1) for k in ("cash", "cargo", "house", "car", "ship", "debt")} if rec else None,
        "severe_setback_share": round(sum(x < start_cash for x in nw) / len(nw), 4) if nw else None,
        "constrained_days_mean": round(mean(m["constrained_days"] for m in met), 2) if met else None,
        "first_upgrade_day": describe([x["ship"]["first_upgrade_day"] for x in rec if x["ship"]["first_upgrade_day"]]),
        "share_upgrading": round(sum(bool(x["ship"]["upgrades"]) for x in rec) / len(rec), 4) if rec else None,
        "median_day_reaching_tier": {str(t): (median([v for v in vs if v]) if any(vs) else None) for t, vs in tier_day.items()},
        "final_tier": _count(x["ship"]["final_tier"] for x in rec),
        "median_net_worth_by_day": traj,
        "tier1_profit_share_median": round(median(tier1_share), 4) if tier1_share else None,
        "upgrade_payback_days": describe([x for x in payback if x is not None]),
        "upgrades_without_measurable_gain": sum(x is None for x in payback),
        "buy_volume_after_over_before_upgrade": describe(vol_ratio),
        "activity_mean": {k: round(mean(x["activity"][k] for x in rec), 2) for k in ("actions", "buys", "sells", "moves", "units_bought", "buy_volume", "realized_trading_profit")} if rec else None,
        "cargo_utilization_mean": round(mean(x["activity"]["mean_end_of_day_cargo_utilization"] for x in rec), 4) if rec else None,
        "risk": {"max_debt_mean": round(mean(x["finance"]["max_debt"] for x in rec), 1) if rec else None,
                 "interest_mean": round(mean(x["finance"]["interest_paid"] for x in rec), 1) if rec else None,
                 "premiums_mean": round(mean(x["insurance"]["premiums_paid"] for x in rec), 1) if rec else None,
                 "compensation_mean": round(mean(x["insurance"]["compensation_received"] for x in rec), 1) if rec else None,
                 "accidents_mean": round(mean(x["accidents"]["count"] for x in rec), 2) if rec else None,
                 "units_lost_mean": round(mean(x["accidents"]["units_lost"] for x in rec), 2) if rec else None,
                 "loss_value_mean": round(mean(m["loss_value_at_cost"] for m in met), 1) if met else None},
        "assets": {"house_share": round(sum(bool(x["assets"]["house_held"]) for x in rec) / len(rec), 4) if rec else None,
                   "car_share": round(sum(bool(x["assets"]["car_held"]) for x in rec) / len(rec), 4) if rec else None},
        "invalid_actions_mean": round(mean(x["invalid_actions"]["total"] for x in rec), 2) if rec else None,
        "final_cargo_value_mean": round(mean(x["components"]["cargo"] for x in rec), 1) if rec else None,
        "runtime_mean_s": round(mean(r["runtime"] for r in rs), 4) if rs else None,
    }


def _count(xs):
    d = {}
    for x in xs:
        d[str(x)] = d.get(str(x), 0) + 1
    return dict(sorted(d.items()))


def _economy(probes):
    ms = [p["metrics"]["economy"] for p in probes if p["metrics"] and p["metrics"].get("economy")]
    if not ms:
        return None
    avg = lambda f: round(mean(v for v in (f(m) for m in ms) if v is not None), 6) if any(f(m) is not None for m in ms) else None
    out = {"probes": len(ms),
           "upper_bound_saturation": avg(lambda m: m["bound_saturation"]["upper_share"]),
           "lower_bound_saturation": avg(lambda m: m["bound_saturation"]["lower_share"]),
           "country_price_dispersion_cv": avg(lambda m: m["country_price_dispersion_cv_mean"]),
           "best_spread_by_tier": {t: avg(lambda m, t=t: m["best_spread_by_tier_mean"][t]) for t in ("1", "2", "3", "4")},
           "abs_direct_effect": avg(lambda m: m["abs_direct_effect_mean"]), "abs_supply_chain_effect": avg(lambda m: m["abs_supply_chain_effect_mean"]),
           "abs_residual_daily_move": avg(lambda m: m["abs_residual_daily_move_mean"]),
           "inventory_ratio": avg(lambda m: m["inventory_ratio_mean"]), "zero_inventory_share": avg(lambda m: m["zero_inventory_share"])}
    if ms[0].get("news_reader"):
        out["news_reader"] = {"detection_rate": avg(lambda m: m["news_reader"]["detection_rate"]),
                              "direction_accuracy_when_detected": avg(lambda m: m["news_reader"]["direction_accuracy_when_detected"]),
                              "spurious_per_episode": avg(lambda m: m["news_reader"]["spurious"] / 60)}
    return out


def _strategy(agents, rows_by_label):
    base = set(ACCEPT["baseline_agents"])
    meds = {l: a["net_worth"].get("median") for l, a in agents.items() if a["net_worth"].get("n")}
    real = {l: m for l, m in meds.items() if rows_by_label[l][0]["agent_name"] not in base}
    if not real:
        return {}
    order = sorted(real.items(), key=lambda x: -x[1])
    best, second = order[0], (order[1] if len(order) > 1 else None)
    frac = ACCEPT["thresholds"]["viable_fraction"]["value"]
    viable = [l for l, m in real.items() if m >= frac * best[1]]
    exp, inexp = ACCEPT["experienced_agent"], ACCEPT["inexperienced_agent"]
    ups = [agents[l]["first_upgrade_day"].get("median") for l in ACCEPT["upgrade_agents"] if l in agents and agents[l]["first_upgrade_day"].get("n")]
    t1 = [agents[l]["tier1_profit_share_median"] for l in real if agents[l]["tier1_profit_share_median"] is not None]
    setbacks = [r["net_worth"] for l in real for r in rows_by_label.get(l, []) if r["status"] == "completed"]
    sb = [agents[l]["severe_setback_share"] for l in real if agents[l]["severe_setback_share"] is not None]
    wins = None
    if second:
        a, b = _nw_by_seed(rows_by_label[best[0]]), _nw_by_seed(rows_by_label[second[0]])
        common = set(a) & set(b)
        wins = round(sum(a[s] > b[s] for s in common) / len(common), 4) if common else None
    return {"best_agent": best[0], "best_median": best[1], "second_agent": second[0] if second else None,
            "best_to_second_median_ratio": round(best[1] / second[1], 4) if second and second[1] > 0 else None,
            "best_beats_second_share": wins, "viable_strategies": len(viable), "viable_agents": sorted(viable),
            "experienced_to_inexperienced_ratio": round(meds[exp] / meds[inexp], 4) if exp in meds and inexp in meds and meds[inexp] > 0 else None,
            "first_upgrade_day_median": median(ups) if ups else None,
            "tier1_profit_share": round(median(t1), 4) if t1 else None,
            "severe_setback_share": round(mean(sb), 4) if sb else None,
            "non_baseline_runs": len(setbacks)}


def evaluate(agg, thresholds=None):
    """Indicator values and provisional pass/fail per parameter set, plus a Pareto front."""
    th = {k: v["value"] for k, v in ACCEPT["thresholds"].items()}
    th.update(thresholds or {})
    rows = {}
    for name, s in agg["sets"].items():
        st, dv, ec = s.get("strategy") or {}, s["diversity"], s.get("economy") or {}
        ind = {"viable_strategies": st.get("viable_strategies"), "best_to_second_median_ratio": st.get("best_to_second_median_ratio"),
               "experienced_to_inexperienced_ratio": st.get("experienced_to_inexperienced_ratio"),
               "first_upgrade_day_median": st.get("first_upgrade_day_median"), "tier1_profit_share": st.get("tier1_profit_share"),
               "severe_setback_share": st.get("severe_setback_share"), "commodity_effective_number": dv.get("commodity_effective_number"),
               "country_effective_number": dv.get("country_effective_number"), "upper_bound_saturation": ec.get("upper_bound_saturation")}
        checks = {
            "viable_strategies_min": _cmp(ind["viable_strategies"], ">=", th["viable_strategies_min"]),
            "best_to_second_median_ratio_max": _cmp(ind["best_to_second_median_ratio"], "<=", th["best_to_second_median_ratio_max"]),
            "experienced_to_inexperienced_ratio": _cmp(ind["experienced_to_inexperienced_ratio"], "within", th["experienced_to_inexperienced_ratio"]),
            "first_upgrade_day_median_min": _cmp(ind["first_upgrade_day_median"], ">=", th["first_upgrade_day_median_min"]),
            "tier1_profit_share_max": _cmp(ind["tier1_profit_share"], "<=", th["tier1_profit_share_max"]),
            "severe_setback_share_max": _cmp(ind["severe_setback_share"], "<=", th["severe_setback_share_max"]),
            "commodity_effective_number_min": _cmp(ind["commodity_effective_number"], ">=", th["commodity_effective_number_min"]),
            "country_effective_number_min": _cmp(ind["country_effective_number"], ">=", th["country_effective_number_min"]),
            "upper_bound_saturation_max": _cmp(ind["upper_bound_saturation"], "<=", th["upper_bound_saturation_max"])}
        rows[name] = {"indicators": ind, "provisional_checks": checks,
                      "provisional_pass_count": sum(v is True for v in checks.values()), "checks_evaluated": sum(v is not None for v in checks.values())}
    objs = ACCEPT["pareto_objectives"]
    front = [n for n in rows if not any(_dominates(rows[m]["indicators"], rows[n]["indicators"], objs) for m in rows if m != n)]
    return {"status": "provisional thresholds (BALANCING_PROTOCOL §6 open); human review required", "thresholds": th,
            "sets": rows, "pareto_objectives": objs, "pareto_front": front}


def _cmp(v, op, t):
    if v is None:
        return None
    if op == ">=":
        return v >= t
    if op == "<=":
        return v <= t
    return t[0] <= v <= t[1]


def _dominates(a, b, objs):
    better = False
    for o in objs:
        x, y = a.get(o["metric"]), b.get(o["metric"])
        if x is None or y is None:
            return False
        if o["direction"] == "min":
            x, y = -x, -y
        if x < y:
            return False
        better |= x > y
    return better
