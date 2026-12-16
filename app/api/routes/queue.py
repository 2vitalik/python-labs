"""The queue to a defense (T448), the student's side: the queue as its reader gets it, one turn to sign up for, change or
drop. The teacher's side — routes/queue_days.py. Every change answers with the whole queue, the way GET gives it."""
from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from pydantic import BaseModel

import defense_queue as Q
from bot import defense_alerts
from core.deps import active_user, agent, lister
from core.models.history import record, record_delete, record_new
from core.models.user import Status, User
from models.queue import QueueDay, QueueTurn

router = APIRouter(prefix="/api/queue")
LIVE = "Захист уже йде — запис не змінити."
NOTE = 300


class TurnIn(BaseModel):
    day: PydanticObjectId
    start: float | None = None
    best: float | None = None
    good: float | None = None
    till: float | None = None
    note: str = ""
    aim: str = ""


def hours(*named: float | None) -> None:
    """Hours from the day's midnight, the unsaid left out: 0…30 by half an hour, in order, the first before the last."""
    said = [h for h in named if h is not None]
    if not all(0 <= h <= 30 and h * 2 == int(h * 2) for h in said):
        raise HTTPException(422, "Година — від 00:00 до 06:00 наступного ранку, кроком пів години.")
    if said != sorted(said) or (len(named) > 1 and None not in (named[0], named[-1]) and named[0] >= named[-1]):
        raise HTTPException(422, "Години не по порядку: початок має бути раніше за кінець.")


async def day_of(id: PydanticObjectId) -> QueueDay:
    if d := await QueueDay.get(id):
        return d
    raise HTTPException(404, "Такого дня нема.")


@router.get("")
async def get_queue(request: Request, user: User = Depends(lister)):
    return await Q.view(user, "agent" if agent(request) else "teacher" if user.status == Status.admin else "student")


@router.put("/mine")
async def put_mine(data: TurnIn, tasks: BackgroundTasks, user: User = Depends(active_user)):
    """A new turn or a move to another day goes to the end of that day's queue, and the teacher's guess of the time is gone."""
    if user.status == Status.admin:
        raise HTTPException(403, "У черзі — лише студенти.")
    turn, d = await Q.active(user.email)
    if d and d.started_at:
        raise HTTPException(422, LIVE)
    day = await day_of(data.day)
    if day.state == "hidden":
        raise HTTPException(422, "Цього дня немає серед відкритих — обери інший.")
    if day.date < Q.today():
        raise HTTPException(422, "Цей день уже минув — обери інший.")
    if day.state == "shut" and not (turn and turn.day == day.id):
        raise HTTPException(422, "На цей день набір закрито — обери інший.")
    hours(data.start, data.best, data.good, data.till)
    fields = {k: getattr(data, k) for k in Q.HOURS} | {"note": data.note.strip()[:NOTE], "aim": data.aim.strip()[:NOTE]}
    if not turn:
        turn = QueueTurn(student=user.email, day=day.id, order=await Q.place(day), **fields)
        await turn.insert()
        await record_new(turn, actor=user.email)
        tasks.add_task(defense_alerts.queued, user, turn, day.date, 0)
        return await Q.view(user, "student")
    moved = turn.day != day.id
    was, end = (await QueueDay.get(turn.day), await Q.place(day)) if moved else (None, turn.order)
    changes = await record(turn, fields | ({"day": day.id, "at": None} if moved else {}), actor=user.email)
    if end != turn.order:
        await turn.set({"order": end})
    if changes.keys() & {"day", *Q.HOURS}:
        tasks.add_task(defense_alerts.queued, user, turn, day.date, 1, was.date if was else "")
    return await Q.view(user, "student")


@router.delete("/mine")
async def delete_mine(tasks: BackgroundTasks, user: User = Depends(active_user)):
    turn, d = await Q.active(user.email)
    if not turn:
        raise HTTPException(404, "Запису нема.")
    if d and d.started_at:
        raise HTTPException(422, LIVE)
    day = await QueueDay.get(turn.day)
    await record_delete(turn, actor=user.email)
    if day:
        tasks.add_task(defense_alerts.queued, user, turn, day.date, 2)
    return await Q.view(user, "student")
