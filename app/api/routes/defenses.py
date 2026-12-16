"""Defenses (T327): the teacher's list, a defense's page, its time, impressions and result. An agent with a token reads
the list and a page without the teacher's own fields; everything that changes a defense is the teacher's."""
from datetime import datetime, timedelta, timezone

from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from pydantic import BaseModel

import defense_bank
import defense_grade
import defense_patch
import defense_queue
import defense_vocab as V
import defenses
import remark_ai
from bot import defense_alerts
from core.config import settings
from core.deps import admin_user, agent, editor_user
from core.models.history import record, record_delete, record_new
from core.models.user import User
from models.defense import Defense, Remark, now
from models.game import Game

router = APIRouter(prefix="/api/defenses")
STALE = timedelta(hours=3)  # a look that old was not the one before the defense


class NewIn(BaseModel):
    nick: str
    labs: list[int] = []
    kind: str = "online"
    start: bool = True  # False — planned for later


class PatchIn(BaseModel):
    """The fields sent are the fields set; the impressions — only the keys sent, merged into the saved ones (defense_patch)."""
    labs: list[int] | None = None
    kind: str | None = None
    started_at: datetime | None = None
    ended_at: datetime | None = None
    facts: dict | None = None  # {key: answer | null}
    rates: dict | None = None  # {key: step | null}
    marks: list[str] | dict | None = None  # {key: true | false}; a list — an old page — replaces them all
    phrases: dict | None = None  # {text: tone | null}
    asks: dict | None = None  # {id: {q?, a?, note?} | null}
    seen: list[str] | None = None  # the fields looked at and left as they are: only the stamp
    note: str | None = None
    result: str | None = None
    rank: float | None = None
    link: str | None = None
    grade: int | None = None  # null — no grade
    grade_final: bool | None = None
    grade_note: str | None = None


def reader(request: Request) -> str:
    return "agent" if agent(request) else "teacher"


def naive(at: datetime) -> datetime:
    return at.astimezone(timezone.utc).replace(tzinfo=None) if at.tzinfo else at


def clean(patch: dict) -> dict:
    """What a defense may hold, or 422 in words."""
    labs = patch.get("labs") or []
    ok = all(1 <= n <= settings.labs for n in labs) and patch.get("kind", "online") in V.KINDS and patch.get("result", "") in ("", *V.RESULTS)
    if not ok:  # the impressions are checked as they merge: defense_patch
        raise HTTPException(422, "Такого значення в захисті нема.")
    if patch.get("grade") is not None and not V.GRADES[0] <= patch["grade"] <= V.GRADES[1]:
        raise HTTPException(422, f"Оцінка — від {V.GRADES[0]} до {V.GRADES[1]}.")
    for key in ("grade_final", "grade_note"):
        if key in patch and patch[key] is None:
            del patch[key]
    if "grade_note" in patch:
        patch["grade_note"] = patch["grade_note"].strip()[:V.GRADE_NOTE]
    for key in ("started_at", "ended_at"):
        if patch.get(key):
            patch[key] = naive(patch[key])
    return patch | ({"labs": sorted(set(labs))} if "labs" in patch else {})


async def get(id: PydanticObjectId) -> Defense:
    if d := await Defense.get(id):
        return d
    raise HTTPException(404)


@router.get("/vocab")
async def get_vocab(user: User = Depends(editor_user)):
    return V.vocab() | {"coins": settings.remark_coins, "labs": settings.labs, "ai": remark_ai.on()}


@router.get("/bank")
async def get_bank(admin: User = Depends(admin_user)):
    """The teacher's own phrases and questions from every defense, to click at the next one (T449)."""
    return await defense_bank.of_all()


@router.get("")
async def get_list(request: Request, nick: str = "", user: User = Depends(editor_user)):
    """The newest first; `nick` — one student's."""
    owner = await User.by_nick(nick) if nick else None
    docs = await Defense.find({"student": owner.email} if owner else {"_id": None} if nick else {}).sort("-created_at").to_list()
    people = {u.email: u for u in await User.find({"email": {"$in": list({d.student for d in docs})}}).to_list()}
    by = {}
    for r in await Remark.find({"defense": {"$in": [d.id for d in docs]}}).to_list():
        by.setdefault(r.defense, []).append(r)
    return [defenses.defense(d, people.get(d.student), by.get(d.id, []), reader(request)) for d in docs]


