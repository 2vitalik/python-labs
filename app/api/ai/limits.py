"""Who may ask and how much (T289 §7, T291 §14): the switch, the key, the month's budget, a student's requests per day and
per semester (ai/counts.py), one request at a time; step 2 of a draft is the same request (T392). How long the request
on the way has been running and how long one usually takes (ai/eta.py) — for the panel's clock (T400)."""
import time
from contextlib import asynccontextmanager

from fastapi import HTTPException

import options
from ai import eta
from ai.counts import spent, used
from core.ai_spend import over
from core.config import settings
from core.models.user import Status, User

busy: set[str] = set()  # who waits for an answer now — one process serves the API
since: dict[str, tuple[str, float]] = {}  # … which step (outline · cards · direct) and from when, time.monotonic()


def allowed(user: User) -> bool:
    return settings.ai_describe == "students" or (settings.ai_describe in ("admin", "soon") and options.is_admin(user))


async def why(user: User) -> str:
    """"" — on; off — not for this user (no panel at all); soon — not yet, the panel says when (T425); nokey; budget — the
    month's ceiling is reached."""
    if not allowed(user):
        return "soon" if settings.ai_describe == "soon" else "off"
    if not settings.anthropic_api_key:
        return "nokey"
    return "budget" if over(await spent()) else ""


async def state(user: User) -> dict:
    """GET /api/my/game/ai without the drafts; the admin's limits are none — null."""
    off = await why(user)

    async def left(n: int, span: str) -> int | None:
        return None if user.status == Status.admin else max(0, n - await used(user.email, span))
    # busy — a request of theirs is being answered: a page reloaded meanwhile waits for its draft instead of losing it
    return {"mode": "off" if off else "on", "why": off, "left_today": await left(settings.ai_per_day, "day"),
            "left_total": await left(settings.ai_total, "semester"), "per_day": settings.ai_per_day, "total": settings.ai_total,
            "max_chars": settings.ai_max_chars, "direct_chars": settings.ai_direct_chars, "outline_chars": settings.ai_outline_chars,
            "busy": user.email in busy, "eta": await eta.state()} | running(user.email)


def running(email: str) -> dict:
    step, start = since.get(email) or ("", None)
    return {"busy_step": step, "busy_for": None if start is None else round(time.monotonic() - start, 1)}


async def gate(user: User) -> None:
    """The switch, the key, the month's budget — before either step."""
    off = await why(user)
    if off in ("off", "soon"):
        raise HTTPException(403, "ШІ-помічник поки вимкнено.")
    if off:
        raise HTTPException(503, "ШІ-помічник ще не підключено" if off == "nokey" else "На цей місяць бюджет ШІ-помічника вичерпано")


async def check(user: User, text: str) -> None:
    await gate(user)
    if not text:
        raise HTTPException(422, "Напиши, що є в твоїй грі.")
    if len(text) > settings.ai_max_chars:
        raise HTTPException(422, f"Задовго: {len(text)} знаків, можна до {settings.ai_max_chars} — розбий на частини.")
    if user.status == Status.admin:
        return
    for span, n, word in (("day", settings.ai_per_day, "сьогодні"), ("semester", settings.ai_total, "семестр")):
        if await used(user.email, span) >= n:
            raise HTTPException(429, f"На {word} запити вичерпано — лишилось 0 з {n}")


async def check_cards(user: User, text: str) -> None:
    """Step 2: counted with step 1, so no day's or semester's limit here; `text` — the approved outline with the answers."""
    await gate(user)
    if not text:
        raise HTTPException(422, "Конспект порожній — нема чого розкладати.")
    if len(text) > settings.ai_outline_chars:
        raise HTTPException(422, f"Задовго: {len(text)} знаків з відповідями, можна до {settings.ai_outline_chars} — скороти конспект.")


@asynccontextmanager
async def alone(email: str, step: str = ""):
    if email in busy:
        raise HTTPException(409, "Попередній текст ще розбирається")
    busy.add(email)
    since[email] = (step, time.monotonic())
    try:
        yield
    finally:
        busy.discard(email)
        since.pop(email, None)
