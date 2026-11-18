import ast, json, sys, tempfile, unittest
from pathlib import Path
from statistics import median

from helpers import ROOT, A, E, S, al, im, new_store, spec
from im_balance_lab import stats
from im_balance_lab.instrument import RunInstrument


class TestStats(unittest.TestCase):
    def test_basic_statistics(self):
        self.assertEqual(stats.quantile([1, 2, 3, 4, 5], 0.25), 2)
        self.assertEqual(stats.quantile([1, 2], 0.5), 1.5)
        d = stats.describe([1, 2, 3, 4, 100])
        self.assertEqual((d["n"], d["median"], d["min"], d["max"]), (5, 3, 1, 100))
        self.assertEqual(stats.sign_test([1, 1, 1, -1]), 0.625)
        self.assertEqual(stats.sign_test([1] * 10), round(2 / 1024, 6))
        self.assertEqual(stats.hhi({"a": 1, "b": 1}), 0.5)
        self.assertEqual(stats.effective_number({"a": 1, "b": 1, "c": 1, "d": 1}), 4.0)
        xs = [10, 12, 9, 11, 30, 8, 10]
        ci = stats.bootstrap_ci(xs, "mean", key=("t",))
        self.assertEqual(ci, stats.bootstrap_ci(xs, "mean", key=("t",)))            # deterministic
        self.assertTrue(ci[0] <= sum(xs) / len(xs) <= ci[1])
        self.assertIsNone(stats.bootstrap_ci([1, 2], "mean"))
        p = stats.paired({1: 10, 2: 12, 3: 9}, {1: 8, 2: 13, 3: 7, 4: 100})
        self.assertEqual((p["n"], p["a_wins"], p["b_wins"]), (3, 2, 1))


class TestAggregationAndIsolation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.sp = spec(agents=["passive", "arbitrage", "growth"], seeds={"set": "smoke", "count": 3},
                      comparisons=[{"a": "growth", "b": "arbitrage"}])
        cls.st = new_store(cls.sp, cls.tmp.name)
        E.execute(cls.st)
        cls.agg = A.aggregate(cls.st)
        cls.rows = list(cls.st.completed())

    def test_candidate_parameters_applied_and_isolated(self):
        cash = {r["set_name"]: r["record"]["components"]["cash"] for r in self.rows if r["agent_label"] == "passive"}
        self.assertEqual(cash, {"baseline": 5000.0, "start.cash=2500": 2500.0})
        fps = {r["set_name"]: r["record"]["engine"]["config_fingerprint"] for r in self.rows}
        self.assertEqual(len(set(fps.values())), 2)
        sets = {s["name"]: s for s in self.st.parameter_sets()}
        self.assertEqual(sets["baseline"]["overrides"], {})
        self.assertEqual(sets["start.cash=2500"]["overrides"], {"start": {"cash": 2500}})
        base_c = im.Config.load()
        self.assertEqual(base_c["start"]["cash"], 5000)                                  # baseline config untouched in memory

    def test_aggregates_match_records(self):
        for set_name in ("baseline", "start.cash=2500"):
            for label in ("arbitrage", "growth"):
                nw = [r["net_worth"] for r in self.rows if r["set_name"] == set_name and r["agent_label"] == label]
                a = self.agg["sets"][set_name]["agents"][label]
                self.assertEqual(a["net_worth"]["median"], median(nw))
                self.assertEqual(a["completed"], 3)
        for r in self.rows:
            if r["kind"] == "agent" and r["metrics"].get("run"):
                vol = sum(c["buy_vol"] for c in r["metrics"]["run"]["commodities"].values())
                self.assertAlmostEqual(vol, r["record"]["activity"]["buy_volume"], places=1)   # instrument agrees with Agent Lab
                self.assertEqual(sum(r["metrics"]["run"]["country_visits"].values()), r["record"]["activity"]["moves"])
                self.assertEqual(len(r["metrics"]["run"]["daily"]), 60)
                self.assertEqual(r["metrics"]["run"]["daily"][-1][1], r["record"]["net_worth"]) if not r["record"]["components"]["cargo"] and not r["record"]["components"]["house"] else None
        pv = self.agg["sets"]["start.cash=2500"]["paired_vs_baseline"]
        self.assertEqual(pv["passive"]["n"], 3)
        self.assertEqual(pv["passive"]["diff"]["median"], -2500.0)
        comp = self.agg["sets"]["baseline"]["comparisons"][0]
        self.assertEqual((comp["a"], comp["b"], comp["n"]), ("growth", "arbitrage", 3))
        econ = self.agg["sets"]["baseline"]["economy"]
        self.assertEqual(econ["probes"], 3)
        self.assertIn("news_reader", econ)
        ev = A.evaluate(self.agg)
        self.assertIn("provisional", ev["status"])
        self.assertTrue(ev["pareto_front"])
        self.assertEqual(set(ev["sets"]), {"baseline", "start.cash=2500"})

    def test_pareto_dominance(self):
        objs = [{"metric": "x", "direction": "max"}, {"metric": "y", "direction": "min"}]
        self.assertTrue(A._dominates({"x": 2, "y": 1}, {"x": 1, "y": 1}, objs))
        self.assertFalse(A._dominates({"x": 2, "y": 2}, {"x": 1, "y": 1}, objs))
        self.assertFalse(A._dominates({"x": 1, "y": 1}, {"x": 1, "y": 1}, objs))

    def test_compact_records(self):
        for r in self.rows:
            size = len(json.dumps(r["record"])) + len(json.dumps(r["metrics"]))
            self.assertLess(size, 14000, (r["agent_label"], size))
            self.assertNotIn("trace", r["record"])
            self.assertNotIn("instrumentation", r["record"])


