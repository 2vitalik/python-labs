"""☘️ of the description by a deadline (T499 Q1): the game as its page showed it when the deadline's day ended (game_days) —
the main number; the level it gave; the day each level was first held; and what the page says of that deadline today
(the trail: what was claimed by then, at today's prices) — the second number, a flag where the two give another level."""
from datetime import date

from course import NEED, PLANS


def shown(d: dict) -> float:
    """What «Моя гра» wrote as «є»: everything claimed, the cards asked for too (grade.js allOf)."""
    w = d["page"]["coins"]["wood"]
    return round(w.get("claimed", 0) + w.get("asked", 0), 1)


def level(wood: float, lab: int) -> str:
    return next((p for p in reversed(PLANS) if wood >= NEED[lab][p]), "")


def trail(d: dict, lab: int) -> dict:
    return next((r for r in d["page"]["coins"].get("trail", []) if r["lab"] == lab), {})


def at_due(days: list[dict], due: dict, lab: int) -> dict:
    """The last page not later than the deadline's day: a day without one is the same as the day before."""
    d = next((d for d in reversed(days) if d["day"] <= due["day"]), None)
    if not d:
        return {"day": None, "wood": 0, "level": "", "plan": "", "game": False}  # no game yet, or made after the deadline
    said = trail(d, lab)
    return {"day": d["day"], "wood": shown(d), "level": level(shown(d), lab), "plan": d["page"].get("game", {}).get("defense", ""), "game": True,
            "said": said.get("wood") if said.get("past") and said.get("due", "")[:16] == due["own"][:16] else None}


def later(days: list[dict], due_day: str, lab: int, held: float) -> dict:
    """Per level: held on the deadline's day or not, the first day it was — before the deadline or after — and how late."""
    plans = {}
    for p in PLANS:
        on_due = held >= NEED[lab][p]
        first = next((d["day"] for d in days if shown(d) >= NEED[lab][p] and (on_due or d["day"] > due_day)), None)
        gap = (date.fromisoformat(first) - date.fromisoformat(due_day)).days if first else None
        plans[p] = {"need": NEED[lab][p], "on_due": on_due, "day": first, "late": 0 if on_due else gap}
    now = trail(days[-1], lab).get("wood") if days else None
    return {"plans": plans, "now": now, "now_level": level(now, lab) if now is not None else "", "now_day": days[-1]["day"] if days else None}
