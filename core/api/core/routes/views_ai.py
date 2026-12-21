"""A view of /table by a request in words (T475): the teacher says what they want to see, the model lays it out as items —
the base, columns, conditions, groups, order — each with the words it came from; the server checks every key and condition,
the teacher ticks what to take. Nothing is saved here: the look is made in the browser from the items taken."""
from datetime import datetime

from beanie import PydanticObjectId
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from core import ai_call, ai_client, ai_spend, ai_view, ai_view_check
from core.ai_view_tell import alone, tell
from core.config import settings
from core.deps import editor_user
from core.models.ai_call import AiCall
from core.models.user import Status, User
from core.table_catalog import catalog
from core.views import all_views
from core.views_in import query

router = APIRouter(prefix="/api/views/ai")


class AskIn(BaseModel):
    text: str = ""
    view: str = ""  # the view open now
    query: dict = {}  # …and its look on the screen, as a view keeps it


class PickedIn(BaseModel):
    ids: list[str] = []
    title: str = ""


async def why() -> str:
    """"" — on; off; nokey — no key or no package here; budget — the month's ceiling is reached."""
    if settings.ai_views != "on":
        return "off"
    if not ai_client.ready():
        return "nokey"
    return "budget" if ai_spend.over(await ai_spend.spent()) else ""


@router.get("")
async def state(user: User = Depends(editor_user)):
    off = await why()
    return {"mode": "off" if off else "on", "why": off, "max_chars": settings.ai_views_chars}


async def groups() -> list[str]:
    """The groups of the students /table shows: the real ones, not made up."""
    return sorted(g for g in await User.get_pymongo_collection().distinct("group", {"status": Status.student.value, "test": {"$ne": True}}) if g)


@router.post("")
async def ask(data: AskIn, user: User = Depends(editor_user)):
    """409 while the person's previous request is on its way; 502 — the model failed, its row and alert are there all the same."""
    off, text = await why(), data.text.strip()
    if off == "off":
        raise HTTPException(403, "Вид за запитом вимкнено")
    if off:
        raise HTTPException(503, "ШІ ще не підключено" if off == "nokey" else "На цей місяць бюджет ШІ вичерпано")
    if not text:
        raise HTTPException(422, "Скажи, що хочеш бачити")
    if len(text) > settings.ai_views_chars:
        raise HTTPException(422, f"Задовго: {len(text)} знаків, можна до {settings.ai_views_chars}")
    async with alone(user.email):
        cat, views = await catalog(), [v.api() for v in await all_views()]
        today = datetime.now(ai_spend.TZ).date().isoformat()
        message = ai_view.message(views, data.view, query(data.query), await groups(), settings.labs, today, text)
        answer, call, month = await ai_call.ask("view", user.email, settings.ai_views_model, ai_view.system(cat), message, ai_view.SCHEMA,
                                                settings.ai_views_effort, text=text)
        if answer is None:
            await tell(user, text, call, month)
            raise HTTPException(502, call.error)
        items = ai_view_check.items(answer, text, data.view, cat, views, settings.labs)
        call.out = {"answer": answer, "items": items}
        await call.save()
        await tell(user, text, call, month, items)
    title = " ".join(str(answer.get("title") or "").split())[:80] or "Вид за запитом"
    return {"id": str(call.id), "title": title, "emoji": str(answer.get("emoji") or "").strip() or "✨", "cost": call.cost, "seconds": call.seconds,
            "items": items}


@router.post("/{id}/picked")
async def picked(id: str, data: PickedIn, user: User = Depends(editor_user)):
    """What the teacher took of the items — for a look later, it changes nothing."""
    call = await AiCall.get(PydanticObjectId(id)) if PydanticObjectId.is_valid(id) else None
    if not call or call.kind != "view" or call.by != user.email:
        raise HTTPException(404, "Такого запиту нема")
    call.out = {**call.out, "picked": {"ids": [str(i) for i in data.ids][:100], "title": " ".join(data.title.split())[:80]}}
    await call.save()
    return {"ok": True}
