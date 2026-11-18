"""Pinned dependencies: the engine and Agent Lab at exact commits (deps.lock.json).

``load()`` verifies, before any experiment:
  - each checkout's HEAD equals its pinned commit and its tracked source is unmodified;
  - engine ENGINE_VERSION and Agent Lab AGENT_LAB_VERSION equal the pinned versions;
  - Agent Lab's own engine.lock.json pins the same engine commit;
  - Agent Lab loads the engine from *this* lab's pinned engine checkout (IM_ENGINE_PATH).
It returns the imported modules and a metadata record (commits, versions, source fingerprints) written to every
experiment manifest. Nothing here modifies either dependency.
"""
import hashlib, json, os, platform, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = json.loads((ROOT / "deps.lock.json").read_text())


class DependencyError(RuntimeError):
    pass


def _git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True, check=True).stdout.strip()


def _fingerprint(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(str(p.name).encode() + b"\0" + p.read_bytes())
    return h.hexdigest()


def checkout(name):
    env = {"engine": "IM_BALANCE_ENGINE_PATH", "agent_lab": "IM_BALANCE_AGENT_LAB_PATH"}[name]
    return Path(os.environ.get(env) or ROOT / LOCK[name]["checkout"]).resolve()


def verify_checkout(name, tracked):
    path = checkout(name)
    problems = []
    if not path.exists():
        return path, None, [f"{name}: no checkout at {path}; run scripts/fetch_deps.sh"]
    try:
        head = _git(path, "rev-parse", "HEAD")
        dirty = _git(path, "status", "--porcelain", "--untracked-files=no", "--", *tracked)
    except (OSError, subprocess.CalledProcessError) as e:
        return path, None, [f"{name}: cannot read git state: {e}"]
    if head != LOCK[name]["commit"]:
        problems.append(f"{name}: HEAD {head} != pinned {LOCK[name]['commit']}")
    if dirty:
        problems.append(f"{name}: modified tracked files:\n{dirty}")
    return path, head, problems


_cache = None


def load():
    """Return (im, al, meta): the engine module, an Agent Lab namespace and dependency metadata. Cached."""
    global _cache
    if _cache:
        return _cache
    epath, ehead, p1 = verify_checkout("engine", ["industrial_merchant", "config", "data"])
    apath, ahead, p2 = verify_checkout("agent_lab", ["im_agent_lab", "engine.lock.json", "schemas"])
    problems = p1 + p2
    if apath.exists():
        al_lock = json.loads((apath / "engine.lock.json").read_text())
        if al_lock["commit"] != LOCK["engine"]["commit"]:
            problems.append(f"Agent Lab pins engine {al_lock['commit']}, Balance Lab pins {LOCK['engine']['commit']}")
    if problems:
        raise DependencyError("; ".join(problems))
    os.environ["IM_ENGINE_PATH"] = str(epath)          # Agent Lab must use this lab's pinned engine checkout
    for p in (str(apath), str(epath)):
        if p not in sys.path:
            sys.path.insert(0, p)
    import industrial_merchant as im
    import im_agent_lab
    from im_agent_lab import registry, metrics as al_metrics, runner as al_runner, engine as al_engine
    registry.names()   # load the built-in agents now: Agent Lab 0.1.0 skips them if anything registers first (known defect)
    if im.ENGINE_VERSION != LOCK["engine"]["version"]:
        raise DependencyError(f"engine version {im.ENGINE_VERSION} != {LOCK['engine']['version']}")
    if im_agent_lab.AGENT_LAB_VERSION != LOCK["agent_lab"]["version"]:
        raise DependencyError(f"Agent Lab version {im_agent_lab.AGENT_LAB_VERSION} != {LOCK['agent_lab']['version']}")
    if Path(al_engine.engine_path()) != epath:
        raise DependencyError("Agent Lab would load a different engine checkout")
    _, emeta = al_engine.load()
    if not emeta["pinned"]:
        raise DependencyError("Agent Lab reports the engine as unpinned: " + "; ".join(emeta["pin_problems"]))

    class AL:
        pass
    al = AL()
    al.registry, al.metrics, al.runner, al.version = registry, al_metrics, al_runner, im_agent_lab.AGENT_LAB_VERSION
    al.record_schema_version = im_agent_lab.RECORD_SCHEMA_VERSION
    meta = {
        "engine": {"commit": ehead, "version": im.ENGINE_VERSION, "source_fingerprint": emeta["engine_source_fingerprint"],
                   "rng": im.rng_record()["version"]},
        "agent_lab": {"commit": ahead, "version": im_agent_lab.AGENT_LAB_VERSION,
                      "source_fingerprint": _fingerprint(sorted((apath / "im_agent_lab").rglob("*.py")) + [apath / "engine.lock.json"]),
                      "record_schema_version": im_agent_lab.RECORD_SCHEMA_VERSION},
        "python": platform.python_version(), "platform": f"{platform.system()}-{platform.machine()}",
    }
    _cache = (im, al, meta)
    return _cache


def balance_lab_commit():
    try:
        head = _git(ROOT, "rev-parse", "HEAD")
        dirty = _git(ROOT, "status", "--porcelain", "--untracked-files=no", "--", "im_balance_lab", "registry", "specs", "schemas")
        return head + ("+dirty" if dirty else "")
    except Exception:
        return None
