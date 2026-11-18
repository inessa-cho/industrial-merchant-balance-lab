"""Privileged experiment instrumentation (harness side only).

Instruments are passed to Agent Lab's ``run_game(..., instrument=...)``: they are called with the engine Game
after each day ends, may use DiagnosticAccess, and their output is stored in the run record. Agents never see
them (Agent Lab INFORMATION_CONTRACT). Output is compact and aggregated per run; no full traces are kept.

``RunInstrument``     per agent run: daily net-worth estimate, cash/debt/tier, constrained days, and at the end
                      per-commodity trading, country and route counts, upgrade timing, accident loss value.
``EconomyInstrument`` per (parameter set, engine seed) probe with the passive agent: price bounds saturation,
                      country dispersion, news and supply-chain moves, inventory availability, spreads by tier,
                      and the generic news reader's agreement with the hidden effects (reader quality only).
Prices do not depend on player actions, so economy metrics are computed once per seed, not per agent.
"""
from fractions import Fraction

TIER_OF = lambda d: 1 if d <= 30 else 2 if d <= 40 else 3 if d <= 50 else 4


def _open_mean_prices(game):
    """Mean local price per commodity over currently open markets (deci-credits) - the V_cargo basis."""
    sums = {}
    for key, mk in game.s["markets"].items():
        cid = key.split("/")[1]
        a = sums.setdefault(cid, [0, 0])
        a[0] += mk["price"]
        a[1] += 1
    return {cid: s / n for cid, (s, n) in sums.items()}


class RunInstrument:
    def __init__(self, store_daily=True):
        self.store_daily = store_daily
        self.daily = []
        self.constrained_days = 0

    def __call__(self, game, day):
        s = game.s
        means = _open_mean_prices(game)
        cargo = sum(h["qty"] * means.get(cid, float(Fraction(h["avg"]))) for cid, h in s["cargo"].items())
        house = s["house"]["purchase_price"] if s["house"] else 0
        nw = s["cash"] + cargo + game.ship_value(final=game.is_finished()) + game.car_value(final=game.is_finished()) + house - game.debt_total()
        here = [mk["price"] for k, mk in s["markets"].items() if k.startswith(s["country"] + "/")]
        constrained = not s["cargo"] and (not here or s["cash"] < min(here))
        self.constrained_days += constrained
        if self.store_daily:
            self.daily.append([day, round(nw / 10, 1), round(s["cash"] / 10, 1), round(game.debt_total() / 10, 1), s["ship"]["tier"]])
        if not game.is_finished():
            return None
        return self._final(game)

    def _final(self, game):
        tx = game.s["transactions"]
        com, countries, routes, by_tier, upgrades, losses = {}, {}, {}, {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}, [], {"value": 0.0, "by_commodity": {}}
        avg = {}
        unlock = {c: game.content.commodities[c]["unlock_tier"] for c in game.content.commodity_order}
        vol_day, vol_tiers = {}, {}
        for t in tx:
            k = t["type"]
            if k in ("buy", "sell"):
                c = com.setdefault(t["commodity"], {"bought": 0, "sold": 0, "buy_vol": 0, "sell_vol": 0, "profit": 0.0})
                q, tot = t["quantity"], t["total"]
                if k == "buy":
                    vol_day[t["day"]] = vol_day.get(t["day"], 0) + tot
                    key = f"{TIER_OF(t['day'])}/{unlock[t['commodity']]}"       # game tier / commodity unlock tier
                    vol_tiers[key] = vol_tiers.get(key, 0) + tot
                    held = avg.get(t["commodity"], [0, Fraction(0)])
                    avg[t["commodity"]] = [held[0] + q, (held[0] * held[1] + tot) / (held[0] + q)]
                    c["bought"] += q
                    c["buy_vol"] += tot
                else:
                    a = avg.get(t["commodity"], [q, Fraction(t["price"])])
                    p = float(tot - q * a[1])
                    c["profit"] += p
                    by_tier[TIER_OF(t["day"])] += p
                    a[0] -= q
                    c["sold"] += q
                    c["sell_vol"] += tot
            elif k == "travel":
                countries[t["destination"]] = countries.get(t["destination"], 0) + 1
                r = f"{t['origin']}>{t['destination']}"
                routes[r] = routes.get(r, 0) + 1
                for cid, n in (t["lost"] or {}).items():
                    a = avg.get(cid)
                    v = float(n * a[1]) if a else 0.0
                    if a:
                        a[0] -= n
                    losses["value"] += v
                    losses["by_commodity"][cid] = losses["by_commodity"].get(cid, 0) + n
            elif k == "upgrade_ship":
                upgrades.append([t["day"], t["to_tier"]])
        final = game.final_report()
        for line in final["cargo"]:                      # value still-held cargo at the scoring mean
            c = com.setdefault(line["commodity"], {"bought": 0, "sold": 0, "buy_vol": 0, "sell_vol": 0, "profit": 0.0})
            a = avg.get(line["commodity"])
            c["held_value_gain"] = round(line["value"] - float(line["quantity"] * a[1]) / 10, 1) if a else None
        out = {"commodities": {cid: {"bought": v["bought"], "sold": v["sold"], "buy_vol": round(v["buy_vol"] / 10, 1),
                                     "sell_vol": round(v["sell_vol"] / 10, 1), "realized_profit": round(v["profit"] / 10, 1),
                                     **({"held_value_gain": v["held_value_gain"]} if "held_value_gain" in v else {})}
                               for cid, v in sorted(com.items())},
               "country_visits": dict(sorted(countries.items())), "routes": dict(sorted(routes.items())),
               "realized_profit_by_tier": {str(k): round(v / 10, 1) for k, v in by_tier.items()},
               "upgrade_days": upgrades, "loss_value_at_cost": round(losses["value"] / 10, 1), "units_lost_by_commodity": losses["by_commodity"],
               "constrained_days": self.constrained_days,
               "buy_volume_by_game_tier_and_unlock_tier": {k: round(v / 10, 1) for k, v in sorted(vol_tiers.items())}}
        if self.store_daily:
            for row in self.daily:                        # [day, net worth estimate, cash, debt, ship tier, buy volume that day]
                row.append(round(vol_day.get(row[0], 0) / 10, 1))
            out["daily"] = self.daily
        return out


