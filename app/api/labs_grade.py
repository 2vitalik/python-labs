"""The grade for the labs as its student reads it (T545). The number is the one in the teacher's table — the fields `fin-lab`
and `fin-calc`, written by the count of T541 — not a second count. Beside it what it is made of: the coins, the ceiling of
the defense, the deadlines (`dl-*`), only while these facts still give that number. The same formula with another ceiling
says what a defense would change. The lecturer's tests (`fin-test`) are not read here: a student hears them from the lecturer."""
import facts_defense
from core.models.field import FieldValue
from core.models.history import when
from core.models.user import User
from grading import DEFENSE, LABS, TOP
from models.game import Game
from models.video import Video

PASS = 60
CAPS = {way: top for way, (_, top) in DEFENSE.items()}
MISSED = ("late", "part", "none")  # `dl-sum` of a deadline missed, the teacher's leniency counted in
FIELDS = ("fin-lab", "fin-calc", "fin-was", "fin-delta", "fin-how", "fin-say", "dl-bare", "dl-cap", "dl-sum")


def count(coins: int, cap: int, balance: int) -> int:
    """The formula of T541: a deadline met is +1, missed −1; a plus lifts the ceiling too, 60 once reached is kept."""
    got = min(TOP, cap + max(0, balance), coins + balance)
    return max(got, PASS) if min(cap, coins) >= PASS else got


def card(v: dict, demo: bool = True) -> dict | None:
    """The fields of a student {column: value} and whether a demo video is there → the block of the page; None — no grade yet."""
    calc, word = v.get("fin-calc"), v.get("fin-lab")
    if calc is None and word is None:
        return None
    own = word is not None and word != calc  # the teacher's word by hand, over the count
    out = {"grade": calc if word is None else word, "word": own, "say": v.get("fin-say") or "", "ways": []}
    if calc is None:
        return out
    coins, cap, base = v.get("dl-bare"), v.get("dl-cap"), calc - (v.get("fin-delta") or 0)
    missed = [n for n in range(1, LABS + 1) if v.get(f"dl-sum.{n}") in MISSED]
    balance = LABS - 2 * len(missed)
    defended = str(v.get("fin-was") or "").startswith("захист")  # counted from the teacher's grade, not from the coins
    planned = v.get("fin-how") == "plan" and word is None  # `fin-calc` is under the ceiling of a defense not held yet
    known = calc == (min(TOP, base + max(0, balance)) if defended else coins is not None and cap and count(coins, cap, balance))
    if not known:  # the facts moved on since the count: the number alone — and none that stands on a defense only meant
        return None if planned else out
    lifts = not defended and not own and (planned or cap == CAPS["demo"])  # no defense yet: an async one still lifts the ceiling
    if planned:
        cap = CAPS["demo"]
        base, out["grade"] = min(cap, coins), count(coins, cap, balance)
    full = out["grade"]
    nodemo = lifts and not demo and full > PASS  # the demo is a must (score.md): without one — the pass alone
    if nodemo:
        out["grade"] = PASS
    lifted = count(coins, CAPS["async"], balance)
    ways = [("demo", full)] * nodemo + [("async", lifted)] * (lifts and lifted > full)
    return out | {"coins": coins, "cap": cap, "way": next((w for w, top in CAPS.items() if top == cap), ""), "defended": defended,
                  "base": base, "missed": missed, "balance": balance, "count": full if planned else calc, "nodemo": nodemo,
                  "demo": demo, "ways": [{"way": w, "grade": g} for w, g in ways]}


async def of(owner: User) -> dict | None:
    """…with when it was counted and — `held` — the kind of a defense that has come since (facts_defense.KIND), "" — none."""
    found = await FieldValue.find({"user": owner.email, "field": {"$in": FIELDS}}).to_list()
    game = await Game.find_one(Game.owner == owner.email)
    there = {"$or": [{"versions.0": {"$exists": True}}, {"need": "skip"}]}  # a link, or the teacher let the demo go
    demo = game and await Video.find({"game": game.id, "slot": {"$regex": "^demo"}} | there).count()
    if not (out := card({x.column: x.value for x in found}, bool(demo))):
        return None
    out["at"] = when(max(x.at for x in found if x.field in ("fin-lab", "fin-calc")))
    bare = out.get("way") == "demo" and not out["defended"] and not out["word"]
    way = bare and (await facts_defense.of([owner]))[owner.email]["way"]
    out["held"] = way["word"] if way and way["fact"] else ""
    return out
