"""The grade after a defense (T441): the teacher's word lives on the defense, the student gets a copy of it — `told` — only
with «Надіслати», so a click by mistake reaches no one. A student's grade is the one sent last; the teacher's table shows
the newest word, whether it is sent and what the student answered."""
from core.models.history import when
from core.models.user import User
from defenses import stamped
from models.defense import Defense, Remark, now


def told(d: Defense) -> dict:
    """What «send» gives the student; {} — no grade (a grade taken back is taken back for the student too)."""
    return {"grade": d.grade, "final": d.grade_final, "note": d.grade_note, "at": now()} if d.grade is not None else {}


def unsent(d: Defense) -> bool:
    """The teacher's word differs from what the student has."""
    return {k: v for k, v in told(d).items() if k != "at"} != {k: v for k, v in d.told.items() if k != "at"}


async def current(email: str) -> Defense | None:
    """The defense whose grade the student was told last."""
    return await Defense.find({"student": email, "told.grade": {"$ne": None}}).sort("-told.at").first_or_none()


async def card(owner: User, teacher: bool) -> dict | None:
    """The grade on the game's page: the sent one, the remarks still waiting for the student — and, to the teacher, a newer
    word not sent yet. None — nothing to show."""
    d = await current(owner.email)
    newest = teacher and await Defense.find({"student": owner.email, "grade": {"$ne": None}}).sort("-created_at").first_or_none()
    draft = newest and (not d or newest.id != d.id or unsent(newest))
    if not d and not draft:
        return None
    left = await Remark.find({"student": owner.email, "state": {"$in": ["open", "returned"]}, "kind": {"$ne": "tip"}}).count()
    out = {"left": left}
    if d:
        out |= {"defense": str(d.id), "kind": d.kind, "day": when(d.started_at or d.sent_at), "told": stamped(d.told), "wish": stamped(d.wish)}
    if draft:
        out["draft"] = {"defense": str(newest.id), "grade": newest.grade, "final": newest.grade_final}
    return out


async def overview(users: list[User]) -> dict:
    """The teacher's table (/table, the column «Оцінка»): each student's newest grade, sent or not, and their answer."""
    found = await Defense.find({"student": {"$in": [u.email for u in users]},
                                "$or": [{"grade": {"$ne": None}}, {"told.grade": {"$ne": None}}]}).sort("created_at").to_list()
    newest = {d.student: d for d in found}
    return {e: {"grade": {"value": d.grade, "final": d.grade_final, "sent": not unsent(d), "told": d.told.get("grade"),
                          "wish": d.wish.get("state", ""), "defense": str(d.id)}} for e, d in newest.items()}