@router.post("")
async def post_defense(data: NewIn, admin: User = Depends(admin_user)):
    """A new defense starts now — or waits in the plan till the teacher starts it."""
    owner = await User.by_nick(data.nick)
    if not owner:
        raise HTTPException(404, "Такого студента нема.")
    patch = clean({"labs": data.labs, "kind": data.kind})
    d = Defense(student=owner.email, by=admin.email, started_at=now() if data.start else None, scale=V.SCALE, **patch)
    await d.insert()
    await record_new(d, actor=admin.email)
    await defense_queue.link(d, admin.email)  # the student's turn in the queue, if one waits (T448)
    return defenses.defense(d, owner, [])


@router.get("/{id}")
async def get_defense(id: PydanticObjectId, request: Request, user: User = Depends(editor_user)):
    """The page: the defense, its remarks, the student's game and other defenses, what is owed from them."""
    d, who = await get(id), reader(request)
    if who == "teacher" and not d.started_at and (not d.opened_at or now() - d.opened_at > STALE):
        await d.set({"opened_at": now()})
    owner = await User.find_one(User.email == d.student)
    remarks = await Remark.find(Remark.defense == d.id).sort("order", "created_at").to_list()
    game = await Game.find_one(Game.owner == d.student)
    repo = owner.github if owner else ""
    return defenses.defense(d, owner, remarks, who) | {
        "remarks": [defenses.remark(r, who, repo) for r in remarks], "game": game.title if game else "",
        "others": [defenses.defense(o, owner, [], "agent") for o in await defenses.of_student(d.student, d.id)],
        "debts": [defenses.remark(r, who, repo) for r in await defenses.debts(d.student, d.id)],
    } | ({"turn": await defense_queue.of_defense(d)} if who == "teacher" else {})  # the turn it started from (T448)


@router.put("/{id}")
async def put_defense(id: PydanticObjectId, data: PatchIn, admin: User = Depends(admin_user)):
    patch = clean(data.model_dump(exclude_unset=True))
    async with defenses.saving:
        d = await get(id)
        start, end = patch.get("started_at", d.started_at), patch.get("ended_at", d.ended_at)
        if start and end and end < start:
            raise HTTPException(422, "Кінець раніше за початок.")
        await record(d, defense_patch.merged(d, patch), actor=admin.email)
    return defenses.defense(d, await User.find_one(User.email == d.student), await Remark.find(Remark.defense == d.id).to_list())


@router.post("/{id}/send")
async def send(id: PydanticObjectId, tasks: BackgroundTasks, admin: User = Depends(admin_user)):
    """The student gets the result, the grade and every remark that is still a draft; a later send — what changed since.
    A new grade or a word «остаточна» asks the student anew: their answer to the old one is dropped."""
    drafts = await Remark.find(Remark.defense == id, Remark.state == "draft").to_list()
    async with defenses.saving:
        d = await get(id)
        was, patch = d.told.get("grade"), {"sent_at": now()} | ({} if d.ended_at else {"ended_at": now()})
        if defense_grade.unsent(d):
            told = defense_grade.told(d)
            patch |= {"told": told} | ({"wish": {}} if (told.get("grade"), told.get("final")) != (was, d.told.get("final")) else {})
        await record(d, defense_patch.rebased(d, patch), actor=admin.email)  # the end it gives may be the first one
    for r in drafts:
        await record(r, {"state": "open"}, actor=admin.email)
    if owner := await User.find_one(User.email == d.student):
        tasks.add_task(defense_alerts.sent, owner, d, len(drafts), was)
    return {"sent": len(drafts)}


@router.delete("/{id}", status_code=204)
async def delete_defense(id: PydanticObjectId, admin: User = Depends(admin_user)):
    d = await get(id)
    if d.sent_at:
        raise HTTPException(422, "Захист уже надіслано студентові — його не видалити.")
    for r in await Remark.find(Remark.defense == d.id).to_list():
        await record_delete(r, actor=admin.email)
    await record_delete(d, actor=admin.email)