class EconomyInstrument:
    def __init__(self, public, news_reader_cls=None):
        self.public = public
        self.reader = news_reader_cls(public) if news_reader_cls else None

    def __call__(self, game, day):
        if not game.is_finished():
            return None
        from industrial_merchant import DiagnosticAccess
        hist = DiagnosticAccess(game).price_history()
        econ = game.config["economy"]
        L, U = econ["price_bounds"]["L"], econ["price_bounds"]["U"]
        ct = game.content
        sat = [0, 0, 0]
        disp, spread = [], {1: [], 2: [], 3: [], 4: []}
        news_move, chain_move, noise_move = [], [], []
        inv_ratio, zero_inv = [], [0, 0]
        prev = {c: ct.commodities[c]["base_price"] for c in ct.commodity_order}
        reader = {"agree": 0, "disagree": 0, "missed": 0, "spurious": 0}
        for h in hist:
            ep = ct.episodes[h["episode_id"]]
            d = {c: r for c, r, _ in ep["effects"]}
            for c in ct.commodity_order:
                p0 = ct.commodities[c]["base_price"]
                p = h["ref"][c]
                sat[0] += abs(p - L * p0) < 1e-9
                sat[1] += abs(p - U * p0) < 1e-9
                sat[2] += 1
                s_c = sum(w * d.get(j, 0.0) for j, w in ct.weights.get(c, ()))
                move = p / prev[c] - 1
                if c in d:
                    news_move.append(abs(d[c]))
                if s_c:
                    chain_move.append(abs(s_c))
                noise_move.append(abs(move - d.get(c, 0.0) - s_c))
                prev[c] = p
            by_c = {}
            for key, price in h["local"].items():
                by_c.setdefault(key.split("/")[1], []).append(price)
                b = ct.markets[key]["base_stock"]
                q = h["inventory"][key]
                if b:
                    inv_ratio.append(q / b)
                zero_inv[0] += q == 0
                zero_inv[1] += 1
            for c, ps in by_c.items():
                if len(ps) >= 2:
                    m = sum(ps) / len(ps)
                    disp.append((sum((x - m) ** 2 for x in ps) / len(ps)) ** 0.5 / m)
                    spread[TIER_OF(h["day"])].append(max(ps) / min(ps) - 1)
            if self.reader:
                sig = self.reader.analyze({"headline": ep["headline"], "body": ep["body"]})
                for c, r in d.items():
                    s = sig.get(c, {}).get("score", 0)
                    reader["missed" if s == 0 else "agree" if (s > 0) == (r > 0) else "disagree"] += 1
                reader["spurious"] += sum(1 for c in sig if c not in d)
        mean = lambda xs: round(sum(xs) / len(xs), 6) if xs else None
        out = {"bound_saturation": {"lower_share": round(sat[0] / sat[2], 6), "upper_share": round(sat[1] / sat[2], 6)},
               "country_price_dispersion_cv_mean": mean(disp),
               "best_spread_by_tier_mean": {str(t): mean(v) for t, v in spread.items()},
               "abs_direct_effect_mean": mean(news_move), "abs_supply_chain_effect_mean": mean(chain_move),
               "abs_residual_daily_move_mean": mean(noise_move),
               "inventory_ratio_mean": mean(inv_ratio), "zero_inventory_share": round(zero_inv[0] / zero_inv[1], 6) if zero_inv[1] else None,
               "final_ref_price_ratio": {c: round(hist[-1]["ref"][c] / ct.commodities[c]["base_price"], 4) for c in ct.commodity_order}}
        if self.reader:
            n = reader["agree"] + reader["disagree"] + reader["missed"]
            out["news_reader"] = {**reader, "direct_effects": n, "direction_accuracy_when_detected":
                                  round(reader["agree"] / (reader["agree"] + reader["disagree"]), 4) if reader["agree"] + reader["disagree"] else None,
                                  "detection_rate": round((reader["agree"] + reader["disagree"]) / n, 4) if n else None}
        return out
