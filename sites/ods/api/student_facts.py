"""A student's facts across the labs for /table (T455), in the words python uses too (T453 sessions/README): what the teacher
forwarded from the student's Telegram (`fw`), the way of the defence in one word (`way`), why they look lost (`lost`)."""
from datetime import datetime, timedelta, timezone

from beanie.operators import In
from pydantic import BaseModel

from core.activity_people import TZ
from core.labs import utc
from core.models.history import when
from core.models.user import User
from core.routes import students
from models.forward import LINE, Forward
from models.lab import LabVariant

LOST_DAYS = 21  # as python's; the words below say «21 день»
WAYS = ("live", "record", "none")  # the stronger first; ods tells no Zoom from the pair: «live» is either


class Fwd(BaseModel):
    student: str
    by: str
    msg: int
    sent_at: datetime
    got_at: datetime
    file: dict = {}
    kind: str = ""
    version: str = ""
    skip: bool = False


class Card(BaseModel):
    student: str
    way: str = ""
    defended: str = ""
    files: int = 0
    attempts: int = 0
    checked_at: datetime | None = None
    file: dict = {}


def forwarded(rows: list[Fwd]) -> dict:
    """FW = {n — messages, files, last — forwarded last, sent — the student wrote last,
    open — files and answer lines not yet a version nor set aside}."""
    return {"n": len({(r.by, r.msg) for r in rows}), "files": sum(bool(r.file) and r.kind != LINE for r in rows), "last": max(utc(r.got_at) for r in rows),
            "sent": max(utc(r.sent_at) for r in rows), "open": sum(bool(r.file) and not r.version and not r.skip for r in rows)}


def way(cards: list[Card]) -> dict | None:
    """The strongest defence accepted in any lab; none — the strongest one meant, `intent`."""
    for field, intent in (("defended", False), ("way", True)):
        if said := {getattr(c, field) for c in cards} & set(WAYS):
            return {"value": next(w for w in WAYS if w in said), "intent": intent}
    return None


def lost(u: User, cards: list[Card], fw: dict | None, now: datetime) -> list[str]:
    """The reasons, [] — not lost: never on the site; no bot and nothing handed in; nothing done for LOST_DAYS."""
    handed = any(c.files or c.attempts for c in cards) or bool(fw)
    acts = [utc(d) for d in (u.last_seen_at, u.tg_linked_at, *(c.checked_at for c in cards)) if d]
    acts += [datetime.fromisoformat(c.file["at"]) for c in cards if c.file.get("at")] + ([fw["sent"]] if fw else [])
    last = max(acts, default=None)
    why = ["не заходив на сайт"] if not u.first_seen_at else []
    why += ["нема бота й жодної здачі: ні файла, ні рядка, ні пересланого"] if not u.tg_chat_id and not handed else []
    if last and now - last > timedelta(days=LOST_DAYS):
        why.append(f"нічого нового понад {LOST_DAYS} день: остання дія {last.astimezone(TZ):%d.%m}")
    return why


async def facts(users: list[User]) -> dict:
    emails = [u.email for u in users]
    rows, cards = {}, {}
    for r in await Forward.find(In(Forward.student, emails), Forward.mine == False).project(Fwd).to_list():
        rows.setdefault(r.student, []).append(r)
    for c in await LabVariant.find(In(LabVariant.student, emails)).project(Card).to_list():
        cards.setdefault(c.student, []).append(c)
    now = datetime.now(timezone.utc)
    out = {}
    for u in users:
        fw = forwarded(rows[u.email]) if u.email in rows else None
        out[u.email] = {"fw": fw and fw | {"last": when(fw["last"]), "sent": when(fw["sent"])}, "way": way(cards.get(u.email, [])),
                        "lost": lost(u, cards.get(u.email, []), fw, now)}
    return out


students.TEACHER.append(facts)
