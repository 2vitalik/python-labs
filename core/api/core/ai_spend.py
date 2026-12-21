"""What the model costs the site this month (T475): every call outside the game's drafts is a row of `ai_calls`, a site adds
what else it spends (python — the drafts of «Описати словами»). One ceiling for all of it — `ai_budget_usd` — and an alert
once at each step of it. Days, months and semesters are the site's clock's."""
from datetime import datetime
from zoneinfo import ZoneInfo

from core.bot import notify
from core.config import settings
from core.models.ai_call import AiCall

TZ = ZoneInfo(settings.tz)
STEPS = (50, 80, 100)  # % of the month's budget
SOURCES: list = []  # a site's own spending this month — async () -> float each (app/api/ai/counts.py)


def since(span: str, now: datetime | None = None) -> datetime:
    """The start of this day, month or semester (autumn from September, spring from February)."""
    now = (now or datetime.now(TZ)).astimezone(TZ)
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    if span == "day":
        return day
    if span == "month":
        return day.replace(day=1)
    autumn = now.month >= 9 or now.month == 1
    return day.replace(year=now.year - (now.month == 1), month=9 if autumn else 2, day=1)


async def spent() -> float:
    calls = await AiCall.find(AiCall.at >= since("month")).sum(AiCall.cost) or 0
    return calls + sum([await more() for more in SOURCES])


def over(month: float) -> bool:
    return month >= settings.ai_budget_usd


def crossed(before: float, after: float) -> list[int]:
    """The budget's steps a call stepped over."""
    budget = settings.ai_budget_usd
    return [p for p in STEPS if budget and before < budget * p / 100 <= after]


def money(x: float) -> str:
    return f"${x:.3f}" if x < 0.1 else f"${x:.2f}"


def month_line(cost: float, month: float) -> str:
    """The tail of a call's alert: its price and the month's sum with it."""
    return f"💵 {money(cost)} · за місяць {money(month)} з ${settings.ai_budget_usd:g}"


async def steps(crossed: list[int], month: float) -> None:
    for p in crossed:
        await notify.send("ai", f"💸 ШІ: витрачено {p} % місячної стелі · {money(month)} з ${settings.ai_budget_usd:g}"
                          + ("\n⛔ Нові запити до кінця місяця не приймаються" if p >= 100 else ""))
