"""Minimal dependency-free SVG charts for committed reports (no matplotlib in the lab environment).

Charts use a neutral palette, a light background and plain text labels so they read on GitHub in either theme.
"""
import math

INK, MUTED, GRID, BG = "#1f2328", "#59636e", "#d8dee4", "#ffffff"
PALETTE = ["#2f6fb2", "#d0782a", "#3f9b5a", "#b8434f", "#7a5bb5", "#8c6d3f", "#c45fa0", "#5f7f8f"]


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _fmt(v):
    a = abs(v)
    if a >= 1e6:
        return f"{v / 1e6:.1f}M"
    if a >= 1e3:
        return f"{v / 1e3:.0f}k" if a >= 1e4 else f"{v / 1e3:.1f}k"
    return f"{v:.0f}" if a >= 10 else f"{v:.2g}"


def _doc(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" font-size="12">'
            f'<rect width="{w}" height="{h}" fill="{BG}"/><text x="12" y="20" font-size="14" font-weight="bold" fill="{INK}">{_esc(title)}</text>'
            + "".join(body) + "</svg>\n")


def _log_ticks(lo, hi):
    out, e = [], math.floor(math.log10(lo))
    while 10 ** e <= hi * 1.0001:
        for m in (1, 2, 5):
            v = m * 10 ** e
            if lo <= v <= hi:
                out.append(v)
        e += 1
    return out


def _lin_ticks(lo, hi, n=5):
    span = hi - lo or 1
    step = 10 ** math.floor(math.log10(span / n))
    for m in (1, 2, 5, 10):
        if span / (step * m) <= n:
            step *= m
            break
    t, out = math.ceil(lo / step) * step, []
    while t <= hi + 1e-9:
        out.append(round(t, 10))
        t += step
    return out


