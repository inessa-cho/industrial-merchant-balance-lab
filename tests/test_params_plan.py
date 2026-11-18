import hashlib, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

from helpers import ROOT, META, S, al, im, params, spec


class TestDependencies(unittest.TestCase):
    def test_pins_verified(self):
        lock = json.loads((ROOT / "deps.lock.json").read_text())
        self.assertEqual(META["engine"]["commit"], lock["engine"]["commit"])
        self.assertEqual(META["agent_lab"]["commit"], lock["agent_lab"]["commit"])
        self.assertEqual((META["engine"]["version"], META["agent_lab"]["version"]), (lock["engine"]["version"], lock["agent_lab"]["version"]))
        self.assertEqual(len(META["engine"]["source_fingerprint"]), 64)

    def _refused(self, env):
        code = f"import sys; sys.path.insert(0, {str(ROOT)!r})\nfrom im_balance_lab.deps import load, DependencyError\n" \
               "try:\n    load(); print('loaded')\nexcept DependencyError as e:\n    print('refused', e)"
        return subprocess.run([sys.executable, "-c", code], env={**os.environ, **env}, capture_output=True, text=True).stdout

    def test_wrong_engine_commit_refused(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["git", "clone", "-q", str(ROOT / "vendor/industrial-merchant"), d + "/e"], check=True)
            subprocess.run(["git", "-C", d + "/e", "checkout", "-q", "c76fcfd"], check=True)
            out = self._refused({"IM_BALANCE_ENGINE_PATH": d + "/e"})
            self.assertIn("refused", out)
            self.assertIn("!= pinned", out)

    def test_modified_agent_lab_refused(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["git", "clone", "-q", str(ROOT / "vendor/industrial-merchant-agent-lab"), d + "/a"], check=True)
            subprocess.run(["git", "-C", d + "/a", "checkout", "-q", META["agent_lab"]["commit"]], check=True)
            p = Path(d + "/a/im_agent_lab/agents/portfolio.py")
            p.write_text(p.read_text() + "\n# tampered\n")
            out = self._refused({"IM_BALANCE_AGENT_LAB_PATH": d + "/a"})
            self.assertIn("modified tracked files", out)