class TestInformationBoundaries(unittest.TestCase):
    def test_instrumentation_does_not_change_agent_inputs(self):
        Agent = sys.modules["im_agent_lab.base"].Agent

        class Spy(Agent):
            name, default_config = "spy_for_test", {}

            def __init__(self, inner):
                self.inner, self.seen = inner, []
                super().__init__(seed=inner.seed)

            def reset(self, public=None):
                self.inner.reset(public)

            def decide(self, turn):
                self.seen.append(json.dumps(turn.obs, sort_keys=True))
                return self.inner.decide(turn)

            def on_result(self, a, r):
                self.inner.on_result(a, r)

            def describe(self):
                return self.inner.describe()
        ctx = al.runner.EngineContext()
        a, b = Spy(al.registry.create("hybrid", seed=5)), Spy(al.registry.create("hybrid", seed=5))
        al.runner.run_game(a, 3, ctx)
        rec = al.runner.run_game(b, 3, ctx, instrument=RunInstrument())
        self.assertEqual(a.seen, b.seen)
        self.assertIn("instrumentation", rec)

    def test_source_level_separation(self):
        pkg = ROOT / "im_balance_lab"
        for f in pkg.glob("*.py"):
            src = f.read_text()
            tree = ast.parse(src)
            names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
            if "DiagnosticAccess" in names:
                self.assertEqual(f.name, "instrument.py", "privileged access only inside instrumentation")
        ex = (pkg / "execute.py").read_text()
        # agents are built only from the stored agent name, the spec's agent config and the planned seed
        self.assertIn('al.registry.create(row["agent_name"], json.loads(row["agent_config_json"]), row["agent_seed"])', ex)
        self.assertNotIn("metrics", ex.split("al.registry.create(")[1].split(")")[0])

    def test_no_oracle_agents_in_plans(self):
        lock = json.loads((ROOT / "deps.lock.json").read_text())
        files = list((ROOT / "specs").glob("*.json")) + list((ROOT / "reports/round-002-planning/specs").glob("*.json"))
        planned = 0
        for f in files:
            dep = json.loads(f.read_text()).get("dependencies") or {}
            if dep.get("agent_lab_commit") not in (None, lock["agent_lab"]["commit"]) or dep.get("engine_commit") not in (None, lock["engine"]["commit"]):
                with self.assertRaises(S.SpecError, msg=f.name):    # specs pinned to other dependency versions are refused
                    S.load_spec(f)
                continue
            planned += 1
            p = S.build_plan(S.load_spec(f))
            for r in p["runs"][:400]:
                agent = al.registry.create(r["agent_name"], r["agent_config"])
                self.assertEqual(agent.category, "standard", f.name)
        self.assertGreater(planned, 0)

    def test_stored_agent_configs_equal_spec(self):
        with tempfile.TemporaryDirectory() as d:
            sp = spec(agents=[{"name": "news", "label": "news_off", "config": {"use_news": 0.0}}])
            st = new_store(sp, d)
            E.execute(st, max_runs=3)
            for r in st.completed():
                if r["kind"] == "agent":
                    self.assertEqual(r["record"]["agent"]["config"]["use_news"], 0.0)


if __name__ == "__main__":
    unittest.main()
