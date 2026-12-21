from collections import Counter
from datetime import datetime, timezone
from typing import Annotated

from beanie import Document, Indexed, PydanticObjectId
from pydantic import Field

from core.models.history import stamp


# counted apart from the proposals of new things, in this order: an operation on what the game has (T400); a phrase that
# became no proposal, by its kind — a change to make by hand and a plan are not «не розпізнано»
APART = ((("op", "change"), "змін"), (("op", "remove"), "видалень"), (("unknown", ""), "не розпізнано"),
         (("unknown", "change"), "зробить сам"), (("unknown", "plan"), "у планах"))
SKIPS = {"skip": "пропущено", "later": "ще не вирішив", "odd": "питання дивне"}  # a question put away on purpose (T400) → its word


def apart(it: dict) -> tuple[str, str]:
    """("", "") — a proposal of a new thing; ("op", change · remove); ("unknown", its kind)."""
    data = it.get("data") or {}
    if it.get("group") == "op":
        return "op", "remove" if data.get("act") == "remove" else "change"
    return ("unknown", data.get("kind") or "") if it.get("group") == "unknown" else ("", "")


def counted(items: list[dict]) -> tuple[int, str]:
    """For a line of an alert or the history: (the proposals of new things, « · змін 2 · видалень 1 · не розпізнано 1»)."""
    n = Counter(map(apart, items))
    return n[("", "")], "".join(f" · {word} {n[k]}" for k, word in APART if n[k])


def took(calls: list[dict]) -> dict:
    """Seconds of each step's last successful call: outline · cards (the direct path's too)."""
    return {c["step"]: c["seconds"] for c in calls if not c.get("error") and "seconds" in c}


class Draft(Document):
    """One «Описати словами» request (T289, T291 §14, T392): the student's text and what the AI made of it — in two steps, the
    outline the student reads and then the proposals, or the proposals at once. Each proposal keeps its state until the student
    adds or rejects it. Also what the limits and the month's budget count: one draft is one request, however many calls."""
    game: Annotated[PydanticObjectId, Indexed()]
    owner: Annotated[str, Indexed()]  # who asked (the author: the teacher in a student's game)
    text: str
    mode: str = "cards"  # outline — two steps · cards — the proposals at once
    stage: str = "done"  # outline — the outline waits for the student · done — the proposals are made · dropped — closed unread
    outline: str = ""  # step 1: the model's outline, markdown
    questions: list[dict] = []  # step 1, «Уточни»: {key, kind, topic, text, quote, options, line, answer, skip} — ai/outline.py
    skipped: list[str] = []  # step 1: phrases that are not about the game
    approved: str = ""  # what went to the proposals: the outline as the student left it, with the answers
    model: str = ""
    calls: list[dict] = []  # every call to the model: {step, model, usage, cost, error, seconds, size} — ai/call.py
    usage: dict = {}  # the API's tokens, the calls summed; an error with a paid answer (a refusal) keeps them too
    cost: float = 0  # USD, core/ai_cost.py — the calls summed
    items: list[dict] = []  # proposals: ai/normalize.py
    error: str = ""  # the first call failed: the student's line; such a request is not counted in the limits
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "game_drafts"

    def api(self) -> dict:
        # a step 2 that failed while the outline still waits: its line for the student — the panel may have lost the response
        last = self.calls[-1] if self.calls and self.stage == "outline" else {}
        return {"id": str(self.id), "at": stamp(self.created_at), "text": self.text, "model": self.model,
                "cost": self.cost, "items": self.items, "error": self.error, "mode": self.mode, "stage": self.stage,
                "outline": self.outline, "questions": self.questions, "skipped": self.skipped, "approved": self.approved,
                "cards_error": last.get("error", "") if last.get("step") == "cards" else "", "took": took(self.calls)}
