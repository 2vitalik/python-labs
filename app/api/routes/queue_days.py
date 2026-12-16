"""The queue to a defense (T448), the teacher's side: the days, the order within a day and the guessed times; a turn moved
to another day or dropped — the student hears it; a defense started right from a turn. Answers — the teacher's queue."""
from datetime import date

from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

import defense_patch
import defense_queue as Q
import defense_vocab as V
import defenses
from bot import defense_alerts
from core.deps import admin_user
from core.models.history import record, record_delete, record_new
from core.models.user import User
from models.defense import Defense, now
from models.queue import STATES, QueueDay, QueueTurn
from routes.queue import LIVE, day_of, hours

router = APIRouter(prefix="/api/queue")
TEXT = 1000


class DayIn(BaseModel):
    """The fields sent are the fields set."""
    date: str | None = None
    start: float | None = None
    end: float | None = None
    text: str | None = None
    state: str | None = None


class MoveIn(BaseModel):
    day: PydanticObjectId | None = None
    at: float | None = None  # null — no guess


class OrderIn(BaseModel):
    ids: list[str] = []


def dated(value: str) -> str:
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError:
        raise HTTPException(422, "Дата — у вигляді 2026-12-17.") from None


async def clean(patch: dict, day: QueueDay | None) -> dict:
    """What a day may hold, or 422 in words; a new date is neither past nor one already there."""
    patch = {k: v for k, v in patch.items() if v is not None or k in ("start", "end")}
    if "date" in patch:
        patch["date"] = dated(patch["date"])
    elif not day:
        raise HTTPException(422, "Обери день.")
    if "date" in patch and (not day or patch["date"] != day.date):
        if patch["date"] < Q.today():
            raise HTTPException(422, "Цей день уже минув.")
        if await QueueDay.find_one(QueueDay.date == patch["date"]):
            raise HTTPException(422, "Цей день уже є.")
    if patch.get("state", "open") not in STATES:
        raise HTTPException(422, "Такого стану дня нема.")
    if "text" in patch:
        patch["text"] = patch["text"].strip()[:TEXT]
    hours(patch.get("start", day.start if day else None), patch.get("end", day.end if day else None))
    return patch


async def turn_of(id: PydanticObjectId) -> tuple[QueueTurn, Defense | None]:
    """A turn still in the queue and its defense; one that left the queue is not there any more."""
    turn = await QueueTurn.get(id)
    left = await Q.standing([turn]) if turn else {}
    if not turn or turn.id not in left:
        raise HTTPException(404)
    return turn, left[turn.id]


@router.post("/days")
async def post_day(data: DayIn, admin: User = Depends(admin_user)):
    day = QueueDay(**await clean(data.model_dump(exclude_unset=True), None))
    await day.insert()
    await record_new(day, actor=admin.email)
    return await Q.view(admin, "teacher")


@router.put("/days/{id}")
async def put_day(id: PydanticObjectId, data: DayIn, admin: User = Depends(admin_user)):
    day = await day_of(id)
    await record(day, await clean(data.model_dump(exclude_unset=True), day), actor=admin.email)
    return await Q.view(admin, "teacher")


@router.delete("/days/{id}")
async def delete_day(id: PydanticObjectId, admin: User = Depends(admin_user)):
    """Only a day nobody waits on: the turns that have left the queue do not hold it."""
    day = await day_of(id)
    if n := len(await Q.standing(await QueueTurn.find(QueueTurn.day == day.id).to_list())):
        raise HTTPException(422, f"На цей день записано: {n}. Перенеси записи на інший день або закрий набір.")
    await record_delete(day, actor=admin.email)
    return await Q.view(admin, "teacher")


@router.put("/days/{id}/order")
async def put_order(id: PydanticObjectId, data: OrderIn, admin: User = Depends(admin_user)):
    """The turns named go first, in the order given; the rest — after them, as they were. A place, not a word: no history."""
    day = await day_of(id)
    turns = await QueueTurn.find(QueueTurn.day == day.id).sort("order", "created_at").to_list()
    left, rank = await Q.standing(turns), {s: i for i, s in enumerate(dict.fromkeys(data.ids))}
    turns = sorted((t for t in turns if t.id in left), key=lambda t: rank.get(str(t.id), len(rank)))  # stable
    for i, t in enumerate(turns):
        if t.order != i:
            await t.set({"order": i})
    return await Q.view(admin, "teacher")


@router.put("/turns/{id}")
async def put_turn(id: PydanticObjectId, data: MoveIn, tasks: BackgroundTasks, admin: User = Depends(admin_user)):
    """Another day — any one not past, to the end of its queue, the guess gone unless sent too; `at` — the guessed start."""
    turn, d = await turn_of(id)
    patch = data.model_dump(exclude_unset=True)
    fields = {"at": patch["at"]} if "at" in patch else {}
    hours(fields.get("at"))
    to, was, end = None, None, turn.order
    if patch.get("day") and patch["day"] != turn.day:
        if d and d.started_at:
            raise HTTPException(422, LIVE)
        to = await day_of(patch["day"])
        if to.date < Q.today():
            raise HTTPException(422, "Цей день уже минув.")
        was, end = await QueueDay.get(turn.day), await Q.place(to)
        fields = {"day": to.id, "at": None} | fields
    await record(turn, fields, actor=admin.email)
    if end != turn.order:
        await turn.set({"order": end})
    if to and was and (owner := await User.find_one(User.email == turn.student)):
        tasks.add_task(defense_alerts.moved, owner, was.date, to.date)
    return await Q.view(admin, "teacher")


@router.delete("/turns/{id}")
async def delete_turn(id: PydanticObjectId, tasks: BackgroundTasks, admin: User = Depends(admin_user)):
    turn, d = await turn_of(id)
    if d and d.started_at:
        raise HTTPException(422, LIVE)
    day, owner = await QueueDay.get(turn.day), await User.find_one(User.email == turn.student)
    await record_delete(turn, actor=admin.email)
    if day and owner:
        tasks.add_task(defense_alerts.dropped, owner, day.date)
    return await Q.view(admin, "teacher")


@router.post("/turns/{id}/start")
async def start(id: PydanticObjectId, admin: User = Depends(admin_user)):
    """The student's defense not ended yet goes on — started now if it waited in the plan; none — a new one, as «Почати»."""
    async with defenses.saving:  # a second click waits and finds the defense of the first
        turn, d = await turn_of(id)
        d = d or await Defense.find({"student": turn.student, "ended_at": None}).sort("-created_at").first_or_none()
        if d and not d.started_at:
            await record(d, defense_patch.merged(d, {"started_at": now()}), actor=admin.email)
        if not d:
            d = Defense(student=turn.student, by=admin.email, started_at=now(), scale=V.SCALE)
            await d.insert()
            await record_new(d, actor=admin.email)
        await Q.link(d, admin.email, turn)
    return {"defense": str(d.id)}
