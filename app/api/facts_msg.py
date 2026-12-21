"""What a student wrote that the site knows of (T459): their lines in the teacher's Telegram chat — caught through Chat
Automation or pasted (T230) — how many, the first and the last; and `gap`: is the chat from before the bot was linked there —
yes · unseen (linked, nothing earlier: worth pasting) · "" (no bot, or no date of the link)."""
from collections import defaultdict
from datetime import datetime

from core.models.history import when
from core.models.message import TgMessage
from core.models.user import User

TEXT = ("", "import")  # a message itself: not an edit, a deletion, a reaction or a member event


def gap(u: User, first: datetime | None) -> str:
    if u.tg_chat_id is None:
        return "yes" if first else ""
    if u.tg_linked_at is None:
        return ""
    return "yes" if first and first < u.tg_linked_at else "unseen"


async def of(users: list[User]) -> dict[str, dict]:
    """email → {n, first, last, gap}. A line is the student's by the email it carries, or — written before the link — by
    the Telegram id the student has now."""
    by_tg = {u.tg_chat_id: u.email for u in users if u.tg_chat_id}
    emails = {u.email for u in users}
    rows = TgMessage.get_pymongo_collection().find({"chat_type": "business", "dir": "in", "kind": {"$in": list(TEXT)},
                                                    "$or": [{"user": {"$in": list(emails)}}, {"from_id": {"$in": list(by_tg)}}]},
                                                   {"user": 1, "from_id": 1, "at": 1})
    at: dict[str, list[datetime]] = defaultdict(list)
    async for m in rows:
        if who := m.get("user") if m.get("user") in emails else by_tg.get(m.get("from_id")):
            at[who].append(m["at"].replace(tzinfo=None))
    out = {}
    for u in users:
        first = min(at[u.email], default=None)
        out[u.email] = {"n": len(at[u.email]), "first": first, "last": max(at[u.email], default=None), "gap": gap(u, first)}
    return out


def api(msg: dict) -> dict:
    return msg | {"first": when(msg["first"]), "last": when(msg["last"])}
