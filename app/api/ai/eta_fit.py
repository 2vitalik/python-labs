"""The fit behind the helper's estimate (T400, ai/eta.py): seconds ≈ a + b·size + c·things by least squares on the calls
themselves — through the means, so the intercept follows from the two slopes. A feature whose values barely spread says
nothing of its slope: it keeps the seed's and is taken off first; a slope below zero is held at zero and the other one
refitted alone; a solve that cannot tell the two apart or comes out wild falls back to the seeds, only a fitted. The band
×lo … ×hi — the 15th and 85th percentile of actual ÷ expected."""
from statistics import fmean, pstdev, quantiles

BAND = (0.8, 1.25)
ENOUGH = 8  # calls a kind needs before its own numbers replace the seeds
SPREAD = 0.25  # values that stray from their mean less than this share of it say nothing of a slope
WILD = 10  # a slope over this many times its seed is a solve gone wrong, not a slow model


def spread(values: list[float]) -> bool:
    return pstdev(values) > 0 and pstdev(values) >= SPREAD * fmean(values)


def dot(u: list[float], v: list[float]) -> float:
    return sum(p * q for p, q in zip(u, v))


def lsq(cols: list[list[float]], ys: list[float]) -> list[float] | None:
    """The slopes of ys on one or two columns, both centred; None — the two columns cannot be told apart."""
    d = [[x - fmean(c) for x in c] for c in cols]
    dy = [y - fmean(ys) for y in ys]
    if len(d) == 1:
        return [dot(d[0], dy) / dot(d[0], d[0])]
    p, q, r = dot(d[0], d[0]), dot(d[0], d[1]), dot(d[1], d[1])
    det = p * r - q * q
    if det <= 1e-9 * p * r:
        return None
    return [(r * dot(d[0], dy) - q * dot(d[1], dy)) / det, (p * dot(d[1], dy) - q * dot(d[0], dy)) / det]


def slopes(cols: list[list[float]], ys: list[float], seed: list[float]) -> list[float]:
    k, free = list(seed), [i for i, c in enumerate(cols) if spread(c)]
    rest = [y - sum(k[i] * cols[i][n] for i in range(len(cols)) if i not in free) for n, y in enumerate(ys)]
    while free:
        got = lsq([cols[i] for i in free], rest)
        if got is None or any(g > WILD * seed[i] for i, g in zip(free, got)):
            return list(seed)
        for i, g in zip(free, got):
            k[i] = max(0.0, g)
        if all(g >= 0 for g in got):
            break
        free = [i for i, g in zip(free, got) if g >= 0]
    return k


def fit(pts: list[tuple[int, int, float]], seed: tuple[float, float, float]) -> dict:
    """pts — (size, things, seconds) of a kind's own successful calls; seed — (a, b, c)."""
    (a, b, c), (lo, hi) = seed, BAND
    if len(pts) >= ENOUGH:
        xs, ts, ys = (list(v) for v in zip(*pts))
        b, c = slopes([xs, ts], ys, [b, c])
        a = max(1.0, fmean(y - b * x - c * t for x, t, y in pts))
        q = quantiles([y / (a + b * x + c * t) for x, t, y in pts], n=100, method="inclusive")
        lo, hi = min(1.0, max(0.5, q[14])), min(2.5, max(1.0, q[84]))
    return {"a": round(a, 2), "b": round(b, 5), "c": round(c, 3), "lo": round(lo, 2), "hi": round(hi, 2), "n": len(pts)}
