"""Alerts of «Описати словами» (kind `ai`, T291 §14): every call to the model — who, the text, which step and what came of
it (T392), its price and the month's sum; and once per step — when the month's spending reaches 50, 80, 100 % of the ceiling."""
from aiogram import html

from core.bot import notify
from core.bot.alerts import who
from core.config import settings
from core.models.user import User
from models.draft import Draft, left_out

CUT = 700  # the text's quote: a long one is cut here
STEP = {"outline": "конспект", "cards": "картки з конспекту"}  # the two steps' names; the direct path goes unnamed


def money(x: float) -> str:
    return f"${x:.3f}" if x < 0.1 else f"${x:.2f}"


def result(draft: Draft, call: dict) -> list[str]:
    """What the draft's last call came to."""
    if call["error"]:
        step = f"{STEP[call['step']]}: " if draft.mode == "outline" else ""
        return [f"⚠️ {step}{html.quote(call['error'])}"] + ([f"🔧 {html.quote(call['reason'])}"] if call.get("reason") else [])
    if call["step"] == "outline":
        return [f"📝 конспект · питань {len(draft.questions)}" + (f" · пропущено не про гру: {len(draft.skipped)}" if draft.skipped else "")]
    unknown = sum(1 for it in draft.items if it["group"] == "unknown")
    return [f"🧩 пропозицій {len(draft.items) - unknown}{left_out(draft.items)}" + (" · крок 2, з конспекту" if draft.mode == "outline" else "")]


def said(draft: Draft, call: dict) -> str:
    """The quote: the student's text; on step 2 — their answers to «Уточни» (the text was in the outline's alert)."""
    if call["step"] == "cards" and draft.mode == "outline":
        return "\n".join(f"{q['text']} — {q['answer']}" for q in draft.questions if q.get("answer"))
    return draft.text if len(draft.text) <= CUT else draft.text[:CUT].rstrip() + "…"


async def asked(user: User, draft: Draft, month: float) -> None:
    """`month` — the month's spending with this call."""
    call, quote = draft.calls[-1], said(draft, draft.calls[-1])
    rows = [f"✨ Опис словами · {who(user)}", *([f"<blockquote>{html.quote(quote)}</blockquote>"] if quote else []), *result(draft, call),
            *([f"🩹 виправлено за формою: {call['repaired']}"] if call.get("repaired") else []),
            f"💵 {money(call['cost'])} · за місяць {money(month)} з ${settings.ai_budget_usd:g}"]
    await notify.send("ai", "\n".join(rows), user.email)


async def steps(crossed: list[int], month: float) -> None:
    for p in crossed:
        await notify.send("ai", f"💸 ШІ-помічник: витрачено {p} % місячної стелі · {money(month)} з ${settings.ai_budget_usd:g}"
                          + ("\n⛔ Нові запити до кінця місяця не приймаються" if p >= 100 else ""))
