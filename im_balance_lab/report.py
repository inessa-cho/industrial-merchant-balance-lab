"""Exports: portable JSONL records, CSV/JSON aggregates, a Markdown report, and a BALANCING_PROTOCOL round directory."""
import csv, io, json, os, tempfile
from pathlib import Path

from . import BALANCE_LAB_VERSION
from .deps import balance_lab_commit
from .spec import question_text


def atomic_write(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def export(store, agg, ev, out):
    out = Path(out)
    spec = store.get_meta("spec")
    lines = [json.dumps({"run_id": r["run_id"], "kind": r["kind"], "set_name": r["set_name"], "agent_label": r["agent_label"],
                         "engine_seed": r["engine_seed"], "agent_seed": r["agent_seed"], "status": r["status"], "record": r["record"],
                         "metrics": r["metrics"]}, sort_keys=True, separators=(",", ":")) for r in store.completed()]
    atomic_write(out / "runs.jsonl", "\n".join(lines) + ("\n" if lines else ""))
    atomic_write(out / "aggregate.json", json.dumps(agg, indent=1, sort_keys=True))
    atomic_write(out / "evaluation.json", json.dumps(ev, indent=1, sort_keys=True))
    atomic_write(out / "failures.json", json.dumps(store.failures(), indent=1))
    manifest = {"experiment_id": spec["experiment_id"], "spec_version": spec["version"], "plan_id": store.get_meta("plan_id"),
                "balance_lab_version": BALANCE_LAB_VERSION, "balance_lab_commit": balance_lab_commit(), "deps": store.get_meta("deps"),
                "seeds": store.get_meta("seeds"), "agents": store.get_meta("agents"), "parameter_sets": store.parameter_sets(),
                "rejected_sets": store.get_meta("rejected_sets"), "counts": store.counts(), "question": spec["question"],
                "question_definitions": question_text(spec["question"]["refs"])}
    atomic_write(out / "manifest.json", json.dumps(manifest, indent=1, sort_keys=True))
    atomic_write(out / "agents.csv", agents_csv(agg))
    atomic_write(out / "sets.csv", sets_csv(agg, ev))
    atomic_write(out / "report.md", markdown(spec, agg, ev, manifest))
    return out


def agents_csv(agg):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["set", "agent", "games", "completed", "nw_median", "nw_mean", "nw_mean_ci_lo", "nw_mean_ci_hi", "nw_sd", "nw_p05", "nw_p95",
                "first_upgrade_day_median", "final_tier", "severe_setback_share", "loss_value_mean", "premiums_mean", "max_debt_mean", "moves_mean"])
    for s, d in agg["sets"].items():
        for a, x in d["agents"].items():
            nw, ci = x["net_worth"], x["net_worth_mean_ci95"] or [None, None]
            w.writerow([s, a, x["games"], x["completed"], nw.get("median"), nw.get("mean"), ci[0], ci[1], nw.get("sd"), nw.get("p05"), nw.get("p95"),
                        x["first_upgrade_day"].get("median"), json.dumps(x["final_tier"]), x["severe_setback_share"], x["risk"]["loss_value_mean"],
                        x["risk"]["premiums_mean"], x["risk"]["max_debt_mean"], (x["activity_mean"] or {}).get("moves")])
    return buf.getvalue()


def sets_csv(agg, ev):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    keys = list(next(iter(ev["sets"].values()))["indicators"]) if ev["sets"] else []
    w.writerow(["set", "values"] + keys + ["provisional_pass", "checks", "pareto"])
    for s, e in ev["sets"].items():
        w.writerow([s, json.dumps(agg["sets"][s]["values"], sort_keys=True)] + [e["indicators"][k] for k in keys] +
                   [e["provisional_pass_count"], e["checks_evaluated"], s in ev["pareto_front"]])
    return buf.getvalue()


