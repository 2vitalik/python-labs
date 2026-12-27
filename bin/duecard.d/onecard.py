"""One student × one lab: the deadline, what there was by it (kept as written — cardstore.py), what came later, the hint."""
from datetime import UTC, datetime

import agentsaid
import claimed
import clover
import codefacts
import demovideo
import lights
import owndue
from course import SCRIPT, iso

import scan


def build(base, user: dict, lab: int, rules) -> dict:
    due = owndue.own(base, user, lab)
    card = {"v": SCRIPT, "nick": user["nick"], "group": user.get("group") or "", "lab": lab, "due": due}
    at = datetime.fromisoformat(due["own"]) if due["own"] else None
    if not at or at > base.at:  # no date, or the copy was taken before it: nothing to freeze yet
        return card | {"at_due": None, "later": None, "hint": {"all": "wait"}}
    email = user["email"]
    game, days, videos, mark = base.games.get(email), base.days.get(email, []), base.videos.get(email, {}), base.marks.get((email, lab))
    prev = owndue.own(base, user, lab - 1)["own"]  # the lab's window opens where the previous deadline closed
    try:
        code, code_later, found = codefacts.code(base, user, lab, at, datetime.fromisoformat(prev) if prev else None, rules)
    except Exception as e:  # noqa: BLE001 — a clone git cannot read must not cost the others their cards
        code, code_later, found = {"clone": True, "error": f"{type(e).__name__}: {e}"[:200]}, {}, None
    demo, demo_later = demovideo.demo(videos, lab, at)
    wood = clover.at_due(days, due, lab)
    cards = claimed.on_day(base, game, wood["day"]) if game else set()
    card |= {
        "at_due": {"code": code, "demo": demo, "wood": wood, "claims": claimed.match(cards, found)},
        "later": {"code": code_later, "demo": demo_later, "wood": clover.later(days, due["day"], lab, wood["wood"]),
                  "plan": (game or {}).get("defense", ""), "defense": demovideo.defended(base.defenses.get(email, []), videos)},
        "agent": agentsaid.said(user["nick"], lab, code.get("cut"), at),
        "word": {"met": mark.met, "grace": bool(mark.grace)} if mark and mark.met is not None else None,
        "src": {"base": base.name, "copy": base.label.get("file"), "base_at": iso(base.at), "engine": scan.ENGINE, "script": SCRIPT,
                "built_at": iso(datetime.now(UTC))},
    }
    return card | {"hint": lights.of(card)}
