"""The queue to a defense (T448) as its readers get it: a student — the days still open and the turns waiting on them, the
names by the site's lists (`can_see`), the aim of their own turn only; the teacher — every day ahead, the past ones a turn
still waits on, and what each student brings; an agent — the teacher's view without the aims. A turn's state is its
defense's: none or not started — it waits, started — it goes on, ended — the turn has left the queue."""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import queue_game
from core.config import settings
from core.models.history import record, when
from core.models.user import User
from core.routes.students import can_see
from models.defense import Defense
from models.queue import QueueDay, QueueTurn

NIGHT = 6  # till 06:00 the night still belongs to the day before
HOURS = ("start", "best", "good", "till")
AWAY = {"nick": "", "name": "Студент іншого потоку", "group": "", "picture": "", "status": "student", "test": False}


def clock() -> datetime:
    return datetime.now(timezone.utc)


def today() -> str:
    return (clock().astimezone(ZoneInfo(settings.tz)) - timedelta(hours=NIGHT)).date().isoformat()


async def standing(turns: list[QueueTurn]) -> dict:
    """turn id → its defense (None — not yet, or it was deleted) for the turns still in the queue."""
    found = {d.id: d for d in await Defense.find({"_id": {"$in": [t.defense for t in turns if t.defense]}}).to_list()}
    return {t.id: found.get(t.defense) for t in turns if not (t.defense in found and found[t.defense].ended_at)}


async def active(email: str) -> tuple[QueueTurn | None, Defense | None]:
    """The student's turn that waits or goes on, and its defense."""
    turns = await QueueTurn.find(QueueTurn.student == email).sort("-created_at").to_list()
    left = await standing(turns)
    turn = next((t for t in turns if t.id in left), None)
    return turn, left.get(turn.id) if turn else None


async def place(day: QueueDay) -> int:
    """The end of the day's queue."""
    last = await QueueTurn.find(QueueTurn.day == day.id).sort("-order").first_or_none()
    return last.order + 1 if last else 0


async def link(d: Defense, actor: str, turn: QueueTurn | None = None) -> None:
    """The turn a defense starts from: the one given, or the student's own while it has no defense yet."""
    if not turn:
        turn, had = await active(d.student)
        if not turn or had:
            return
    await record(turn, {"defense": d.id}, actor=actor)


async def of_defense(d: Defense) -> dict | None:
    """The turn the defense started from, for its page — the teacher's."""
    if not (t := await QueueTurn.find_one(QueueTurn.defense == d.id)):
        return None
    day = await QueueDay.get(t.day)
    return {"date": day.date if day else None} | {k: getattr(t, k) for k in (*HOURS, "note", "aim", "at")}


def face(viewer: User, owner: User | None, email: str, student: bool) -> dict | None:
    """Whom a turn shows: None — a test student hidden from a real one; another stream — a row without a name."""
    if not student:
        return owner.person() if owner else AWAY | {"nick": email.split("@")[0], "name": email}
    if owner and owner.test and not viewer.test:
        return None
    return owner.person() if owner and (can_see(viewer, owner) or owner.test) else AWAY


def day_row(d: QueueDay, date: str) -> dict:
    return {"id": str(d.id), "date": d.date, "start": d.start, "end": d.end, "text": d.text, "state": d.state, "past": d.date < date}


async def view(user: User, reader: str) -> dict:
    """`reader`: student · teacher · agent."""
    date, student = today(), reader == "student"
    turns = await QueueTurn.find_all().sort("order", "created_at").to_list()
    left = await standing(turns)
    turns = [t for t in turns if t.id in left]
    mine = next((t for t in turns if t.student == user.email), None)
    days = {d.id: d for d in await QueueDay.find_all().to_list()}
    ahead = {i for i, d in days.items() if d.date >= date and not (student and d.state == "hidden")}
    turns = [t for t in turns if t.day in days and (not student or t.day in ahead or t is mine)]  # one's own day — always
    turns.sort(key=lambda t: (days[t.day].date, t.order, t.created_at))
    people = {u.email: u for u in await User.find({"email": {"$in": list({t.student for t in turns})}}).to_list()}
    more = {} if student else await queue_game.rows(list(people.values()))
    rows = []
    for t in turns:
        if (who := face(user, people.get(t.student), t.student, student)) is None:
            continue
        d = left[t.id]
        row = {"id": str(t.id), "day": str(t.day), "student": who} | {k: getattr(t, k) for k in HOURS} | {
            "note": t.note, "at": t.at, "live": when(d.started_at) if d else None, "mine": t is mine}
        if reader == "teacher" or t is mine:
            row["aim"] = t.aim
        if not student:
            row |= more.get(t.student, queue_game.NONE) | {"defense": str(d.id) if d else None}
        rows.append(row)
    shown = sorted((days[i] for i in ahead | {t.day for t in turns}), key=lambda d: d.date)
    been = student and await Defense.find({"student": user.email, "ended_at": {"$ne": None}}).count() > 0
    return {"today": date, "days": [day_row(d, date) for d in shown], "turns": rows, "mine": str(mine.id) if mine else None, "been": been}
