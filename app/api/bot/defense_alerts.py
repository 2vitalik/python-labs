"""Alerts about defenses (T326), kind `defense`: remarks sent, a student answered them all, a turn in the queue (T448) —
and a line to the student's own chat when there is something to do."""
import logging
from datetime import date

from aiogram import html
from aiogram.exceptions import TelegramAPIError

import defense_vocab as V
from core.bot import notify
from core.bot.alerts import event
from core.config import settings
from core.models.user import User
from models.defense import Defense, Remark
from models.queue import QueueTurn

logger = logging.getLogger(__name__)
PAGE, QUEUE = "/my/remarks", "/defenses"
WEEK = ("пн", "вт", "ср", "чт", "пт", "сб", "нд")


async def tell(owner: User, rows: list[str], page: str = PAGE, word: str = "відкрити захист") -> None:
    """To the student, when the bot is linked. A dev site keeps quiet: its links lead nowhere, its people are real."""
    local = "127.0.0.1" in settings.site_url or "localhost" in settings.site_url
    if local or owner.test or not owner.tg_chat_id or not settings.tg_bot_token:
        return
    try:
        await notify.bot().send_message(owner.tg_chat_id, "\n".join(rows + [f'👉 <a href="{settings.site_url}{page}">{word}</a>']))
    except TelegramAPIError as e:
        logger.warning("defense line to %s failed: %s", owner.email, e.message)


async def left(r: Remark, states: tuple) -> int:
    return await Remark.find({"defense": r.defense, "state": {"$in": list(states)}, "kind": {"$ne": "tip"}}).count()


def grade_line(d: Defense, was: int | None = None) -> list[str]:
    """The grade as the student was sent it (T441): a line, and «була N» when it changed."""
    t = d.told
    if not t:
        return ["🎓 Оцінку знято"] if was is not None else []
    then = f" (була {was})" if was is not None and was != t["grade"] else ""
    return [f"🎓 Оцінка: {t['grade']}{then} — {'остаточна' if t['final'] else 'може зрости'}"]


async def sent(owner: User, d: Defense, n: int, was: int | None = None) -> None:
    result = " ".join(V.RESULTS[d.result]) if d.result else "результат ще не сказано"
    grade = grade_line(d, was)
    await notify.send("defense", event(0, "Захист", owner, [f"📨 надіслано зауважень: {n}", f"🏁 {result}", *grade]), owner.email)
    await tell(owner, [f"🛡 Захист: {result}", *grade] + ([f"📝 зауважень: {n} — на кожне потрібна відповідь"] if n else []))


async def wished(owner: User, d: Defense) -> None:
    """The student's answer to a grade that may go up — the teacher's, the student knows what they chose."""
    await notify.send("defense", event(1, "Захист", owner, [f"🎓 {d.told.get('grade')}: {V.WISHES[d.wish['state']]}"]), owner.email)


async def replied(owner: User, r: Remark) -> None:
    """One alert when nothing waits for the student any more — not a line per answer."""
    if not await left(r, ("open", "returned")):
        n = await Remark.find({"defense": r.defense, "state": "answered"}).count()
        await notify.send("defense", event(1, "Захист", owner, [f"💬 відповів на всі зауваження — чекають перевірки: {n}"]), owner.email)


async def checked(owner: User, r: Remark) -> None:
    if r.state == "returned":
        await tell(owner, [f"↩️ Зауваження повернуто: {html.quote(r.text[:120])}", f"💬 {html.quote(r.check.get('note', ''))}"])
    elif not await left(r, ("open", "answered", "returned")):
        await tell(owner, ["✅ Усі зауваження захисту прийнято"])


def hh(h: float) -> str:
    return f"{int(h) % 24:02d}:{'30' if h % 1 else '00'}"


def day(iso: str) -> str:
    """«чт, 17.12»"""
    d = date.fromisoformat(iso)
    return f"{WEEK[d.weekday()]}, {d:%d.%m}"


def hours(t: QueueTurn) -> str:
    if all(h is None for h in (t.start, t.best, t.good, t.till)):
        return "будь-коли й скільки треба"
    words = ["будь-коли" if t.start is None else f"з {hh(t.start)}", t.best not in (None, t.start) and f"краще з {hh(t.best)}",
             t.good not in (None, t.till) and f"добре б до {hh(t.good)}",
             "скільки треба" if t.till is None else f"найпізніше до {hh(t.till)}"]
    return " · ".join(w for w in words if w)


async def queued(owner: User, t: QueueTurn, on: str, lvl: int, was: str = "") -> None:
    """The teacher's line on a student's turn: 🟢 signed up · 🟠 another day or time · 🔴 dropped. The aim never goes out."""
    subject = ("Запис на захист", "Запис на захист змінено", "Запис на захист скасовано")[lvl]
    rows = [f"📅 {day(on)}" + (f" (був {day(was)})" if was else ""), f"🕐 {hours(t)}"] + ([f"💬 {html.quote(t.note)}"] if t.note else [])
    await notify.send("defense", event(lvl, subject, owner, rows), owner.email)


async def moved(owner: User, was: str, on: str) -> None:
    await tell(owner, [f"📅 Твій захист перенесено: {day(was)} → {day(on)}"], QUEUE, "відкрити чергу")


async def dropped(owner: User, on: str) -> None:
    await tell(owner, [f"✖️ Тебе прибрано з черги на захист ({day(on)})", "📅 Можна записатися на інший день"],
               QUEUE, "відкрити чергу")
