"""Claims from code (T401): the scan of a student's repository — sent by bin/repos scan, read by the panel «У твоєму коді»,
turned into claims by the student's click."""
from datetime import UTC, datetime

from core.deps import editor_user
from core.models.user import User
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

from insides import insider
from models.game import Game
from models.scan import Scan
from models.task import Task
from routes.my_game import author, my_game
from scan import claims
from scan.gate import gate
from scan.view import view

router = APIRouter(tags=["scans"])


class ScanIn(BaseModel):
    repo: str = ""
    head: dict = {}
    findings: list[dict] = []
    stats: dict = {}
    engine: str = ""


class ClaimsIn(BaseModel):
    tasks: list[str]
    notes: dict[str, str] = {}


async def student(nick: str) -> User:
    if not (owner := await User.by_nick(nick)):
        raise HTTPException(404, f"Студента «{nick}» не знайдено.")
    return owner


@router.put("/api/students/{nick}/scan")
async def put_scan(nick: str, data: ScanIn, user: User = Depends(editor_user)):
    """The whole scan replaces the last one; a finding on a card the catalog does not have is dropped."""
    owner = await student(nick)
    known = {t.slug for t in await Task.find({"slug": {"$in": [f.get("task", "") for f in data.findings]}, "status": {"$ne": "archived"}}).to_list()}
    kept = [f for f in data.findings if f.get("task") in known]
    doc = await Scan.find_one(Scan.user == owner.email) or Scan(user=owner.email)
    for k, v in (data.model_dump() | {"findings": kept, "by": user.email, "made_at": datetime.now(UTC)}).items():
        setattr(doc, k, v)
    await doc.save()
    return {"kept": len(kept), "dropped": sorted({f.get("task", "") for f in data.findings} - known - {""})}


@router.get("/api/students/{nick}/scan")
async def student_scan(nick: str, user: User = Depends(editor_user)):
    owner = await student(nick)
    return await view(user, owner.email, await Game.find_one(Game.owner == owner.email))


@router.get("/api/my/scan", dependencies=[Depends(insider)])
async def my_scan(game: Game = Depends(my_game), user: User = Depends(author)):
    """Under `X-Game-Of` — the student's code and game, through the teacher's eyes."""
    return await view(user, game.owner, game)


@router.post("/api/my/scan/claims", dependencies=[Depends(insider)])
async def claim_scan(data: ClaimsIn, tasks: BackgroundTasks, game: Game = Depends(my_game), user: User = Depends(author)):
    can = await gate(user, game.owner, game)
    if not can["see"]:
        raise HTTPException(403, "Заявки з коду поки закриті.")
    made, skipped = await claims.make(user, game, game.owner, data.tasks, data.notes, can["quick"])
    if made:
        tasks.add_task(claims.alert, user, game, made)
    return {"made": [c.api() for c in made], "skipped": skipped}
