"""How late a lab came, in days (T455), for /table: the student's deadline is the platform's effective() (lab_my.due_at),
the hand-ins are the notebook's versions and the first answer line (a later one is a redo, T483). On time — some hand-in
before the deadline; late — the days till the first one after it; nothing handed in — the days till now, `late_open`. No
deadline — nothing to say. Days are the calendar's in Kyiv: 23:59 → 00:30 is a day, and a moment late on the deadline's own
day is a day too."""
from datetime import datetime, timezone

from beanie.operators import In
from pydantic import BaseModel

from core.activity_people import TZ
from core.labs import due_for, utc
from core.models.deadline import Deadline, LabMark
from core.models.user import User
from lab_my import due_at
from models.lab import LabVariant
from models.lab_file import LabFile

class Handed(BaseModel):
    lab: int
    vid: str
    student: str
    at: datetime


def days(due: datetime | None, handed: list[datetime], now: datetime) -> dict:
    """{late_days, late_open} — {} when on time or no deadline."""
    if not due or any(at <= due for at in handed):
        return {}
    end = min(handed, default=None) or now
    if end <= due:
        return {}
    return {"late_days": max(1, (end.astimezone(TZ).date() - due.astimezone(TZ).date()).days), "late_open": not handed}


async def lateness(users: list[User], cards: list[LabVariant]) -> dict:
    """(email, lab) → days(); every query once for the whole list."""
    emails = [u.email for u in users]
    group = {u.email: u.group for u in users}
    deadlines = await Deadline.find_all().sort("created_at").to_list()
    marks = {(m.user, m.lab): m for m in await LabMark.find(In(LabMark.user, emails)).to_list()}
    files: dict[tuple, list[datetime]] = {}
    for f in await LabFile.find(In(LabFile.student, emails), LabFile.origin == "student").project(Handed).to_list():
        files.setdefault((f.student, f.lab, f.vid), []).append(utc(f.at))
    now = datetime.now(timezone.utc)
    out = {}
    for v in cards:
        due = utc(due_at(marks.get((v.student, v.lab)), due_for(deadlines, v.lab, group.get(v.student, ""))))
        handed = files.get((v.student, v.lab, v.vid), []) + ([utc(v.first_line())] if v.first_line() else [])
        out[(v.student, v.lab)] = days(due, handed, now)
    return out
