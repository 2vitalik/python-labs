from collections import Counter
from datetime import datetime, timezone
from typing import Annotated

from beanie import Document, Indexed, PydanticObjectId
from pydantic import Field

from core.models.history import stamp


NO_PROPOSAL = (("", "не розпізнано"), ("change", "зробить сам"), ("plan", "у планах"))  # an unknown's kind → its word


def left_out(items: list[dict]) -> str:
    """The phrases that became no proposal, by kind, for a line of an alert or the history: « · не розпізнано 1 · зробить
    сам 2»; "" — none. A change to make by hand and a plan are not «не розпізнано»."""
    n = Counter((it.get("data") or {}).get("kind") or "" for it in items if it.get("group") == "unknown")
    return "".join(f" · {word} {n[kind]}" for kind, word in NO_PROPOSAL if n[kind])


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
    questions: list[dict] = []  # step 1, «Уточни»: {key, kind, text, quote, answer} — ai/outline.py
    skipped: list[str] = []  # step 1: phrases that are not about the game
    approved: str = ""  # what went to the proposals: the outline as the student left it, with the answers
    model: str = ""
    calls: list[dict] = []  # every call to the model: {step, model, usage, cost, error}
    usage: dict = {}  # the API's tokens, the calls summed; an error with a paid answer (a refusal) keeps them too
    cost: float = 0  # USD, ai/cost.py — the calls summed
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
                "cards_error": last.get("error", "") if last.get("step") == "cards" else ""}
