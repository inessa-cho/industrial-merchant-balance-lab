"""Numeric parameter registry and candidate configurations.

A *parameter set* maps registry ids to values (plus optional ``raw_overrides`` for targeted content studies).
``to_overrides`` turns it into the engine's configuration-override dict, which the pinned engine validates
(``Config.load`` + ``Content.load``). Structural rules cannot be expressed: the engine rejects unknown keys.

Path syntax: ``a.b.c`` (dict), ``ship.tiers[2].capacity`` (tier number, 1-based; the engine replaces lists
wholesale, so the full baseline list is copied and edited), symmetric ``...bounds`` paths take one value s and
become ``[-s, s]``, and ``derived:*`` paths generate content overrides from the approved data.
"""
import copy, json, math, re
from pathlib import Path

from .deps import ROOT, load

REGISTRY_PATH = ROOT / "registry/parameters.json"
SYMMETRIC = ("economy.random_drift.bounds", "economy.inventory_u.bounds", "house.adjustment_bounds")
_TIER = re.compile(r"^(.*)\[(\d+)\]\.(\w+)$")


class ParameterError(ValueError):
    pass


def registry():
    reg = json.loads(REGISTRY_PATH.read_text())
    ids = [p["id"] for p in reg["parameters"]]
    if len(ids) != len(set(ids)):
        raise ParameterError("duplicate parameter ids in registry")
    return reg


def params_by_id():
    return {p["id"]: p for p in registry()["parameters"]}


def _get(d, path):
    m = _TIER.match(path)
    if m:
        lst = _get(d, m.group(1))
        return lst[int(m.group(2)) - 1][m.group(3)]
    for k in path.split("."):
        d = d[k]
    return d


def baseline_config():
    im, _, _ = load()
    return im.Config.load().data


def baseline_value(p, base=None):
    base = base or baseline_config()
    if p["path"].startswith("derived:"):
        return 1.0
    v = _get(base, p["path"])
    if p["path"] in SYMMETRIC:
        if v[0] != -v[1]:
            raise ParameterError(f"{p['id']}: baseline bounds {v} not symmetric")
        return v[1]
    return v


def check_registry_baselines():
    """Every registry baseline must equal the pinned engine's current value (detects drift)."""
    base = baseline_config()
    out = []
    for p in registry()["parameters"]:
        actual = baseline_value(p, base)
        if p["baseline"] != actual:
            out.append(f"{p['id']}: registry baseline {p['baseline']} != engine {actual}")
        lo, hi = p["range"]
        if not lo <= actual <= hi:
            out.append(f"{p['id']}: engine baseline {actual} outside registry range {p['range']}")
    return out


def validate_values(values):
    """Registry-level checks (ids, types, ranges). Engine checks follow in validate_set."""
    reg = params_by_id()
    errs = []
    for pid, v in values.items():
        p = reg.get(pid)
        if not p:
            errs.append(f"unknown parameter {pid!r}")
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or (isinstance(v, float) and not math.isfinite(v)):
            errs.append(f"{pid}: value must be a finite number")
            continue
        if p["type"] == "integer" and int(v) != v:
            errs.append(f"{pid}: must be an integer")
        lo, hi = p["range"]
        if not lo <= v <= hi:
            errs.append(f"{pid}: {v} outside registry range [{lo}, {hi}]")
    return errs


def to_overrides(param_set, base=None, content=None):
    """Parameter set {"values": {...}, "raw_overrides": {...}} -> engine override dict (deterministic)."""
    base = copy.deepcopy(base or baseline_config())
    reg = params_by_id()
    ov = {}
    lists = {}
    co = {}
    for pid in sorted(param_set.get("values", {})):
        v = param_set["values"][pid]
        path = reg[pid]["path"]
        if path == "derived:edge_weight_scale":
            # scale every approved weight and, with it, the allowed weight range (OP-ECON-02 is a Balance item)
            content = content or _baseline_content()
            co["edge_weight"] = {k: round(w * v, 10) for k, w in sorted(content.edges.items())}
            lo, hi = base["economy"]["supply_chain"]["weight_range"]
            _set(ov, "economy.supply_chain.weight_range", [round(lo * max(v, 1.0), 10), round(hi * max(v, 1.0), 10)])
            continue
        if path == "derived:effect_rate_scale":
            # scale every approved direct-effect rate and the per-tier rate ranges together (OP-CONTENT-01 baseline)
            content = content or _baseline_content()
            co["effect_rate"] = {eid: {cid: round(r * v, 10) for cid, r, _ in ep["effects"]} for eid, ep in sorted(content.episodes.items())}
            _set(ov, "economy.news.direct_rate_range_by_tier",
                 {t: [round(a * v, 10), round(b * v, 10)] for t, (a, b) in sorted(base["economy"]["news"]["direct_rate_range_by_tier"].items())})
            continue
        if path in SYMMETRIC:
            v = [-v, v]
        m = _TIER.match(path)
        if m:
            lp = m.group(1)
            lists.setdefault(lp, copy.deepcopy(_get(base, lp)))
            lists[lp][int(m.group(2)) - 1][m.group(3)] = v
            continue
        _set(ov, path, v)
    for lp, lst in sorted(lists.items()):
        _set(ov, lp, lst)
    raw = copy.deepcopy(param_set.get("raw_overrides") or {})
    if co:
        raw.setdefault("content_overrides", {})
        for k, v in co.items():
            if k in raw["content_overrides"]:
                raise ParameterError(f"content_overrides.{k} set both by a derived parameter and raw_overrides")
            raw["content_overrides"][k] = v
    return _merge(ov, raw)


def _baseline_content():
    im, _, _ = load()
    cfg = im.Config.load()
    return im.Content.load(cfg)


def _set(d, path, v):
    ks = path.split(".")
    for k in ks[:-1]:
        d = d.setdefault(k, {})
    d[ks[-1]] = v


def _merge(a, b):
    out = copy.deepcopy(a)
    for k, v in b.items():
        out[k] = _merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else copy.deepcopy(v)
    return out


def validate_set(param_set):
    """Full validation: registry ranges, then the pinned engine (Config + Content). Returns (overrides, errors)."""
    errs = validate_values(param_set.get("values", {}))
    unknown = set(param_set) - {"name", "values", "raw_overrides", "description"}
    if unknown:
        errs.append(f"parameter set: unknown keys {sorted(unknown)}")
    if errs:
        return None, errs
    im, _, _ = load()
    try:
        ov = to_overrides(param_set)
        cfg = im.Config.load(overrides=ov)
        im.Content.load(cfg)
    except (im.ConfigError, im.ContentError, ParameterError) as e:
        return None, [f"engine rejected the configuration: {str(e)[:600]}"]
    return ov, []


def sample_values(spec_params, n, seed):
    """Reproducible random candidates within registry sampling ranges (stdlib-free of numpy; engine PCG64)."""
    from .stats import rng_for
    reg = params_by_id()
    g = rng_for("param-sample", seed)
    out = []
    for i in range(n):
        vals = {}
        for pid in spec_params:
            s = reg[pid]["sampling"]
            u = g.random()
            if s["distribution"] == "log_uniform":
                v = math.exp(math.log(s["low"]) + u * (math.log(s["high"]) - math.log(s["low"])))
            else:
                v = s["low"] + u * (s["high"] - s["low"])
            if reg[pid]["type"] == "integer" or reg[pid]["unit"] == "credits":
                v = int(round(v))                     # money in whole credits (the engine requires multiples of 0.1)
            else:
                v = float(f"{v:.6g}")
            vals[pid] = v
        out.append(vals)
    return out
