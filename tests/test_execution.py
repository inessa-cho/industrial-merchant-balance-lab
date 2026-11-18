import json, os, signal, sqlite3, subprocess, sys, tempfile, time, unittest
from pathlib import Path

from helpers import ROOT, A, E, S, ST, al, new_store, results, spec, strip

Agent = sys.modules["im_agent_lab.base"].Agent


@al.registry.register
class TestCrashAgent(Agent):
    name = "test_crash_agent"
    description = "test only: raises on day 2"
    default_config = {}

    def decide(self, turn):
        if turn.obs["day"] == 2:
            raise RuntimeError("deliberate strategy failure")
        return None


class TestExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.sp = spec()
        cls.ref = new_store(cls.sp, cls.tmp.name, "ref.sqlite")
        r = E.execute(cls.ref)
        assert r["counts"]["completed"] == 12, r

    def test_bounded_runs_then_resume_without_rework(self):
        with tempfile.TemporaryDirectory() as d:
            st = new_store(self.sp, d)
            r1 = E.execute(st, max_runs=5)
            self.assertEqual((r1["executed"], st.counts()["completed"], st.counts()["planned"]), (5, 5, 7))
            first = results(st)
            r2 = E.execute(st)
            self.assertEqual(r2["executed"], 7)
            r3 = E.execute(st)
            self.assertEqual(r3["executed"], 0)                                   # nothing left: idempotent
            self.assertEqual(st.counts()["completed"], 12)
            allr = results(st)
            for k, v in first.items():
                self.assertEqual(allr[k], v)                                      # earlier results untouched
            self.assertEqual(allr, results(self.ref))                             # identical to an uninterrupted store
            att = st.db.execute("SELECT MAX(attempts) FROM runs").fetchone()[0]
            self.assertEqual(att, 1)                                              # no run executed twice
            self.assertEqual(st.integrity(), [])

    def test_same_plan_reinit_and_different_plan_refused(self):
        with tempfile.TemporaryDirectory() as d:
            st = new_store(self.sp, d)
            self.assertFalse(st.init_plan(self.sp, S.build_plan(self.sp)))
            with self.assertRaises(ST.StoreError):
                st.init_plan(spec(seeds={"set": "smoke", "count": 3}), S.build_plan(spec(seeds={"set": "smoke", "count": 3})))

    def test_duplicate_prevention(self):
        with tempfile.TemporaryDirectory() as d:
            st = new_store(self.sp, d)
            rid = st.next_runs(2)[0]
            self.assertTrue(st.claim(rid))
            self.assertFalse(st.claim(rid))                                       # a second worker cannot take it
            st.finish(rid, "completed", {"net_worth": 1.0}, {}, 0.1)
            with self.assertRaises(ST.StoreError):
                st.finish(rid, "completed", {"net_worth": 1.0}, {}, 0.1)          # nor complete it twice
            self.assertNotIn(rid, st.next_runs(2))

    def test_crash_recovery(self):
        with tempfile.TemporaryDirectory() as d:
            st = new_store(self.sp, d)
            rid = st.next_runs(2)[0]
            st.claim(rid)                                                         # process killed mid-game
            st.close()
            st = ST.Store(Path(d) / "state.sqlite")
            r = E.execute(st)
            self.assertEqual(r["recovered_running"], 1)
            self.assertEqual(st.counts()["completed"], 12)
            self.assertEqual(results(st), results(self.ref))

    def test_harness_errors_retry_with_bound(self):
        with tempfile.TemporaryDirectory() as d:
            st = new_store(self.sp, d)
            target = st.next_runs(2)[3]
            calls = {"n": 0}

            def flaky(row):
                if row["run_id"] == target:
                    calls["n"] += 1
                    if calls["n"] == 1:
                        raise OSError("transient disk problem")
            r = E.execute(st, fail_hook=flaky)
            self.assertEqual((r["harness_errors"], st.counts()["error"]), (1, 1))
            r = E.execute(st, fail_hook=flaky)                                    # retried on the next pass
            self.assertEqual(st.counts()["completed"], 12)
            self.assertEqual(st.run_row(target)["attempts"], 2)
            self.assertEqual(results(st), results(self.ref))
            st2 = new_store(self.sp, d, "always.sqlite")
            bad = st2.next_runs(2)[0]

            def always(row):
                if row["run_id"] == bad:
                    raise OSError("broken")
            for _ in range(4):
                E.execute(st2, fail_hook=always)
            row = st2.run_row(bad)
            self.assertEqual((row["status"], row["attempts"]), ("error", 2))      # bounded: max_attempts = 2
            self.assertEqual(len([f for f in st2.failures() if f["run_id"] == bad]), 2)
            self.assertEqual(st2.counts()["completed"], 11)

    def test_failure_classification(self):
        with tempfile.TemporaryDirectory() as d:
            sp = spec(agents=["passive", "test_crash_agent", {"name": "random", "label": "random_tight"}],
                      limits={"max_games": 100, "max_total_actions": 100})   # passive and probes need 60
            st = new_store(sp, d)
            E.execute(st)
            c = st.counts()
            rows = list(st.completed())
            crash = [r for r in rows if r["agent_label"] == "test_crash_agent"]
            self.assertTrue(crash and all(r["status"] == "failed" and r["net_worth"] is None for r in crash))
            self.assertIn("deliberate strategy failure", crash[0]["record"]["error"])
            tight = [r for r in rows if r["agent_label"] == "random_tight"]
            self.assertTrue(all(r["status"] == "incomplete" and r["net_worth"] is None for r in tight))
            self.assertEqual(c["failed"] + c["incomplete"], len(crash) + len(tight))
            self.assertEqual(E.execute(st)["executed"], 0)                         # terminal outcomes are not retried
            agg = A.aggregate(st)
            self.assertEqual(agg["sets"]["baseline"]["agents"]["test_crash_agent"]["completed"], 0)
            self.assertEqual(agg["sets"]["baseline"]["agents"]["test_crash_agent"]["failed"], 2)
            self.assertEqual(st.integrity(), [])
            self.assertTrue(any(f["kind"] == "agent_failure" for f in st.failures()))

    def test_partitions_and_merge(self):
        with tempfile.TemporaryDirectory() as d:
            shards = []
            for k in range(3):
                s = new_store(self.sp, d, f"shard{k}.sqlite")
                E.execute(s, partition=(k, 3))
                shards.append(s)
            self.assertEqual(sum(s.counts()["completed"] for s in shards), 12)
            ids = [set(r["run_id"] for r in s.completed()) for s in shards]
            self.assertFalse(ids[0] & ids[1] or ids[1] & ids[2] or ids[0] & ids[2])   # disjoint partitions
            main = new_store(self.sp, d, "main.sqlite")
            for k in range(3):
                main.merge_from(Path(d) / f"shard{k}.sqlite")
            self.assertEqual(results(main), results(self.ref))
            self.assertEqual(main.merge_from(Path(d) / "shard0.sqlite"), 0)          # re-merge is a no-op
            shards[1].db.execute("UPDATE runs SET record_json=replace(record_json, '\"status\":\"completed\"', '\"status\":\"completed\",\"x\":1') WHERE status='completed'")
            with self.assertRaises(ST.StoreError):
                main.merge_from(Path(d) / "shard1.sqlite")                        # conflicting results are refused

    def test_sigint_interrupt_and_resume(self):
        with tempfile.TemporaryDirectory() as d:
            sp_path = Path(d) / "spec.json"
            raw = json.loads(json.dumps(self.sp))
            raw["seeds"] = {"set": "smoke", "count": 6}
            raw["agents"] = ["passive", "arbitrage", "hybrid"]
            sp_path.write_text(json.dumps({k: raw[k] for k in ("spec_schema_version", "experiment_id", "version", "kind", "question", "baseline",
                                                              "design", "agents", "seeds", "limits")}))
            cmd = [sys.executable, "-m", "im_balance_lab", "run", str(sp_path), "--state", d]
            proc = subprocess.Popen(cmd, cwd=ROOT, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            lines = 0
            while lines < 4:
                if proc.stderr.readline():
                    lines += 1
            proc.send_signal(signal.SIGINT)
            out, _ = proc.communicate(timeout=120)
            self.assertEqual(proc.returncode, 3, out)
            res = json.loads(out)
            self.assertTrue(res["interrupted"])
            done = res["counts"]["completed"]
            self.assertTrue(4 <= done < 48, done)
            self.assertEqual(res["counts"]["running"], 0)                         # the in-flight game was finished and committed
            again = subprocess.run(cmd + ["--quiet"], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(again.returncode, 0, again.stderr)
            self.assertEqual(json.loads(again.stdout)["executed"], 48 - done)
            con = sqlite3.connect(Path(d) / "state.sqlite")
            self.assertEqual(con.execute("SELECT COUNT(*), MAX(attempts) FROM runs WHERE status='completed'").fetchone(), (48, 1))


class TestReproduceAndExport(unittest.TestCase):
    def test_reproduce_export_and_round_immutability(self):
        from im_balance_lab import report
        with tempfile.TemporaryDirectory() as d:
            sp_path = Path(d) / "spec.json"
            sp_path.write_text(json.dumps({"spec_schema_version": "1.0", "experiment_id": "test-export", "version": 1, "kind": "sensitivity",
                                           "question": {"refs": ["OP-BAL-06"], "text": "export test only"}, "baseline": {"name": "baseline"},
                                           "design": {"method": "one_factor", "parameter": "insurance.accident_p", "values": [0.2]},
                                           "agents": ["arbitrage", "conservative"], "seeds": {"set": "smoke", "count": 2}, "limits": {"max_games": 50},
                                           "comparisons": [{"a": "conservative", "b": "arbitrage"}]}))
            run = lambda *a: subprocess.run([sys.executable, "-m", "im_balance_lab", *a, str(sp_path), "--state", d + "/s"], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(run("run", "--quiet").returncode, 0)
            self.assertEqual(run("export").returncode, 0)
            ex = Path(d) / "s/export"
            self.assertEqual(sorted(p.name for p in ex.iterdir()),
                             ["agents.csv", "aggregate.json", "evaluation.json", "failures.json", "manifest.json", "report.md", "runs.jsonl", "sets.csv"])
            man = json.loads((ex / "manifest.json").read_text())
            self.assertIn("OP-BAL-06", man["question_definitions"])
            rid = json.loads((ex / "runs.jsonl").read_text().splitlines()[3])["run_id"]
            rep = subprocess.run([sys.executable, "-m", "im_balance_lab", "reproduce", str(sp_path), rid, "--state", d + "/s"], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(rep.returncode, 0, rep.stdout + rep.stderr)
            self.assertTrue(json.loads(rep.stdout)["identical_record"])
            r1 = run("round", "--hypothesis", "test")
            self.assertNotEqual(r1.returncode, 0)                                  # missing positional round dir -> argparse error
            rd = Path(d) / "experiments/round-901"
            ok = subprocess.run([sys.executable, "-m", "im_balance_lab", "round", str(sp_path), str(rd), "--state", d + "/s", "--hypothesis", "test"],
                                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stderr)
            for f in ("README.md", "params.json", "params_diff.json", "manifest.json", "summary.json", "results/runs.jsonl"):
                self.assertTrue((rd / f).exists(), f)
            again = subprocess.run([sys.executable, "-m", "im_balance_lab", "round", str(sp_path), str(rd), "--state", d + "/s", "--hypothesis", "x"],
                                   cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(again.returncode, 0)
            self.assertIn("immutable", again.stderr)


if __name__ == "__main__":
    unittest.main()
