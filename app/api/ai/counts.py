"""What «Описати словами» counts (T289 §7, T291 §14): a student's requests per day and per semester, the month's spending of
everyone and the budget's steps the alerts go at. A draft is one request however many steps it takes (T392). Days, months
and semesters are Kyiv's."""
from datetime import datetime
from zoneinfo import ZoneInfo

from core.config import settings
from models.draft import Draft

TZ = ZoneInfo("Europe/Kyiv")
STEPS = (50, 80, 100)  # % of the month's budget: an alert once each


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


async def used(email: str, span: str) -> int:
    """Requests that got an answer: a draft whose first call failed is not counted."""
    return await Draft.find(Draft.owner == email, Draft.error == "", Draft.created_at >= since(span)).count()


async def spent() -> float:
    return await Draft.find(Draft.created_at >= since("month")).sum(Draft.cost) or 0


def crossed(before: float, after: float) -> list[int]:
    """The budget's steps this call stepped over."""
    budget = settings.ai_budget_usd
    return [p for p in STEPS if budget and before < budget * p / 100 <= after]
