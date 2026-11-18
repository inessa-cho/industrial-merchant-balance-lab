"""Experiment specifications and deterministic plan generation.

The same spec (and pinned dependencies) always yields the same parameter sets, planned runs, order and run ids.

run_id = "r-" + SHA-256(canonical JSON of {engine commit, agent-lab commit, engine source and config fingerprints,
         agent name, version and full config, engine seed, agent seed, run kind})[:24]
so a run id identifies one simulated game exactly, independent of the experiment that schedules it.
"""
import hashlib, itertools, json
from pathlib import Path

from . import SPEC_SCHEMA_VERSION, params
from .deps import LOCK, ROOT, load

PROBE_LABEL = "__economy_probe__"
DEFAULTS = {"agent_seed_policy": "per_label_and_engine_seed", "repetitions": 1, "metrics": ["core", "progression", "diversity", "risk", "economy", "news_reader"],
            "instrumentation": {"run": True, "economy_probe": True, "trace_run_indices": []},
            "retry": {"max_attempts": 2}, "retention": {"store_records": True, "store_daily": True, "keep_traces": False},
            "completion": {"min_completion_rate": 1.0}, "comparisons": []}


class SpecError(ValueError):
    pass


def canonical(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def sha(o):
    return hashlib.sha256(canonical(o).encode()).hexdigest()


def load_spec(path_or_dict):
    spec = json.loads(Path(path_or_dict).read_text()) if not isinstance(path_or_dict, dict) else json.loads(json.dumps(path_or_dict))
    validate_spec(spec)
    out = {**json.loads(json.dumps(DEFAULTS)), **spec}
    for k in ("instrumentation", "retry", "retention", "completion"):
        out[k] = {**DEFAULTS[k], **spec.get(k, {})}
    return out


def validate_spec(spec):
    im, al, meta = load()
    sch = json.loads((ROOT / "schemas/experiment_spec.schema.json").read_text())
    errs = im.schema.errors(spec, sch) if hasattr(im, "schema") else __import__("industrial_merchant.schema").schema.errors(spec, sch)
    if errs:
        raise SpecError("spec schema errors:\n  " + "\n  ".join(errs[:15]))
    dep = spec.get("dependencies")
    if dep and (dep.get("engine_commit") not in (None, LOCK["engine"]["commit"]) or dep.get("agent_lab_commit") not in (None, LOCK["agent_lab"]["commit"])):
        raise SpecError("spec dependencies differ from deps.lock.json")
    names = set(al.registry.names())
    for a in _agent_specs(spec):
        if a["name"] not in names:
            raise SpecError(f"unknown agent {a['name']!r}")
    reg = params.params_by_id()
    d = spec["design"]
    for pid in ([d.get("parameter")] if d.get("parameter") else []) + list(d.get("factors", {})) + d.get("parameters", []) + d.get("group", []):
        if pid not in reg:
            raise SpecError(f"unknown parameter {pid!r}")


def _agent_specs(spec):
    from .deps import load as _l
    _, al, _ = _l()
    a = spec["agents"]
    if a == "all":
        a = builtin_agents()
    out = []
    for x in a:
        x = {"name": x} if isinstance(x, str) else x
        out.append({"name": x["name"], "label": x.get("label", x["name"]), "config": x.get("config") or {}})
    labels = [x["label"] for x in out]
    if len(labels) != len(set(labels)) or PROBE_LABEL in labels:
        raise SpecError("agent labels must be unique")
    return out


def builtin_agents():
    """The approved Agent Lab portfolio only (classes defined in im_agent_lab.agents), so "all" never depends on
    agents registered at runtime (tests, notebooks)."""
    from .deps import load as _l
    _, al, _ = _l()
    return [n for n in al.registry.names() if al.registry.get(n).__module__.startswith("im_agent_lab.agents.")]


def _seeds(spec):
    sets = json.loads((ROOT / "registry/seed_sets.json").read_text())["sets"]
    lo, hi = sets[spec["seeds"]["set"]]["range"]
    start = lo + spec["seeds"].get("offset", 0)
    seeds = list(range(start, start + spec["seeds"]["count"]))
    if seeds[-1] > hi:
        raise SpecError(f"seed set {spec['seeds']['set']} ({lo}..{hi}, {hi - lo + 1} seeds) cannot supply offset "
                        f"{spec['seeds'].get('offset', 0)} + count {spec['seeds']['count']}")
    return seeds


def parameter_sets(spec):
    """Baseline first, then design-generated sets in a fixed order. Names are deterministic."""
    base = {"name": spec["baseline"]["name"], "values": spec["baseline"].get("values", {}), "raw_overrides": spec["baseline"].get("raw_overrides", {})}
    d = spec["design"]
    m = d["method"]
    sets = [base]
    fmt = lambda v: f"{v:g}" if isinstance(v, (int, float)) else str(v)
    if m == "one_factor":
        group = d.get("group") or [d["parameter"]]
        for v in d["values"]:
            vals = dict(base["values"])
            if isinstance(v, dict):
                vals.update(v)
                name = "+".join(f"{k}={fmt(x)}" for k, x in sorted(v.items()))
            else:
                vals.update({p: v for p in group})
                name = f"{'+'.join(group)}={fmt(v)}"
            sets.append({"name": name, "values": vals, "raw_overrides": base["raw_overrides"]})
    elif m == "grid":
        keys = sorted(d["factors"])
        for combo in itertools.product(*(d["factors"][k] for k in keys)):
            vals = {**base["values"], **dict(zip(keys, combo))}
            sets.append({"name": ",".join(f"{k}={fmt(v)}" for k, v in zip(keys, combo)), "values": vals, "raw_overrides": base["raw_overrides"]})
    elif m == "random":
        for i, vals in enumerate(params.sample_values(d["parameters"], d["n"], d.get("seed", 0))):
            sets.append({"name": f"random-{d.get('seed', 0)}-{i:04d}", "values": {**base["values"], **vals}, "raw_overrides": base["raw_overrides"]})
    elif m == "candidates":
        for c in d["sets"]:
            sets.append({"name": c["name"], "values": {**base["values"], **c.get("values", {})},
                         "raw_overrides": c.get("raw_overrides", base["raw_overrides"])})
    names = [s["name"] for s in sets]
    if len(names) != len(set(names)):
        raise SpecError("duplicate parameter-set names")
    return sets


def build_plan(spec, validate=True):
    """Return {"plan_id", "parameter_sets": [...], "runs": [...], "rejected": [...]} without simulating anything."""
    im, al, meta = load()
    sets, rejected, aliases, seen = [], [], [], {}
    for ps in parameter_sets(spec):
        ov, errs = params.validate_set(ps) if validate else (params.to_overrides(ps), [])
        if errs:
            rejected.append({"name": ps["name"], "errors": errs})
            continue
        cfg = im.Config.load(overrides=ov)
        if cfg.fingerprint in seen:            # e.g. a grid point equal to the baseline: same games, run once
            aliases.append({"name": ps["name"], "same_as": seen[cfg.fingerprint]})
            continue
        seen[cfg.fingerprint] = ps["name"]
        sets.append({**ps, "overrides": ov, "config_fingerprint": cfg.fingerprint})
    if rejected and spec["design"]["method"] != "random":
        raise SpecError("invalid parameter sets: " + canonical(rejected)[:1500])
    agents = _agent_specs(spec)
    seeds = _seeds(spec)
    reps = spec.get("repetitions", 1)
    runs = []
    dep_key = {"engine_commit": meta["engine"]["commit"], "agent_lab_commit": meta["agent_lab"]["commit"],
               "engine_source": meta["engine"]["source_fingerprint"], "agent_lab_source": meta["agent_lab"]["source_fingerprint"]}

    def add(kind, ps, ag, seed, rep):
        agent = al.registry.create(ag["name"], ag["config"])
        aseed = 0 if spec.get("agent_seed_policy") == "fixed_zero" else agent_seed(ag["label"], seed, rep)
        ident = {**dep_key, "kind": kind, "config_fingerprint": ps["config_fingerprint"], "agent": ag["name"],
                 "agent_version": agent.version, "agent_config": agent.config, "engine_seed": seed, "agent_seed": aseed}
        runs.append({"run_id": "r-" + sha(ident)[:24], "idx": len(runs), "kind": kind, "set_name": ps["name"],
                     "agent_label": ag["label"], "agent_name": ag["name"], "agent_config": ag["config"], "engine_seed": seed,
                     "agent_seed": aseed, "rep": rep})
    for ps in sets:
        if spec["instrumentation"].get("economy_probe"):
            for seed in seeds:
                add("economy_probe", ps, {"name": "passive", "label": PROBE_LABEL, "config": {}}, seed, 0)
        for ag in agents:
            for seed in seeds:
                for rep in range(reps):
                    add("agent", ps, ag, seed, rep)
    ids = [r["run_id"] for r in runs]
    if len(ids) != len(set(ids)):
        raise SpecError("duplicate run ids in plan (identical parameter sets or agent configs?)")
    if len(runs) > spec["limits"]["max_games"]:
        raise SpecError(f"plan has {len(runs)} games, above limits.max_games={spec['limits']['max_games']}")
    plan_id = "p-" + sha({"spec": spec, "runs": ids})[:24]
    return {"plan_id": plan_id, "spec_schema_version": SPEC_SCHEMA_VERSION, "parameter_sets": sets, "runs": runs,
            "rejected": rejected + [{"name": x["name"], "errors": [f"identical configuration to {x['same_as']} (alias, not run twice)"]} for x in aliases],
            "aliases": aliases, "seeds": seeds, "agents": agents, "deps": meta}


def agent_seed(label, engine_seed, rep):
    d = hashlib.sha256(f"im-balance-lab/agent-seed/{label}/{engine_seed}/{rep}".encode()).digest()
    return int.from_bytes(d[:8], "big") >> 1


def question_text(refs):
    """Exact definitions of referenced items, read from the pinned engine's OPEN_PARAMETERS.md."""
    text = (Path(load()[0].__file__).parents[1] / "docs/OPEN_PARAMETERS.md").read_text()
    out = {}
    for ref in refs:
        for line in text.splitlines():
            if line.startswith(f"| {ref} |"):
                out[ref] = line.split("|")[2].strip()
                break
    return out
