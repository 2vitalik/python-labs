"""What the game claimed of code by the deadline against what the rules find on the cut — the measure of check_risk.match:
the cards a rule reads, each once; a card only a model can read is left out."""
from scan.types import FULL, PART, RULES


def on_day(base, game: dict, day: str | None) -> set[str]:
    """The cards claimed on the page of that day, the returned ones aside."""
    d = base.db.game_days.find_one({"game": game["_id"], "day": day}, {"page.claims.task": 1, "page.claims.status": 1}) if day else None
    return {c["task"] for c in d["page"].get("claims", []) if c.get("status") != "returned"} if d else set()


def match(cards: set[str], found: dict | None) -> dict | None:
    """`found` — {card: [state, note]} on the cut; {} — no commit by the deadline: nothing stands behind the claims."""
    if found is None:
        return None
    mine = sorted(t for t in cards if t in RULES)
    state = {t: found.get(t, ["none"])[0] for t in mine}
    return {"of": len(mine), "ok": sum(s == FULL for s in state.values()), "part": sum(s == PART for s in state.values()),
            "missing": [t for t in mine if state[t] not in (FULL, PART)]}
