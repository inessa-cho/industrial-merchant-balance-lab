"""Flip Farm job adapter (scripts/flip/im_farm_job.py) against the real farmjob.py, with a fake farm environment."""
import json, os, signal, sqlite3, subprocess, sys, tempfile, time, unittest
from pathlib import Path

from helpers import ROOT, ST, results

FARM_OPS = Path(os.environ.get("IM_TEST_FARM_OPS", Path.home() / "Development/hugging-face-farm/node/ops"))
JOB = ROOT / "scripts/flip/im_farm_job.py"
SPEC = {"spec_schema_version": "1.0", "experiment_id": "test-farm-job", "version": 1, "kind": "smoke",
        "question": {"refs": [], "text": "farm adapter test only"}, "baseline": {"name": "baseline"},
        "design": {"method": "one_factor", "parameter": "start.cash", "values": [2500]},
        "agents": ["passive", "arbitrage", "growth"], "seeds": {"set": "smoke", "count": 3}, "limits": {"max_games": 100}}


@unittest.skipUnless((FARM_OPS / "farmjob.py").exists(), "hugging-face-farm checkout with farmjob.py not found")
class TestFarmJob(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        (t / "job").mkdir()
        self.spec = ROOT / "specs" / f"_test_farm_job_{os.getpid()}_{id(self)}.json"
        self.spec.write_text(json.dumps(SPEC))
        self.addCleanup(self.spec.unlink)
        self.thermal = t / "thermal.json"
        self.thermal.write_text(json.dumps({"mode": "normal"}))
        (t / "health.json").write_text(json.dumps({"battery": {"temp_c": 25.0}}))
        self.env = {**os.environ, "FARM_OPS_DIR": str(FARM_OPS), "FARM_JOB_DIR": str(t / "job"), "FARM_OUTPUT_DIR": str(t / "job/out.tmp"),
                    "FARM_CHECKPOINT_DIR": str(t / "job/checkpoint"), "FARM_CONTROL": str(t / "job/control.json"),
                    "FARM_CPU_WORKERS": "4", "IM_FARM_THERMAL": str(self.thermal), "IM_FARM_HEALTH": str(t / "health.json")}
        self.state = t / "state"
        self.t = t

    def run_job(self, *extra, wait=True):
        cmd = [sys.executable, str(JOB), "--spec", str(self.spec.relative_to(ROOT)), "--state", str(self.state), *extra]
        if not wait:
            return subprocess.Popen(cmd, env=self.env, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return subprocess.run(cmd, env=self.env, cwd=ROOT, capture_output=True, text=True, timeout=600)

    def db(self):
        return sqlite3.connect(self.state / "state.sqlite")

    def progress(self):
        return json.loads((self.t / "job/progress.json").read_text())

    def test_bounded_job_two_workers_snapshot_and_merge(self):
        r = self.run_job("--workers", "2", "--max-runs", "8")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        n = self.db().execute("SELECT COUNT(*), MAX(attempts) FROM runs WHERE status='completed'").fetchone()
        self.assertGreaterEqual(n[0], 8)
        self.assertLessEqual(n[0], 9)                          # budget checked before each game: at most workers-1 extra
        self.assertEqual(n[1], 1)                              # no game ran twice
        out = self.t / "job/out.tmp"
        summ = json.loads((out / "im_job_summary.json").read_text())
        self.assertEqual(summ["integrity"], "ok")
        import hashlib, shutil
        self.assertEqual(hashlib.sha256((out / "state.sqlite").read_bytes()).hexdigest(), summ["snapshot"]["sha256"])
        p = self.progress()
        self.assertEqual((p["phase"], p["units_total"]), ("completed", 24))
        r2 = self.run_job("--workers", "2")                    # the rest, then compare with a single-process reference
        self.assertEqual(r2.returncode, 0, r2.stderr[-2000:])
        from im_balance_lab import spec as S, execute as E
        ref = ST.Store(self.t / "ref.sqlite")
        sp = S.load_spec(SPEC)
        ref.init_plan(sp, S.build_plan(sp))
        E.execute(ref)
        main = ST.Store(self.t / "merged.sqlite")
        main.init_plan(sp, S.build_plan(sp))
        before = hashlib.sha256((out / "state.sqlite").read_bytes()).hexdigest()
        main.merge_from(out / "state.sqlite")
        self.assertEqual(hashlib.sha256((out / "state.sqlite").read_bytes()).hexdigest(), before)   # sources opened read-only
        self.assertEqual(results(main), results(ref))         # snapshot delivered via merge = uninterrupted reference
        # Mac-side helper on a farm-style result directory (out/ + result.json with sha256)
        rd = self.t / "collected/job1"
        shutil.copytree(out, rd / "out")
        files = [{"path": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted((rd / "out").iterdir())]
        (rd / "result.json").write_text(json.dumps({"files": files}))
        m = subprocess.run([sys.executable, str(ROOT / "scripts/flip/merge_collected.py"), str(self.spec), str(rd), "--state", str(self.t / "mac")],
                           cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(m.returncode, 0, m.stdout[-3000:] + m.stderr[-2000:])
        rep = json.loads(m.stdout)
        self.assertEqual((rep["mac_counts"]["completed"], rep["device_cleanup_safe"]), (24, True))
        self.assertTrue(json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/flip/merge_collected.py"), str(self.spec), str(rd),
                                                  "--state", str(self.t / "mac")], cwd=ROOT, capture_output=True, text=True).stdout)["results"][0]["added"] == 0)
        (rd / "out/state.sqlite").write_bytes((rd / "out/state.sqlite").read_bytes()[:-10] + b"0123456789")
        bad = subprocess.run([sys.executable, str(ROOT / "scripts/flip/merge_collected.py"), str(self.spec), str(rd), "--state", str(self.t / "mac2")],
                             cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)                    # tampered snapshot refused

    def test_drain_then_resume(self):
        p = self.run_job("--workers", "1", wait=False)
        deadline = time.time() + 120
        while time.time() < deadline:
            if (self.t / "job/progress.json").exists() and self.progress().get("units_done", 0) >= 3:
                break
            time.sleep(0.05)
        (self.t / "job/control.json").write_text(json.dumps({"drain": True}))
        p.communicate(timeout=120)
        self.assertEqual(p.returncode, 86)
        c = self.db().execute("SELECT SUM(status='completed'), SUM(status='running') FROM runs").fetchone()
        self.assertTrue(3 <= c[0] < 24, c)
        self.assertEqual(c[1], 0)
        self.assertFalse((self.t / "job/out.tmp/state.sqlite").exists())   # no partial delivery on drain
        (self.t / "job/control.json").write_text(json.dumps({"drain": False}))
        r = self.run_job("--workers", "2")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        self.assertEqual(self.db().execute("SELECT COUNT(*), MAX(attempts) FROM runs WHERE status='completed'").fetchone(), (24, 1))

    def test_sigterm_stop_then_resume(self):
        p = self.run_job("--workers", "2", wait=False)
        deadline = time.time() + 120
        while time.time() < deadline:
            if (self.t / "job/progress.json").exists() and self.progress().get("units_done", 0) >= 2:
                break
            time.sleep(0.05)
        p.send_signal(signal.SIGTERM)
        p.communicate(timeout=120)
        self.assertEqual(p.returncode, 143)
        self.assertEqual(self.db().execute("SELECT COUNT(*) FROM runs WHERE status='running'").fetchone()[0], 0)
        r = self.run_job("--workers", "1")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        self.assertEqual(self.db().execute("SELECT COUNT(*), MAX(attempts) FROM runs WHERE status='completed'").fetchone(), (24, 1))

    def test_cooperative_throttle(self):
        self.thermal.write_text(json.dumps({"mode": "throttle"}))
        r = self.run_job("--workers", "1", "--max-runs", "4")
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        summ = json.loads((self.t / "job/out.tmp/im_job_summary.json").read_text())
        self.assertGreater(summ["worker_stats"][0]["throttle_sleep_s"], 0)
        self.assertGreaterEqual(summ["worker_stats"][0]["games"], 4)

    def test_storage_guard(self):
        r = self.run_job("--workers", "1", "--min-free-gb", "1000000000")
        self.assertEqual(r.returncode, 3)
        self.assertEqual(self.db().execute("SELECT COUNT(*) FROM runs WHERE status='completed'").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
