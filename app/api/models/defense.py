from datetime import datetime, timezone
from typing import Annotated

from beanie import Document, Indexed, PydanticObjectId
from pydantic import Field


def now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)  # the way Mongo gives it back


class Defense(Document):
    """One defense of one student (T327): who, what, when — and what the teacher made of it.
    The impressions and the note are the teacher's own: no route gives them to a student or an agent."""
    student: Annotated[str, Indexed()]  # email
    labs: list[int] = []
    kind: str = "online"  # defense_vocab.KINDS
    started_at: datetime | None = None  # None — planned: the teacher starts it on its page
    ended_at: datetime | None = None
    opened_at: datetime | None = None  # the teacher opened the page before the start: a guess for a start not clicked
    facts: dict = {}  # what happened: {key: defense_vocab.ANSWERS}
    rates: dict = {}  # the scales in words: {key: a step from 1, a half — between two steps}
    marks: list[str] = []
    note: str = ""
    result: str = ""  # defense_vocab.RESULTS; "" — not said yet
    rank: float = 0  # the place among the defenses of one overall step, higher is better: the ladder
    scale: int = 1  # the version of the desk it was filled by (defense_vocab.SCALE); a field touched by a later one — in `seen`
    seen: dict = {}  # {field: version} (T449): {"facts.own": 2, "marks.star": 2, "grade": 2}; a field not here goes by `scale`
    phrases: list[dict] = []  # own words that become buttons: [{text, tone}]
    asks: list[dict] = []  # the questions asked: [{id, q, a, note}], a — defense_vocab.ANSWERS, "" — not said yet
    link: str = ""  # the recording of the talk
    grade: int | None = None  # the teacher's word after the defense (T441); the student sees what was sent — `told`
    grade_final: bool = False  # False — it may still go up: the teacher counts it again later
    grade_note: str = ""  # a line to the student with the grade: what it is for, how to raise it
    told: dict = {}  # the grade as «send» gave it to the student: {grade, final, note, at}
    wish: dict = {}  # the student's answer to a grade that may go up: {state: take | raise, grade, at}
    sent_at: datetime | None = None  # from here on the student sees the remarks and the result
    by: str = ""  # the teacher
    created_at: datetime = Field(default_factory=now)

    class Settings:
        name = "defenses"


class Remark(Document):
    """A remark of a defense (T328): what it is about (tags), what it asks of the student (kind) and where it is on the
    way «given → answered → checked» (state)."""
    defense: Annotated[PydanticObjectId, Indexed()]
    student: Annotated[str, Indexed()]
    text: str  # what the student reads
    raw: str = ""  # as dictated, once the text was cleaned
    tags: list[str] = []  # the first one leads: the group and the colour
    kind: str = "better"  # defense_vocab.REMARK_KINDS
    state: str = "draft"  # draft · open · answered · accepted · returned
    reply: dict = {}  # the student's: {state, note, link, at}
    check: dict = {}  # the teacher's word on it: {state, note, by, at}
    agent: dict = {}  # an agent's opinion on the reply, never the word itself: {state, note, by, at}
    hint: dict = {}  # what a model or an agent proposes: {text, like, by}
    own: list[str] = []  # the fields the teacher set by hand: a proposal leaves them alone
    coin: str = ""  # the reward for the rework (T329); "" — none
    amount: float = 0
    order: int = 0
    created_at: datetime = Field(default_factory=now)  # minus the defense's start — the minute of the recording

    class Settings:
        name = "remarks"
