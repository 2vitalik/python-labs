"""How long the helper thinks (T400), for the panel's «зазвичай 15–30 с»: seconds ≈ a + b·size, size — the characters of
the student's part of the message (ai/call.py), the band ×lo … ×hi — how far the calls stray from the line. Three kinds:
step 1's outline, step 2's cards from it, the direct path. The seeds are T392's, 26 calls a step on the real model; from 8
successful calls of its own a kind is fitted to its newest 300, recomputed at most once in ten minutes."""
import time
from statistics import fmean, pstdev, quantiles

from models.draft import Draft

# a kind → the call's step, the draft's mode
KINDS = {"outline": ("outline", "outline"), "cards": ("cards", "outline"), "direct": ("cards", "cards")}
SEED = {"outline": (5.1, 0.0072), "cards": (7.9, 0.0265), "direct": (7.9, 0.0265)}  # a, b
BAND = (0.8, 1.25)
ENOUGH, NEWEST, EVERY = 8, 300, 600  # calls to fit on: at least, at most; seconds the numbers hold
SPREAD = 0.25  # sizes that stray from their mean less than this share of it say nothing of the slope
cache: dict = {}  # at — time.monotonic(), state


async def points(step: str, mode: str) -> list[tuple[int, float]]:
    """(size, seconds) of a kind's newest successful calls."""
    rows = await Draft.aggregate([
        {"$match": {"mode": mode, "calls.seconds": {"$exists": True}}}, {"$sort": {"created_at": -1}}, {"$unwind": "$calls"},
        {"$match": {"calls.step": step, "calls.error": "", "calls.seconds": {"$gt": 0}, "calls.size": {"$gt": 0}}},
        {"$limit": NEWEST}, {"$project": {"_id": 0, "size": "$calls.size", "seconds": "$calls.seconds"}}]).to_list()
    return [(r["size"], r["seconds"]) for r in rows]


def fit(pts: list[tuple[int, float]], seed: tuple[float, float]) -> dict:
    """The straight line by least squares, b ≥ 0, a ≥ 1; the band — the 15th and 85th percentile of actual ÷ expected."""
    (a, b), (lo, hi) = seed, BAND
    if len(pts) >= ENOUGH:
        xs, ys = zip(*pts)
        mx, my = fmean(xs), fmean(ys)
        if pstdev(xs) >= SPREAD * mx:
            b = max(0.0, sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x in xs))
        a = max(1.0, my - b * mx)
        q = quantiles([y / (a + b * x) for x, y in pts], n=100, method="inclusive")
        lo, hi = min(1.0, max(0.5, q[14])), min(2.5, max(1.0, q[84]))
    return {"a": round(a, 2), "b": round(b, 5), "lo": round(lo, 2), "hi": round(hi, 2), "n": len(pts)}


async def state() -> dict:
    """{outline, cards, direct}: each {a, b, lo, hi, n}; n — the site's own successful calls behind the numbers."""
    if not cache or time.monotonic() - cache["at"] > EVERY:
        cache.update(at=time.monotonic(), state={k: fit(await points(*KINDS[k]), SEED[k]) for k in KINDS})
    return cache["state"]
