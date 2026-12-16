"""What the teacher sees next to a student in the queue to a defense (T448): the game's coins and the grade they would
give — everything claimed, and the accepted apart; the verdict of each lab's deadline; the newest grade after a defense.
A query per collection for the whole queue, the way the students' list reads it."""
from collections import defaultdict

import defense_grade
import videos
from core.config import settings
from core.due_case import NO, fill
from core.labs import Index
from core.models.user import User
from core.table import answers
from grading import gold, grade, wood
from models.base_game import BaseGame
from models.game import Claim, Game
from models.task import Task
from pace import every
from passport import coins_of

NONE = {"game": None, "missed": 0, "labs": {}, "before": None}


def wallet(game: Game, icon: str, claims: list[Claim], tasks: list[Task], videos_waiting: int) -> dict:
    """The grade with no ceiling: an online defense opens all of it (grading.DEFENSE)."""
    coins = coins_of(claims, tasks)
    claimed, accepted = {k: round(v, 2) for k, v in every(coins).items()}, coins["accepted"]
    return {"title": game.title, "icon": icon, "wood": wood(claimed), "wood_accepted": wood(accepted), "coins": claimed,
            "coins_accepted": accepted, "grade": round(grade(wood(claimed), gold(claimed)), 1),
            "grade_accepted": round(grade(wood(accepted), gold(accepted)), 1), "claims": len(claims),
            "waiting": sum(c.status == "claimed" and not c.auto and not c.code for c in claims) + videos_waiting}  # as summary() counts


async def games(emails: list[str]) -> dict:
    found = await Game.find({"owner": {"$in": emails}}).to_list()
    claims = defaultdict(list)
    for c in await Claim.find({"game": {"$in": [g.id for g in found]}}).to_list():
        claims[c.game].append(c)
    tasks = {t.slug: t for t in await Task.find({"slug": {"$in": list({c.task for cs in claims.values() for c in cs})}}).to_list()}
    icons = {b.slug: b.icon for b in await BaseGame.find({"slug": {"$in": [g.base_game for g in found if g.base_game]}}).to_list()}
    waiting = await videos.waiting(found)
    return {g.owner: wallet(g, g.icon or icons.get(g.base_game, ""), claims[g.id],
                            [tasks[s] for s in dict.fromkeys(c.task for c in claims[g.id]) if s in tasks], waiting[g.id]) for g in found}


async def labs(users: list[User]) -> dict:
    """email → {lab: yes · no · ask · wait}, the deadline's verdict as the table gives it."""
    index = await Index.load([u.email for u in users])
    rows = [{"labs": index.cells(u.email, u.github, u.group, settings.labs)} for u in users]
    polls, votes = await answers(users)
    fill(rows, users, index, polls, votes, settings.labs)
    return {u.email: {n: cell["case"]["answer"] for n, cell in row["labs"].items()} for u, row in zip(users, rows, strict=True)}


async def rows(users: list[User]) -> dict:
    if not users:
        return {}
    wallets, verdicts, grades = await games([u.email for u in users]), await labs(users), await defense_grade.overview(users)
    out = {}
    for u in users:
        g = grades.get(u.email, {}).get("grade")
        out[u.email] = {"game": wallets.get(u.email), "labs": verdicts[u.email], "missed": sum(a == NO for a in verdicts[u.email].values()),
                        "before": {"grade": g["value"], "final": g["final"], "wish": g["wish"]} if g and g["value"] is not None else None}
    return out
