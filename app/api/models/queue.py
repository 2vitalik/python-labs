from datetime import datetime
from typing import Annotated

from beanie import Document, Indexed, PydanticObjectId
from pydantic import Field

from models.defense import now

STATES = ("open", "hard", "shut", "hidden")  # usual · at a pinch · sign-up closed · the students do not see it


class QueueDay(Document):
    """A day the teacher defends on (T448). Hours count from the day's midnight: 25 — 01:00 of the next date, 30 at most."""
    date: Annotated[str, Indexed(unique=True)]  # "2026-12-17"
    start: float | None = None  # None — not said
    end: float | None = None
    text: str = ""  # the teacher's words on the day; a `hard` day warns with them
    state: str = "open"
    created_at: datetime = Field(default_factory=now)

    class Settings:
        name = "defense_days"


class QueueTurn(Document):
    """A student's turn on a day (T448): waits while its defense is not started, lasts while it goes, leaves once it ends."""
    student: Annotated[str, Indexed()]  # email
    day: Annotated[PydanticObjectId, Indexed()]  # the day's id: its date may change, the turns go along
    start: float | None = None  # can from; None — any time
    best: float | None = None  # would rather start from; None — not said
    good: float | None = None  # would like to be done by; None — not said
    till: float | None = None  # can stay till; None — as long as it takes
    note: str = ""  # to the queue: everyone reads it
    aim: str = ""  # the grade the student goes for: the teacher's eyes only
    at: float | None = None  # the teacher's guess of the start
    order: int = 0  # the place within the day
    defense: PydanticObjectId | None = None  # the defense that started from this turn
    created_at: datetime = Field(default_factory=now)

    class Settings:
        name = "defense_turns"