def markdown(spec, agg, ev, man):
    L = [f"# {spec['experiment_id']} (v{spec['version']}, {spec['kind']})", "",
         f"**Question:** {spec['question']['text']}", ""]
    for ref, txt in man["question_definitions"].items():
        L.append(f"- {ref} (register text): {txt}")
    L += ["", f"Plan `{man['plan_id']}`. Engine `{man['deps']['engine']['commit']}` {man['deps']['engine']['version']}, Agent Lab "
          f"`{man['deps']['agent_lab']['commit']}` {man['deps']['agent_lab']['version']}, Balance Lab {man['balance_lab_version']} "
          f"`{man['balance_lab_commit']}`. Seeds: {man['seeds'][0]}..{man['seeds'][-1]} ({len(man['seeds'])}). Runs: {json.dumps(man['counts'])}.", "",
          "Exploratory evidence only unless this experiment's kind is `confirmation` on held-out seeds. Thresholds are provisional.", ""]
    L += ["## Parameter sets", "", "| Set | Values | Viable strategies | Best/second | First upgrade day | Commodity eff. N | Severe setbacks | Pareto |",
          "|---|---|---|---|---|---|---|---|"]
    for s, e in ev["sets"].items():
        i = e["indicators"]
        L.append(f"| {s} | `{json.dumps(agg['sets'][s]['values'], sort_keys=True)}` | {i['viable_strategies']} | {i['best_to_second_median_ratio']} | "
                 f"{i['first_upgrade_day_median']} | {i['commodity_effective_number']} | {i['severe_setback_share']} | {'yes' if s in ev['pareto_front'] else ''} |")
    for s, d in agg["sets"].items():
        L += ["", f"## {s}", "", "| Agent | n | Median NW | Mean NW (95% CI) | P05 | P95 | First upgrade | Final tier | Loss value | Setbacks |", "|---|---|---|---|---|---|---|---|---|---|"]
        for a, x in d["agents"].items():
            nw, ci = x["net_worth"], x["net_worth_mean_ci95"]
            L.append(f"| {a} | {x['completed']}/{x['games']} | {_f(nw.get('median'))} | {_f(nw.get('mean'))} ({_f(ci[0]) if ci else '-'}..{_f(ci[1]) if ci else '-'}) | "
                     f"{_f(nw.get('p05'))} | {_f(nw.get('p95'))} | {x['first_upgrade_day'].get('median', '-')} | {json.dumps(x['final_tier'])} | "
                     f"{_f(x['risk']['loss_value_mean'])} | {x['severe_setback_share']} |")
        if d.get("paired_vs_baseline"):
            L += ["", "Paired vs baseline (same engine and agent seeds): " + "; ".join(
                f"{a} {_f(p['diff'].get('median'))} ({p['a_wins']}-{p['b_wins']}, p={p['sign_test_p']})" for a, p in d["paired_vs_baseline"].items())]
        for c in d.get("comparisons", []):
            L.append(f"- {c['a']} − {c['b']}: median {_f(c['diff'].get('median'))}, mean CI {c['mean_ci95']}, {c['a_wins']}-{c['b_wins']}, p={c['sign_test_p']}")
        if d.get("economy"):
            L += ["", "Economy probe: " + json.dumps(d["economy"], sort_keys=True)]
        L += ["", "Diversity: " + json.dumps({k: v for k, v in d["diversity"].items() if k not in ("commodity_buy_volume_share", "profit_per_slot_by_commodity", "country_visits")}, sort_keys=True)]
    return "\n".join(L) + "\n"


def _f(x):
    return "-" if x is None else f"{x:,.0f}" if abs(x) >= 100 else f"{x:.3g}"


def write_round(store, agg, ev, round_dir, hypothesis, previous="none", rationale="", decision="none (evidence only; human review required)"):
    """Write an immutable BALANCING_PROTOCOL round directory (refuses to overwrite)."""
    d = Path(round_dir)
    if d.exists():
        raise FileExistsError(f"{d} exists: completed rounds are immutable (EXPERIMENT_RECORD_FORMAT §3)")
    export(store, agg, ev, d / "results")
    spec = store.get_meta("spec")
    sets = store.parameter_sets()
    atomic_write(d / "params.json", json.dumps(sets, indent=1, sort_keys=True))
    atomic_write(d / "params_diff.json", json.dumps({s["name"]: s["values"] for s in sets[1:]}, indent=1, sort_keys=True))
    man = json.loads((d / "results/manifest.json").read_text())
    atomic_write(d / "manifest.json", json.dumps({**man, "round_id": d.name, "previous_round": previous}, indent=1, sort_keys=True))
    atomic_write(d / "summary.json", json.dumps({"evaluation": ev, "sets": {k: {"strategy": v["strategy"], "diversity": v["diversity"], "economy": v["economy"]}
                                                                         for k, v in agg["sets"].items()}}, indent=1, sort_keys=True))
    atomic_write(d / "README.md", f"# {d.name}\n\n- Previous round: {previous}\n- Hypothesis: {hypothesis}\n- Rationale: {rationale}\n- Decision: {decision}\n\n"
                 + (d / "results/report.md").read_text())
    return d