def hbox(rows, title, xlabel, log=True, ref=None, floor=1000.0, lw=150):
    """Horizontal box plot. rows: [(label, {p05,p25,median,p75,p95})] top to bottom. Log axes clip values below `floor`."""
    w, rh, top = 610 + lw, 22, 40
    h = top + rh * len(rows) + 50
    vals = [v for _, q in rows for k, v in q.items() if k in ("p05", "p95") and v is not None]
    lo, hi = min(vals), max(vals)
    if log:
        lo = max(lo, floor)
        lo, hi = 10 ** math.floor(math.log10(lo)), 10 ** math.ceil(math.log10(hi))
        X = lambda v: lw + (w - lw - 20) * (math.log10(max(v, lo)) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
        ticks = _log_ticks(lo, hi)
    else:
        pad = (hi - lo) * 0.05 or 1
        lo, hi = lo - pad, hi + pad
        X = lambda v: lw + (w - lw - 20) * (v - lo) / (hi - lo)
        ticks = _lin_ticks(lo, hi)
    b = []
    yb = top + rh * len(rows)
    last = -1e9
    for t in ticks:
        b.append(f'<line x1="{X(t):.1f}" y1="{top - 4}" x2="{X(t):.1f}" y2="{yb}" stroke="{GRID}"/>')
        if X(t) - last >= 38:
            b.append(f'<text x="{X(t):.1f}" y="{yb + 14}" text-anchor="middle" fill="{MUTED}">{_fmt(t)}</text>')
            last = X(t)
    if ref is not None:
        b.append(f'<line x1="{X(ref):.1f}" y1="{top - 4}" x2="{X(ref):.1f}" y2="{yb}" stroke="{PALETTE[3]}" stroke-dasharray="4 3"/>')
    for i, (lab, q) in enumerate(rows):
        y = top + rh * i + rh / 2
        b.append(f'<text x="{lw - 8}" y="{y + 4}" text-anchor="end" fill="{INK}">{_esc(lab)}</text>')
        b.append(f'<line x1="{X(q["p05"]):.1f}" y1="{y}" x2="{X(q["p95"]):.1f}" y2="{y}" stroke="{MUTED}"/>')
        x1, x2 = X(q["p25"]), X(q["p75"])
        b.append(f'<rect x="{x1:.1f}" y="{y - 7}" width="{max(x2 - x1, 1):.1f}" height="14" fill="{PALETTE[0]}" fill-opacity="0.35" stroke="{PALETTE[0]}"/>')
        b.append(f'<line x1="{X(q["median"]):.1f}" y1="{y - 8}" x2="{X(q["median"]):.1f}" y2="{y + 8}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<text x="{(lw + w) / 2}" y="{h - 14}" text-anchor="middle" fill="{MUTED}">{_esc(xlabel)}</text>')
    return _doc(w, h, b, title)


def hbar(rows, title, xlabel, ci=None, zero=0.0, fmt=_fmt, lw=190):
    """Horizontal bars (may be negative) with optional CI whiskers. rows: [(label, value, (lo, hi) or None)]."""
    w, rh, top = 570 + lw, 22, 40
    h = top + rh * len(rows) + 50
    vals = [v for _, v, _ in rows] + [x for _, _, c in rows if c for x in c] + [zero]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * 0.08 or 1
    lo, hi = lo - (pad if lo < zero else 0), hi + pad
    X = lambda v: lw + (w - lw - 60) * (v - lo) / (hi - lo)
    b, yb = [], top + rh * len(rows)
    for t in _lin_ticks(lo, hi):
        b.append(f'<line x1="{X(t):.1f}" y1="{top - 4}" x2="{X(t):.1f}" y2="{yb}" stroke="{GRID}"/>'
                 f'<text x="{X(t):.1f}" y="{yb + 14}" text-anchor="middle" fill="{MUTED}">{fmt(t)}</text>')
    b.append(f'<line x1="{X(zero):.1f}" y1="{top - 4}" x2="{X(zero):.1f}" y2="{yb}" stroke="{INK}"/>')
    for i, (lab, v, c) in enumerate(rows):
        y = top + rh * i + rh / 2
        col = PALETTE[0] if v >= zero else PALETTE[1]
        x0, x1 = sorted((X(zero), X(v)))
        b.append(f'<text x="{lw - 8}" y="{y + 4}" text-anchor="end" fill="{INK}">{_esc(lab)}</text>'
                 f'<rect x="{x0:.1f}" y="{y - 7}" width="{max(x1 - x0, 1):.1f}" height="14" fill="{col}" fill-opacity="0.8"/>')
        if c:
            b.append(f'<line x1="{X(c[0]):.1f}" y1="{y}" x2="{X(c[1]):.1f}" y2="{y}" stroke="{INK}"/>'
                     f'<line x1="{X(c[0]):.1f}" y1="{y - 5}" x2="{X(c[0]):.1f}" y2="{y + 5}" stroke="{INK}"/>'
                     f'<line x1="{X(c[1]):.1f}" y1="{y - 5}" x2="{X(c[1]):.1f}" y2="{y + 5}" stroke="{INK}"/>')
        b.append(f'<text x="{max(X(v), X(c[1]) if c else 0) + 6:.1f}" y="{y + 4}" fill="{MUTED}">{fmt(v)}</text>')
    b.append(f'<text x="{(lw + w) / 2}" y="{h - 14}" text-anchor="middle" fill="{MUTED}">{_esc(xlabel)}</text>')
    return _doc(w, h, b, title)


def lines(series, title, xlabel, ylabel, log=True):
    """series: [(label, [(x, y), ...])]. Direct labels at the line ends."""
    w, h, l, r, t, bt = 760, 420, 70, 150, 40, 50
    xs = [x for _, pts in series for x, _ in pts]
    ys = [y for _, pts in series for _, y in pts if y and y > 0]
    x0, x1 = min(xs), max(xs)
    if log:
        y0, y1 = 10 ** math.floor(math.log10(min(ys))), 10 ** math.ceil(math.log10(max(ys)))
        Y = lambda v: t + (h - t - bt) * (1 - (math.log10(max(v, y0)) - math.log10(y0)) / (math.log10(y1) - math.log10(y0)))
        yt = _log_ticks(y0, y1)
    else:
        y0, y1 = 0, max(ys) * 1.05
        Y = lambda v: t + (h - t - bt) * (1 - (v - y0) / (y1 - y0))
        yt = _lin_ticks(y0, y1)
    X = lambda v: l + (w - l - r) * (v - x0) / (x1 - x0)
    b = []
    for v in yt:
        b.append(f'<line x1="{l}" y1="{Y(v):.1f}" x2="{w - r}" y2="{Y(v):.1f}" stroke="{GRID}"/>'
                 f'<text x="{l - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="{MUTED}">{_fmt(v)}</text>')
    for v in _lin_ticks(x0, x1, 6):
        b.append(f'<text x="{X(v):.1f}" y="{h - bt + 16}" text-anchor="middle" fill="{MUTED}">{_fmt(v)}</text>')
    ends = []
    for i, (lab, pts) in enumerate(series):
        col = PALETTE[i % len(PALETTE)]
        d = " ".join(f"{'M' if j == 0 else 'L'}{X(x):.1f},{Y(y):.1f}" for j, (x, y) in enumerate(pts) if y and y > 0)
        b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"/>')
        ends.append((Y(pts[-1][1]), lab, col))
    last = -1e9
    for y, lab, col in sorted(ends):          # labels in end-value order, nudged apart minimally
        ly = max(y, last + 13)
        last = ly
        b.append(f'<text x="{w - r + 6}" y="{ly + 4:.1f}" fill="{col}">{_esc(lab)}</text>')
    b.append(f'<text x="{(l + w - r) / 2}" y="{h - 12}" text-anchor="middle" fill="{MUTED}">{_esc(xlabel)}</text>'
             f'<text x="14" y="{(t + h - bt) / 2}" transform="rotate(-90 14 {(t + h - bt) / 2})" text-anchor="middle" fill="{MUTED}">{_esc(ylabel)}</text>')
    return _doc(w, h, b, title)


def heatmap(rows, cols, cells, title, note, fmt=_fmt):
    """cells[(row, col)] = value (diverging around 0). rows/cols: labels."""
    cw, ch, l, t = 150, 44, 170, 60
    w, h = max(l + cw * len(cols) + 20, 12 + 6.2 * len(note)), t + ch * len(rows) + 50
    m = max(abs(v) for v in cells.values() if v is not None) or 1
    b = []
    for j, c in enumerate(cols):
        b.append(f'<text x="{l + cw * j + cw / 2}" y="{t - 8}" text-anchor="middle" fill="{INK}">{_esc(c)}</text>')
    for i, r in enumerate(rows):
        b.append(f'<text x="{l - 8}" y="{t + ch * i + ch / 2 + 4}" text-anchor="end" fill="{INK}">{_esc(r)}</text>')
        for j, c in enumerate(cols):
            v = cells.get((r, c))
            if v is None:
                fill, txt = "#f2f2f2", "n/a"
            else:
                a = min(abs(v) / m, 1)
                base = (47, 111, 178) if v >= 0 else (208, 120, 42)
                fill = "#%02x%02x%02x" % tuple(int(255 - (255 - x) * (0.15 + 0.75 * a)) for x in base)
                txt = fmt(v)
            b.append(f'<rect x="{l + cw * j + 2}" y="{t + ch * i + 2}" width="{cw - 4}" height="{ch - 4}" fill="{fill}"/>'
                     f'<text x="{l + cw * j + cw / 2}" y="{t + ch * i + ch / 2 + 4}" text-anchor="middle" fill="{INK}">{txt}</text>')
    b.append(f'<text x="12" y="{h - 14}" fill="{MUTED}">{_esc(note)}</text>')
    return _doc(w, h, b, title)
