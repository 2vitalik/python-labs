"""What «Описати словами» counts (T289 §7, T291 §14): a student's requests per day and per semester, and what the drafts cost
this month — the site's share of the month's spending (core/ai_spend.py), so `spent()` here is everything together: the drafts
and every other call to the model (T475). A draft is one request however many steps it takes (T392)."""
from core import ai_spend
from core.ai_spend import STEPS, TZ, crossed, since, spent  # noqa: F401 — limits, describe and call take them from here
from models.draft import Draft


async def used(email: str, span: str) -> int:
    """Requests that got an answer: a draft whose first call failed is not counted."""
    return await Draft.find(Draft.owner == email, Draft.error == "", Draft.created_at >= since(span)).count()


async def drafts() -> float:
    return await Draft.find(Draft.created_at >= since("month")).sum(Draft.cost) or 0


ai_spend.SOURCES.append(drafts)
