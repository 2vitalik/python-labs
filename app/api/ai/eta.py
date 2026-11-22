"""How long the helper thinks (T400), for the panel's «зазвичай 15–30 с»: seconds ≈ a + b·size + c·things, size — the
characters of the student's part of the message, things — the game's parts and rules the model reads in «Уже є в грі»
(ai/call.py); the band ×lo … ×hi — how far the calls stray from it (ai/eta_fit.py). Three kinds: step 1's outline, step 2's
cards from it, the direct path. a and b are T392's, 26 calls a step on the real model; c — rough, from one big game. From 8
successful calls of its own a kind is fitted to its newest 300, recomputed at most once in ten minutes; calls written
before `things` was kept stay out."""
import time

from ai.eta_fit import fit
from models.draft import Draft

# a kind → the call's step, the draft's mode
KINDS = {"outline": ("outline", "outline"), "cards": ("cards", "outline"), "direct": ("cards", "cards")}
SEED = {"outline": (5.1, 0.0072, 0.38), "cards": (7.9, 0.0265, 0.35), "direct": (7.9, 0.0265, 0.35)}  # a, b, c
NEWEST, EVERY = 300, 600  # calls to fit on, at most; seconds the numbers hold
cache: dict = {}  # at — time.monotonic(), state


async def points(step: str, mode: str) -> list[tuple[int, int, float]]:
    """(size, things, seconds) of a kind's newest successful calls."""
    rows = await Draft.aggregate([
        {"$match": {"mode": mode, "calls.things": {"$exists": True}}}, {"$sort": {"created_at": -1}}, {"$unwind": "$calls"},
        {"$match": {"calls.step": step, "calls.error": "", "calls.seconds": {"$gt": 0}, "calls.size": {"$gt": 0},
                    "calls.things": {"$exists": True}}},
        {"$limit": NEWEST}, {"$project": {"_id": 0, "size": "$calls.size", "things": "$calls.things", "seconds": "$calls.seconds"}}]).to_list()
    return [(r["size"], r["things"], r["seconds"]) for r in rows]


async def state() -> dict:
    """{outline, cards, direct}: each {a, b, c, lo, hi, n}; n — the site's own successful calls behind the numbers."""
    if not cache or time.monotonic() - cache["at"] > EVERY:
        cache.update(at=time.monotonic(), state={k: fit(await points(*KINDS[k]), SEED[k]) for k in KINDS})
    return cache["state"]
