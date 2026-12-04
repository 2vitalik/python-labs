from datetime import datetime, timedelta, timezone

from aiogram import html
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from pydantic import BaseModel

from core.bot import notify
from core.deps import real_user
from core.models.activity import client
from core.models.error import Error
from core.models.user import User

router = APIRouter()
PER_MINUTE = 5  # from one IP: the door is open to guests too
QUIET = timedelta(minutes=10)  # the same message alerts once in this time; every report is saved
CUTS = 5  # answers cut off on the way (T434) in an hour that make one alert: a single one is someone's network


class ErrorIn(BaseModel):
    message: str
    stack: str = ""
    path: str = ""
    where: str = ""


def recent(since: timedelta, **match):
    return Error.find({"source": "front", "at": {"$gt": datetime.now(timezone.utc) - since}} | match)


@router.post("/api/errors", status_code=204)
async def front_error(data: ErrorIn, request: Request, tasks: BackgroundTasks, user: User | None = Depends(real_user)):
    """A JS error nobody caught in the SPA (problem.js)."""
    who = client(request)
    if await recent(timedelta(minutes=1), ip=who["ip"]).count() >= PER_MINUTE:
        raise HTTPException(429)
    email, title, path, where = user.email if user else "", data.message[:300], data.path[:200], data.where[:200]
    known = await recent(QUIET, title=title).count()
    await Error(source="front", title=title, trace=data.stack[:5000], user=email, path=path, where=where, **who).insert()
    if where == "cut":
        return await many_cuts(tasks)
    if known:
        return
    rows = [f"💥 Сайт · {html.quote(path)}" + (f" · {html.quote(user.nick)}" if user else ""), f"❗ {html.quote(title)}"]
    if where:
        rows.append(f"📍 {html.quote(where)}")
    tasks.add_task(notify.send, "error", "\n".join(rows), email)


async def many_cuts(tasks: BackgroundTasks):
    cuts = await recent(timedelta(hours=1), where="cut").to_list()
    if len(cuts) != CUTS:  # once, as the hour reaches it
        return
    people, pages = {c.user or c.ip for c in cuts}, sorted({c.path.split("?")[0] for c in cuts})
    rows = [f"📶 Сайт · обірвані відповіді: {len(cuts)} за годину", f"👥 людей: {len(people)} · {html.quote(', '.join(pages))}",
            "💡 і після повтору запиту — хто саме, в «Активності» → 💥 Помилки (T435)"]
    tasks.add_task(notify.send, "error", "\n".join(rows))
