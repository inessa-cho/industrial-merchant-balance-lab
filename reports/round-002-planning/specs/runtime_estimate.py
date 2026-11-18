"""Runtime estimate for the proposed round-002 specs: times each configuration on the Mac with smoke seeds 1-4 (lab validation set; outcomes are discarded and are not evidence), scales by the round-001 Flip-2/Mac ratio and applies the round-001-calibrated job model (1.02 x sum of per-game seconds / 2 workers). Run from the repo root."""
import json, sys, time, glob
sys.path.insert(0, '.')
from im_balance_lab.deps import load
from im_balance_lab import params, spec as S
im, al, _ = load()
RATIO = 15.1        # Flip-2 / Mac per-game seconds, measured in round-001 (14.4-15.4 across agents)
PROBE = 0.62        # Flip-2 economy probe seconds
SEEDS = [1, 2, 3, 4]
cache = {}
out = {}
for f in sorted(glob.glob('reports/round-002-planning/specs/r002-*.json')):
    sp = json.load(open(f))
    try:
        sets = S.parameter_sets(sp)
        agents = S._agent_specs(sp)
    except Exception as e:
        out[sp['experiment_id']] = {'error': str(e)[:100]}; continue
    tot = 0.0
    for ps in sets:
        ov = params.to_overrides(ps)
        ctx = al.runner.EngineContext(overrides=ov or None)
        for a in agents:
            try:
                ag = al.registry.create(a['name'], a['config'], 0)
            except ValueError:
                # A2: unknown keys -> time the same logic without them (upper bound: delays/caps only shorten upgraded play)
                cfg = {k: v for k, v in a['config'].items() if k not in ('upgrade_not_before_day', 'upgrade_max_tier')}
                ag = al.registry.create(a['name'], cfg, 0)
            key = (json.dumps(ov, sort_keys=True), a['name'], json.dumps(ag.config, sort_keys=True))
            if key not in cache:
                t0 = time.perf_counter()
                for s in SEEDS:
                    al.runner.run_game(ag, s, ctx, run_id='calib')
                cache[key] = (time.perf_counter() - t0) / len(SEEDS)
            tot += cache[key] * RATIO * sp['seeds']['count']
        if sp['instrumentation']['economy_probe']:
            tot += PROBE * sp['seeds']['count']
    hours = 1.02 * tot / 2 / 3600
    games = sp['limits']['max_games']
    out[sp['experiment_id']] = {'games': games, 'flip2_hours_2workers': round(hours, 2), 'jobs_55min': -(-int(hours * 3600) // 3300), 'storage_mb': round(games * 7.7 / 1000, 1)}
    print(sp['experiment_id'], out[sp['experiment_id']], flush=True)
json.dump(out, open('reports/round-002-planning/runtime_estimates.json', 'w'), indent=1)
