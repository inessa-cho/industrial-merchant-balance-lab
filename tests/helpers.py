import copy, json, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from im_balance_lab import deps, params, spec as S, store as ST, execute as E, analysis as A  # noqa: E402

im, al, META = deps.load()

BASE_SPEC = {"spec_schema_version": "1.0", "experiment_id": "test-exp", "version": 1, "kind": "sensitivity",
             "question": {"refs": ["OP-BAL-07"], "text": "test experiment for the lab"},
             "baseline": {"name": "baseline"}, "design": {"method": "one_factor", "parameter": "start.cash", "values": [2500]},
             "agents": ["passive", "arbitrage"], "seeds": {"set": "smoke", "count": 2}, "limits": {"max_games": 100}}


def spec(**kw):
    s = copy.deepcopy(BASE_SPEC)
    s.update(kw)
    return S.load_spec(s)


def new_store(sp, tmp, name="state.sqlite"):
    st = ST.Store(Path(tmp) / name)
    st.init_plan(sp, S.build_plan(sp))
    return st


def strip(r):
    r = json.loads(json.dumps(r))
    r.pop("runtime", None)
    return r


def results(st):
    return {r["run_id"]: (r["status"], strip(r["record"]) if r["record"] else None, r["metrics"]) for r in st.completed()}
