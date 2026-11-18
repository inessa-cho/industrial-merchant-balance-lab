"""Statistics: summaries, quantiles, deterministic bootstrap CIs, paired differences, sign test.

Bootstrap resampling uses the engine's portable PCG64 algorithm with a SHA-256-derived seed, so results are
identical on every platform.
"""
import hashlib, math
from statistics import mean, median, pstdev

QUANTILES = (0.05, 0.10, 0.25, 0.75, 0.90, 0.95)


def rng_for(*parts):
    from .deps import load
    load()
    from industrial_merchant.rng import PCG64
    d = hashlib.sha256(("im-balance-lab/" + "/".join(map(str, parts))).encode()).digest()
    return PCG64.from_seed(int.from_bytes(d[:16], "big"), int.from_bytes(d[16:], "big"))


def quantile(xs, q):
    s = sorted(xs)
    if not s:
        return None
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def describe(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"n": 0}
    out = {"n": len(xs), "mean": mean(xs), "median": median(xs), "sd": pstdev(xs) if len(xs) > 1 else 0.0, "min": min(xs), "max": max(xs)}
    out.update({f"p{int(q * 100):02d}": quantile(xs, q) for q in QUANTILES})
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out.items()}


def bootstrap_ci(xs, stat="mean", level=0.95, b=1000, key=()):
    """Percentile bootstrap CI (deterministic for a given key)."""
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return None
    f = mean if stat == "mean" else median
    g = rng_for("bootstrap", stat, *key)
    n = len(xs)
    vals = sorted(f([xs[g.below(n)] for _ in range(n)]) for _ in range(b))
    a = (1 - level) / 2
    return [round(vals[int(a * (b - 1))], 4), round(vals[int((1 - a) * (b - 1))], 4)]


def sign_test(diffs):
    w = sum(d > 0 for d in diffs)
    l = sum(d < 0 for d in diffs)
    n = w + l
    if not n:
        return None
    return round(min(1.0, 2 * sum(math.comb(n, k) for k in range(0, min(w, l) + 1)) / 2 ** n), 6)


def paired(a_by_seed, b_by_seed, key=()):
    seeds = sorted(set(a_by_seed) & set(b_by_seed))
    d = [a_by_seed[s] - b_by_seed[s] for s in seeds]
    return {"n": len(d), "diff": describe(d), "mean_ci95": bootstrap_ci(d, "mean", key=key), "a_wins": sum(x > 0 for x in d),
            "b_wins": sum(x < 0 for x in d), "sign_test_p": sign_test(d)}


def hhi(counts):
    tot = sum(counts.values())
    if not tot:
        return None
    return round(sum((v / tot) ** 2 for v in counts.values()), 6)


def effective_number(counts):
    h = hhi(counts)
    return round(1 / h, 4) if h else None
