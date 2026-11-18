"""SQLite experiment store (stdlib sqlite3, WAL). One database per experiment plan, or per partition shard.

The database is the source of truth: every state change is one transaction, so a crash leaves each run either
fully recorded or not started. JSONL/CSV/JSON exports are regenerated from it on demand.

Run status:  planned -> running -> completed | incomplete | failed      (terminal, deterministic outcomes)
                                -> error (harness exception; retried up to retry.max_attempts, then error stays)
A row left 'running' by a crash or kill is reset to 'planned' when the store is reopened.
"""
import json, sqlite3, time
from pathlib import Path

from . import STORE_SCHEMA_VERSION

TERMINAL = ("completed", "incomplete", "failed")

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS parameter_sets (name TEXT PRIMARY KEY, ord INTEGER NOT NULL, values_json TEXT NOT NULL,
    overrides_json TEXT NOT NULL, config_fingerprint TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS runs (run_id TEXT PRIMARY KEY, idx INTEGER NOT NULL UNIQUE, kind TEXT NOT NULL, set_name TEXT NOT NULL,
    agent_label TEXT NOT NULL, agent_name TEXT NOT NULL, agent_config_json TEXT NOT NULL, engine_seed INTEGER NOT NULL,
    agent_seed INTEGER NOT NULL, rep INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'planned', attempts INTEGER NOT NULL DEFAULT 0,
    last_error TEXT, started REAL, finished REAL, runtime REAL, net_worth REAL, record_json TEXT, metrics_json TEXT,
    CHECK (status IN ('planned','running','completed','incomplete','failed','error')));
CREATE INDEX IF NOT EXISTS runs_set_agent ON runs(set_name, agent_label);
CREATE INDEX IF NOT EXISTS runs_status ON runs(status);
CREATE TABLE IF NOT EXISTS failures (run_id TEXT NOT NULL, attempt INTEGER NOT NULL, at REAL NOT NULL, kind TEXT NOT NULL, error TEXT,
    PRIMARY KEY (run_id, attempt));
"""


class StoreError(RuntimeError):
    pass


class Store:
    def __init__(self, path, readonly=False):
        self.path = Path(path)
        if readonly:   # never modifies the file (collected snapshots must keep their verified sha256)
            self.db = sqlite3.connect(f"file:{self.path}?mode=ro", uri=True, timeout=30, isolation_level=None)
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(self.path), timeout=30, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=NORMAL")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)

    def close(self):
        self.db.close()

    # ------------------------------------------------------------------ plan
    def init_plan(self, spec, plan):
        """Store the plan once. Re-initialising with the same plan is a no-op; a different plan is refused."""
        cur = self.get_meta("plan_id")
        if cur and cur != plan["plan_id"]:
            raise StoreError(f"store already holds plan {cur}; refusing plan {plan['plan_id']} (use a new directory)")
        if cur:
            return False
        with self._tx():
            for k, v in {"store_schema_version": STORE_SCHEMA_VERSION, "plan_id": plan["plan_id"], "spec": spec,
                         "deps": plan["deps"], "seeds": plan["seeds"], "agents": plan["agents"], "rejected_sets": plan["rejected"],
                         "created": round(time.time(), 3)}.items():
                self.db.execute("INSERT INTO meta VALUES (?, ?)", (k, json.dumps(v, sort_keys=True)))
            for i, ps in enumerate(plan["parameter_sets"]):
                self.db.execute("INSERT INTO parameter_sets VALUES (?,?,?,?,?)", (ps["name"], i, json.dumps({"values": ps["values"],
                                "raw_overrides": ps.get("raw_overrides", {})}, sort_keys=True), json.dumps(ps["overrides"], sort_keys=True), ps["config_fingerprint"]))
            self.db.executemany("INSERT INTO runs (run_id, idx, kind, set_name, agent_label, agent_name, agent_config_json, engine_seed, agent_seed, rep) "
                                "VALUES (?,?,?,?,?,?,?,?,?,?)",
                                [(r["run_id"], r["idx"], r["kind"], r["set_name"], r["agent_label"], r["agent_name"],
                                  json.dumps(r["agent_config"], sort_keys=True), r["engine_seed"], r["agent_seed"], r["rep"]) for r in plan["runs"]])
        return True

    def get_meta(self, key):
        row = self.db.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return json.loads(row[0]) if row else None

    def parameter_sets(self):
        return [{"name": n, **json.loads(v), "overrides": json.loads(o), "config_fingerprint": f}
                for n, v, o, f in self.db.execute("SELECT name, values_json, overrides_json, config_fingerprint FROM parameter_sets ORDER BY ord")]

    # ------------------------------------------------------------------ run state
    def recover(self):
        """Runs left 'running' (killed process) go back to 'planned'. Returns how many."""
        with self._tx():
            n = self.db.execute("UPDATE runs SET status='planned', started=NULL WHERE status='running'").rowcount
        return n

    def next_runs(self, max_attempts, partition=None, limit=None):
        q = "SELECT run_id, idx FROM runs WHERE (status='planned' OR (status='error' AND attempts < ?)) ORDER BY idx"
        rows = self.db.execute(q, (max_attempts,)).fetchall()
        if partition:
            k, n = partition
            rows = [r for r in rows if r[1] % n == k]
        ids = [r[0] for r in rows]
        return ids[:limit] if limit is not None else ids

    def run_row(self, run_id):
        cols = [c[1] for c in self.db.execute("PRAGMA table_info(runs)")]
        row = self.db.execute("SELECT * FROM runs WHERE run_id=?", (run_id,)).fetchone()
        return dict(zip(cols, row)) if row else None

    def claim(self, run_id):
        """planned/error -> running, attempts+1. Returns False if another process claimed it first."""
        with self._tx():
            n = self.db.execute("UPDATE runs SET status='running', attempts=attempts+1, started=? WHERE run_id=? AND status IN ('planned','error')",
                                (time.time(), run_id)).rowcount
        return n == 1

    def finish(self, run_id, status, record, metrics, runtime):
        if status not in TERMINAL:
            raise StoreError(f"bad terminal status {status}")
        with self._tx():
            n = self.db.execute("UPDATE runs SET status=?, finished=?, runtime=?, net_worth=?, record_json=?, metrics_json=?, last_error=? "
                                "WHERE run_id=? AND status='running'",
                                (status, time.time(), runtime, record.get("net_worth") if record else None,
                                 json.dumps(record, sort_keys=True, separators=(",", ":")) if record is not None else None,
                                 json.dumps(metrics, sort_keys=True, separators=(",", ":")) if metrics is not None else None,
                                 record.get("error") if record else None, run_id)).rowcount
            if n != 1:
                raise StoreError(f"run {run_id} was not running (duplicate completion?)")
            if status == "failed":
                self.db.execute("INSERT OR REPLACE INTO failures SELECT run_id, attempts, ?, 'agent_failure', last_error FROM runs WHERE run_id=?",
                                (time.time(), run_id))

    def error(self, run_id, message):
        with self._tx():
            self.db.execute("UPDATE runs SET status='error', last_error=?, finished=? WHERE run_id=? AND status='running'",
                            (message[:4000], time.time(), run_id))
            self.db.execute("INSERT OR REPLACE INTO failures SELECT run_id, attempts, ?, 'harness_error', ? FROM runs WHERE run_id=?",
                            (time.time(), message[:4000], run_id))

    def counts(self):
        out = {s: 0 for s in ("planned", "running", "completed", "incomplete", "failed", "error")}
        for s, n in self.db.execute("SELECT status, COUNT(*) FROM runs GROUP BY status"):
            out[s] = n
        out["total"] = sum(out.values())
        return out

    def failures(self):
        return [dict(zip(("run_id", "attempt", "at", "kind", "error"), r)) for r in self.db.execute("SELECT * FROM failures ORDER BY run_id, attempt")]

    def completed(self, kind=None):
        q = "SELECT run_id, kind, set_name, agent_label, agent_name, engine_seed, agent_seed, status, net_worth, record_json, metrics_json, runtime FROM runs WHERE status IN ('completed','incomplete','failed')"
        args = ()
        if kind:
            q += " AND kind=?"
            args = (kind,)
        for r in self.db.execute(q + " ORDER BY idx", args):
            yield {"run_id": r[0], "kind": r[1], "set_name": r[2], "agent_label": r[3], "agent_name": r[4], "engine_seed": r[5],
                   "agent_seed": r[6], "status": r[7], "net_worth": r[8], "record": json.loads(r[9]) if r[9] else None,
                   "metrics": json.loads(r[10]) if r[10] else None, "runtime": r[11]}

    def integrity(self):
        problems = []
        if self.db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            problems.append("sqlite integrity_check failed")
        n = self.db.execute("SELECT COUNT(*) FROM runs WHERE status='completed' AND (record_json IS NULL OR net_worth IS NULL)").fetchone()[0]
        if n:
            problems.append(f"{n} completed runs without record or net worth")
        n = self.db.execute("SELECT COUNT(*) FROM runs WHERE status IN ('incomplete','failed') AND net_worth IS NOT NULL").fetchone()[0]
        if n:
            problems.append(f"{n} non-completed runs carry a net worth")
        return problems

    def snapshot(self, dest):
        """Consistent copy of this store (SQLite online backup), safe while other workers keep writing.
        Returns {path, sha256, bytes, plan_id, counts}."""
        import hashlib, os
        dest = Path(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_name(dest.name + ".tmp")
        if tmp.exists():
            tmp.unlink()
        out = sqlite3.connect(str(tmp))
        self.db.backup(out)
        out.execute("PRAGMA journal_mode=DELETE")
        out.close()
        os.replace(tmp, dest)
        h = hashlib.sha256(dest.read_bytes()).hexdigest()
        return {"path": str(dest), "sha256": h, "bytes": dest.stat().st_size, "plan_id": self.get_meta("plan_id"), "counts": self.counts()}

    # ------------------------------------------------------------------ merge (partition shards)
    def merge_from(self, other_path):
        """Copy terminal runs from a shard store with the same plan. Identical runs are skipped; conflicting results refused."""
        other = Store(other_path, readonly=True)
        try:
            if other.get_meta("plan_id") != self.get_meta("plan_id"):
                raise StoreError("shard belongs to a different plan")
            added = 0
            with self._tx():
                for r in other.db.execute("SELECT run_id, status, attempts, last_error, started, finished, runtime, net_worth, record_json, metrics_json FROM runs WHERE status IN ('completed','incomplete','failed')"):
                    mine = self.db.execute("SELECT status, record_json FROM runs WHERE run_id=?", (r[0],)).fetchone()
                    if mine is None:
                        raise StoreError(f"run {r[0]} not in this plan")
                    if mine[0] in TERMINAL:
                        if _strip(mine[1]) != _strip(r[8]):
                            raise StoreError(f"run {r[0]}: conflicting results between stores")
                        continue
                    self.db.execute("UPDATE runs SET status=?, attempts=?, last_error=?, started=?, finished=?, runtime=?, net_worth=?, record_json=?, metrics_json=? WHERE run_id=?",
                                    (*r[1:], r[0]))
                    added += 1
            return added
        finally:
            other.close()

    # ------------------------------------------------------------------ helpers
    class _Tx:
        def __init__(self, db):
            self.db = db

        def __enter__(self):
            self.db.execute("BEGIN IMMEDIATE")

        def __exit__(self, et, ev, tb):
            self.db.execute("COMMIT" if et is None else "ROLLBACK")
            return False

    def _tx(self):
        return Store._Tx(self.db)


def _strip(record_json):
    if record_json is None:
        return None
    r = json.loads(record_json)
    r.pop("runtime", None)
    return r
