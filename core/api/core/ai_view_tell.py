"""«Вид за запитом» around the call (T475): one request of a person at a time, and the alert on each that reached the model —
who, the words, what came of them, the time and the price."""
from contextlib import asynccontextmanager

from aiogram import html
from fastapi import HTTPException

from core.ai_spend import month_line
from core.bot import notify
from core.bot.alerts import who
from core.models.ai_call import AiCall
from core.models.user import User

CUT = 700  # the request's quote: a long one is cut here
busy: set[str] = set()  # who waits for an answer now — one process serves the API


@asynccontextmanager
async def alone(email: str):
    if email in busy:
        raise HTTPException(409, "Попередній запит ще розбирається")
    busy.add(email)
    try:
        yield
    finally:
        busy.discard(email)


def result(items: list[dict]) -> str:
    """🧩 items 7 · not ticked 2 · failed the check 1 · not understood 1 — the parts that are none left out."""
    left = [x for x in items if x["ok"] and not (x["said"] and x["sure"])]
    bad = [x for x in items if not x["ok"] and x["kind"] != "unknown"]
    rest = (("без галочки", left), ("не пройшли перевірку", bad), ("не зрозумів", [x for x in items if x["kind"] == "unknown"]))
    return " · ".join([f"🧩 пунктів {len(items)}", *(f"{word} {len(xs)}" for word, xs in rest if xs)])


async def tell(user: User, text: str, call: AiCall, month: float, items: list[dict] | None = None) -> None:
    """`month` — the month's spending with this call; `items` — none: the call failed. An agent has no row of its own — its email."""
    quote = text if len(text) <= CUT else text[:CUT].rstrip() + "…"
    end = [result(items)] if items is not None else [f"⚠️ {html.quote(call.error)}", *([f"🔧 {html.quote(call.reason)}"] if call.reason else [])]
    rows = [f"✨ Вид за запитом · {who(user) if user.id else html.quote(user.email)}", f"<blockquote>{html.quote(quote)}</blockquote>", *end,
            f"⏱ {call.seconds:.0f} с · {month_line(call.cost, month)}"]
    await notify.send("ai", "\n".join(rows), user.email)
