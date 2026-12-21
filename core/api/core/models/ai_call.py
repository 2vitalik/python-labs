from datetime import datetime, timezone

from beanie import Document
from pydantic import Field
from pymongo import IndexModel


class AiCall(Document):
    """One call to the model outside the game's drafts (T475): a view by a request in words, a defense's remarks. What it
    was for, who asked, what it cost — answered or failed; the month's ceiling counts them with the drafts (ai_spend.py)."""
    kind: str  # view · remark
    by: str = ""  # email
    model: str = ""  # the one that answered — a fallback may; none answered — the one asked
    usage: dict = {}
    cost: float = 0  # USD, ai_cost.py
    seconds: float = 0
    error: str = ""  # the line the person got
    reason: str = ""  # …and its cause, for the teacher
    text: str = ""  # what was asked in words: a view's request
    out: dict = {}  # what came of it, the kind's own: a view — its items checked and which of them were taken
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "ai_calls"
        indexes = [IndexModel([("at", -1)])]
