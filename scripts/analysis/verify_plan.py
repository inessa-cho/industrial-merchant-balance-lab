#!/usr/bin/env python3
"""Pre-submission verification record for one or more specs (read-only; runs on the Mac and on Flip-2).

    python3 scripts/analysis/verify_plan.py specs/a.json [specs/b.json ...]

Prints, per spec: spec sha256, plan id, run counts by kind, parameter sets with their engine configuration
fingerprints, agent labels, engine seed range, and the dependency commits/fingerprints loaded. Comparing the
output of two machines verifies that both would run exactly the same plan.
"""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from im_balance_lab import deps, params, spec as S  # noqa: E402


def main():
    im, al, meta = deps.load()
    out = {"deps": {"engine": {k: meta["engine"][k] for k in ("commit", "version", "source_fingerprint")},
                    "agent_lab": {k: meta["agent_lab"][k] for k in ("commit", "version", "source_fingerprint")}}, "specs": {}}
    for p in sys.argv[1:]:
        raw = Path(p).read_bytes()
        sp = S.load_spec(Path(p).resolve())
        plan = S.build_plan(sp)
        runs = plan["runs"]
        sets = {}
        for ps in S.parameter_sets(sp):
            ov, errs = params.validate_set(ps)
            sets[ps["name"]] = im.Config.load(overrides=ov or None).fingerprint if not errs else {"rejected": errs}
        seeds = sorted({r["engine_seed"] for r in runs})
        kinds = {}
        for r in runs:
            kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        out["specs"][sp["experiment_id"]] = {"spec_sha256": hashlib.sha256(raw).hexdigest(), "plan_id": plan["plan_id"], "runs": len(runs),
                                             "by_kind": kinds, "parameter_sets": sets, "agents": sorted({r["agent_label"] for r in runs if r["kind"] == "agent"}),
                                             "engine_seeds": [seeds[0], seeds[-1], len(seeds)], "max_games": sp["limits"]["max_games"]}
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    sys.exit(main())
