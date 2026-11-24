"""A wallet by the labs' deadlines (grading T394, T398): what the game had claimed when each deadline passed — the trail
next to the grade in «Моя гра». History and a pace, not a grade: the grade is all the coins together at the end of the term.
A deadline is the student's own — the group's, moved by the teacher's word (core/labs.py). Everything claimed counts,
the cards asked for too: a pace says where the work leads if all of it is confirmed."""
from datetime import datetime, timezone

from core.labs import due_for, effective, utc
from core.models.deadline import Deadline, LabMark
from core.models.history import when
from core.models.user import User
from grading import LABS, SINCE, gold, wood
from models.game import Claim, Game
from models.task import Task
from passport import coins_of


def made_at(c: Claim) -> datetime:
    """When the work was there: a claim from code — since the commit where the site first saw it whole (T401)."""
    return utc(datetime.fromisoformat(c.code["since"])) if c.code.get("since") else utc(c.created_at)


def every(coins: dict) -> dict:
    """Claimed and asked for together, by kind of coin."""
    return {k: coins["claimed"].get(k, 0) + coins["asked"].get(k, 0) for k in {*coins["claimed"], *coins["asked"]}}


async def trail(game: Game, owner: User) -> list[dict]:
    """A row per lab the pace counts: its deadline, has it passed, and what was claimed by then — ☘️ and gold cards, at today's prices."""
    claims = await Claim.find(Claim.game == game.id).to_list()
    tasks = await Task.find({"slug": {"$in": list({c.task for c in claims})}}).to_list()
    deadlines = await Deadline.find_all().to_list()
    marks = {m.lab: m for m in await LabMark.find(LabMark.user == owner.email).to_list()}
    now, out = datetime.now(timezone.utc), []
    for n in range(SINCE, LABS + 1):
        mark = marks.get(n)
        due = None if mark and mark.open else effective(mark, due_for(deadlines, n, owner.group))  # moved with no date — not passed
        row = {"lab": n, "due": when(due), "past": bool(due and due <= now)}
        if row["past"]:
            had = every(coins_of([c for c in claims if made_at(c) <= due], tasks))
            row |= {"wood": wood(had), "gold": gold(had)}
        out.append(row)
    return out