class TestRegistry(unittest.TestCase):
    def test_baselines_match_pinned_engine(self):
        self.assertEqual(params.check_registry_baselines(), [])
        reg = params.registry()
        self.assertGreaterEqual(len(reg["parameters"]), 35)
        for p in reg["parameters"]:
            for k in ("id", "path", "kind", "type", "unit", "range", "sampling", "baseline", "open_parameter_refs", "constraints"):
                self.assertIn(k, p, p["id"])
        groups = {p["group"] for p in reg["parameters"]}
        for g in ("start", "ship_capacity", "ship_price", "ship_value", "bank", "insurance", "accident", "house", "car", "price_bounds",
                  "price_noise", "k_walk", "inventory", "supply_chain"):
            self.assertIn(g, groups)

    def test_registry_level_rejections(self):
        bad = [{"nope": 1}, {"start.cash": -5}, {"start.cash": "5000"}, {"ship.t2.capacity": 80.5}, {"house.spread": 0.3},
               {"insurance.accident_p": float("nan")}, {"bank.interest": True}]
        for v in bad:
            self.assertTrue(params.validate_values(v), v)

    def test_engine_rejections(self):
        for v in ({"ship.t2.capacity": 30}, {"price.bound_L": 1.0, "price.bound_U": 1.0},
                  {"supply_chain.weight_scale": 3.0}, {"start.cash": 1000.05}):
            ov, errs = params.validate_set({"name": "x", "values": v})
            self.assertIsNone(ov, v)
            self.assertTrue(errs, v)
        self.assertTrue(params.validate_set({"name": "x", "values": {}, "bogus": 1})[1])

    def test_overrides_are_precise(self):
        ov = params.to_overrides({"values": {"ship.t3.price": 50000, "house.spread": 0.1, "price.drift_bound": 0.02}})
        base = params.baseline_config()
        tiers = ov["ship"]["tiers"]
        self.assertEqual([t["upgrade_cost"] for t in tiers], [0, 9000, 50000, 70000])            # only tier 3 changed
        self.assertEqual([t["capacity"] for t in tiers], [t["capacity"] for t in base["ship"]["tiers"]])
        self.assertEqual(ov["house"]["adjustment_bounds"], [-0.1, 0.1])
        self.assertEqual(ov["economy"]["random_drift"]["bounds"], [-0.02, 0.02])
        cfg = im.Config.load(overrides=ov)
        self.assertEqual(cfg["ship"]["tiers"][2]["upgrade_cost"], 50000)
        self.assertEqual(cfg["economy"]["random_drift"]["sd"], base["economy"]["random_drift"]["sd"])   # untouched
        ov2 = params.to_overrides({"values": {"supply_chain.weight_scale": 0.5, "news.effect_scale": 0.5}})
        content = im.Content.load(im.Config.load(overrides=ov2))
        base_c = im.Content.load(im.Config.load())
        self.assertEqual(set(content.edges), set(base_c.edges))                                     # topology unchanged
        for k, w in base_c.edges.items():
            self.assertAlmostEqual(content.edges[k], w * 0.5)
        for eid, ep in base_c.episodes.items():
            self.assertEqual([(c, d) for c, _, d in ep["effects"]], [(c, d) for c, _, d in content.episodes[eid]["effects"]])
        with self.assertRaises(params.ParameterError):
            params.to_overrides({"values": {"supply_chain.weight_scale": 0.5}, "raw_overrides": {"content_overrides": {"edge_weight": {}}}})

    def test_dataset_and_config_files_unchanged(self):
        e = ROOT / "vendor/industrial-merchant"
        files = sorted((e / "data/economy").glob("*.json")) + [e / "data/news/episodes.jsonl", e / "config/game_config.json"]
        before = {f: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
        params.validate_set({"name": "x", "values": {"start.cash": 9000, "news.effect_scale": 0.75}})
        self.assertEqual(before, {f: hashlib.sha256(f.read_bytes()).hexdigest() for f in files})

    def test_sampling_reproducible_and_bounded(self):
        ids = ["start.cash", "ship.t2.price", "price.drift_sd", "ship.t3.capacity"]
        a, b = params.sample_values(ids, 30, 7), params.sample_values(ids, 30, 7)
        self.assertEqual(a, b)
        self.assertNotEqual(a, params.sample_values(ids, 30, 8))
        reg = params.params_by_id()
        for v in a:
            for k, x in v.items():
                s = reg[k]["sampling"]
                self.assertTrue(s["low"] - 1 <= x <= s["high"] + 1, (k, x))
            self.assertIsInstance(v["start.cash"], int)
            self.assertIsInstance(v["ship.t3.capacity"], int)


class TestPlans(unittest.TestCase):
    def test_deterministic_plan_and_stable_run_ids(self):
        p1, p2 = S.build_plan(spec()), S.build_plan(spec())
        self.assertEqual(p1["plan_id"], p2["plan_id"])
        self.assertEqual([r["run_id"] for r in p1["runs"]], [r["run_id"] for r in p2["runs"]])
        self.assertEqual(len(p1["runs"]), 2 * 2 * (2 + 1))                      # sets x seeds x (agents + probe)
        p3 = S.build_plan(spec(experiment_id="renamed-exp"))
        self.assertNotEqual(p3["plan_id"], p1["plan_id"])
        self.assertEqual([r["run_id"] for r in p3["runs"]], [r["run_id"] for r in p1["runs"]])   # run id = the game, not the experiment
        p4 = S.build_plan(spec(agents=["passive", {"name": "arbitrage", "config": {"min_margin": 0.1}}]))
        changed = {r["run_id"] for r in p4["runs"]} ^ {r["run_id"] for r in p1["runs"]}
        self.assertTrue(changed)
        self.assertTrue(all(r["agent_label"] == "arbitrage" for r in p4["runs"] + p1["runs"] if r["run_id"] in changed))

    def test_seeds_and_agent_seed_policy(self):
        p = S.build_plan(spec(seeds={"set": "exploratory", "count": 3, "offset": 10}))
        self.assertEqual(p["seeds"], [1010, 1011, 1012])
        sets = json.loads((ROOT / "registry/seed_sets.json").read_text())["sets"]
        rs = [tuple(v["range"]) for v in sets.values()]
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                self.assertTrue(a[1] < b[0] or b[1] < a[0], "seed sets overlap")
        runs = [r for r in p["runs"] if r["kind"] == "agent"]
        by = {}
        for r in runs:
            by.setdefault((r["agent_label"], r["engine_seed"]), set()).add(r["agent_seed"])
        self.assertTrue(all(len(v) == 1 for v in by.values()))                # same agent seed in every parameter set: paired
        self.assertEqual(len({r["agent_seed"] for r in runs}), len(by))       # distinct per agent and engine seed
        with self.assertRaises(S.SpecError):
            S.build_plan(spec(seeds={"set": "smoke", "count": 11}))

    def test_bounds_and_invalid_specs(self):
        with self.assertRaisesRegex(S.SpecError, "max_games"):
            S.build_plan(spec(limits={"max_games": 5}))
        with self.assertRaisesRegex(S.SpecError, "invalid parameter sets"):
            S.build_plan(spec(design={"method": "one_factor", "parameter": "ship.t2.capacity", "values": [30]}))
        with self.assertRaises(S.SpecError):
            spec(agents=["nonexistent_agent"])
        with self.assertRaises(S.SpecError):
            spec(design={"method": "one_factor", "parameter": "not.a.param", "values": [1]})
        with self.assertRaises(S.SpecError):
            spec(kind="optimise_everything")
        with self.assertRaises(S.SpecError):
            spec(dependencies={"engine_commit": "deadbeef"})

    def test_aliases_and_random_rejections(self):
        p = S.build_plan(spec(design={"method": "grid", "factors": {"start.cash": [2500, 5000]}}))
        self.assertEqual([s["name"] for s in p["parameter_sets"]], ["baseline", "start.cash=2500"])
        self.assertEqual(p["aliases"], [{"name": "start.cash=5000", "same_as": "baseline"}])
        r = S.build_plan(spec(design={"method": "random", "n": 6, "seed": 3, "parameters": ["ship.t2.capacity", "ship.t3.capacity"]},
                              limits={"max_games": 1000}))
        self.assertEqual(len(r["parameter_sets"]) - 1 + len(r["rejected"]), 6)   # invalid random draws recorded, not run
        self.assertTrue(all("capacity" in e["errors"][0] for e in r["rejected"]))

    def test_dry_run_cli_creates_nothing(self):
        before = set((ROOT / "runs").glob("**/*")) if (ROOT / "runs").exists() else set()
        sp = json.loads((ROOT / "specs/smoke-001.json").read_text())
        sp["dependencies"] = {"engine_commit": META["engine"]["commit"], "agent_lab_commit": META["agent_lab"]["commit"]}   # current lock
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "smoke-001.json"
            f.write_text(json.dumps(sp))
            out = subprocess.run([sys.executable, "-m", "im_balance_lab", "plan", str(f), "--show", "0"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        d = json.loads(out.stdout)
        self.assertEqual((d["dry_run"], d["games"]), (True, 360))
        after = set((ROOT / "runs").glob("**/*")) if (ROOT / "runs").exists() else set()
        self.assertEqual(before, after)

    def test_question_definitions_from_register(self):
        q = S.question_text(["OP-BAL-06", "OP-EVAL-04", "OP-BAL-07"])
        self.assertTrue(q["OP-BAL-06"].startswith("Small-position accident losses"))
        self.assertIn("Day-60", q["OP-EVAL-04"])
        for f in (ROOT / "specs").glob("op-*.json"):
            refs = json.loads(f.read_text())["question"]["refs"]
            self.assertTrue(all(r in S.question_text(refs) for r in refs if r.startswith("OP-BAL") or r.startswith("OP-EVAL")), f.name)


if __name__ == "__main__":
    unittest.main()


class TestDependencySuites(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("IM_RUN_DEP_SUITES"), "set IM_RUN_DEP_SUITES=1 to run the pinned engine and Agent Lab test suites")
    def test_pinned_dependency_suites_pass(self):
        out = subprocess.run([sys.executable, "-m", "im_balance_lab", "check-deps", "--run-suites"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout[-3000:] + out.stderr[-2000:])
        self.assertIn("79/79 checks passed", out.stdout)
