from collections import Counter, defaultdict

from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query
from pydantic import BaseModel

import insides
import options
import pace
import reader
import videos
from bot import game_alerts
from core.config import settings
from core.deps import active_user, admin_user
from core.models.history import record
from core.models.user import User
from core.routes import students
from grading import wood
from models.game import CLAIM_STATUSES, Claim, Game, Part
from models.rule import Rule
from models.task import Task
from passport import coins_of, head, passport

router = APIRouter(prefix="/api/students")


def by_game(docs: list) -> dict:
    out = defaultdict(list)
    for d in docs:
        out[d.game].append(d)
    return out


async def summaries(games: list[Game]) -> dict:
    """game id → its row of the students' list: a query per collection for all the games, not per game (T428: 78 games took 0.8 s)."""
    mine = {"game": {"$in": [g.id for g in games]}}
    parts = by_game(await Part.find(mine).sort("order", "created_at").to_list())
    claims = by_game(await Claim.find(mine).to_list())
    tasks = {t.slug: t for t in await Task.find({"slug": {"$in": list({c.task for cs in claims.values() for c in cs})}}).to_list()}
    rules = Counter(r.game for r in await Rule.find(mine).to_list())
    waiting, shown = await videos.waiting(games), await videos.summary(games)
    return {g.id: summary(g, parts[g.id], claims[g.id], [tasks[s] for s in dict.fromkeys(c.task for c in claims[g.id]) if s in tasks],
                          rules[g.id], waiting[g.id], shown.get(g.id, {})) for g in games}


def summary(game: Game, parts: list[Part], claims: list[Claim], tasks: list[Task], rules: int, waiting: int, shown: dict) -> dict:
    shots = [s for p in parts for s in p.screenshots]
    coins, asked = coins_of(claims, tasks), {t.slug for t in tasks if not t.core}
    return game.api() | {
        "windows": sum(p.kind == "window" for p in parts), "menus": sum(p.kind == "menu" for p in parts),
        "entities": sum(p.kind == "entity" for p in parts), "levels": sum(p.kind == "level" for p in parts),
        "field": any(p.kind == "field" for p in parts),
        "claims": len(claims), "accepted": sum(c.status == "accepted" for c in claims),
        "coins": coins["claimed"], "coins_asked": coins["asked"], "coins_accepted": coins["accepted"],
        "wood_claimed": wood(coins["claimed"]), "wood_accepted": wood(coins["accepted"]),
        # the teacher's word is due; a claim from code is not waiting for it — a machine checked the proof (T401)
        "waiting": sum(c.status == "claimed" and not c.auto and not c.code for c in claims) + waiting,
        "asked": sum(c.task in asked and c.status != "accepted" for c in claims),  # on cards outside the core (T319)
        "rules": rules,
        "cover": f"/api/uploads/{game.id}/{shots[0]}" if shots else "",
        "videos": shown,  # the demos and defenses handed in (T318)
    }


async def games(users: list[User], viewer: User | None = None) -> dict:
    """Every row of the students' list carries the student's game — its head alone for a viewer the insides are locked for
    (T407); no viewer — the teacher's table."""
    found = {g.owner: g for g in await Game.find({"owner": {"$in": [u.email for u in users]}}).to_list()}
    if viewer and not insides.opened(viewer):
        return {u.email: {"game": insides.head_of(found[u.email]) if u.email in found else {}} for u in users}
    made = await summaries(list(found.values()))
    rows = {u.email: made[found[u.email].id] if u.email in found else {} for u in users}
    if viewer and not options.is_admin(viewer):  # a fellow's row without the coins and the videos (T423); one's own stays whole
        rows = {e: r if e == viewer.email else reader.summary(r) for e, r in rows.items()}
    return {e: {"game": r} for e, r in rows.items()}


students.EXTRAS.append(games)


async def visible_owner(nick: str, user: User) -> User:
    owner = await User.by_nick(nick)
    if not owner or not students.can_see(user, owner):  # whom the list hides, the page hides too
        raise HTTPException(404)
    return owner


@router.get("/{nick}/game")
async def student_game(nick: str, look: str = Query("", alias="as"), user: User = Depends(active_user)):
    """`?as=reader` — the owner's «Як це бачать інші»: their own game the way a fellow student reads it (T423)."""
    owner = await visible_owner(nick, user)
    game = await Game.find_one(Game.owner == owner.email)
    if not game:
        return {"student": owner.person(), "game": None}  # the student is there, the game is yet to come
    if not insides.opened(user):
        return head(game) | {"student": owner.person(), "mine": game.owner == user.email, "videos": []}
    p, own, admin = await passport(game), game.owner == user.email, options.is_admin(user)
    if not (own or admin) or look == "reader":  # a fellow student reads the description, not the wallet, the verdicts, the proofs or the videos (T423)
        return reader.game(p) | {"student": owner.person(), "mine": own, "reader": True}
    if admin or settings.grade_scale == "open":  # who sees the grade sees its pace
        p["coins"]["trail"] = await pace.trail(game, owner)
    return p | {"student": owner.person(), "mine": own, "videos": await videos.rows(game, owner, p["claims"], p["tasks"])}


class VerdictIn(BaseModel):
    status: str = "claimed"
    verdict: str = ""


@router.put("/{nick}/claims/{id}")
async def judge_claim(nick: str, id: PydanticObjectId, data: VerdictIn, tasks: BackgroundTasks,
                      admin: User = Depends(admin_user)):
    """The teacher's word on a claim: зараховано / повернуто (with a line why) / back to заявлено."""
    owner = await User.by_nick(nick)
    game = owner and await Game.find_one(Game.owner == owner.email)
    claim = game and await Claim.get(id)
    if not claim or claim.game != game.id:
        raise HTTPException(404)
    await judge(claim, owner, {"status": data.status, "verdict": data.verdict.strip()}, admin.email, tasks)
    return claim.api()


async def judge(claim: Claim, owner: User, patch: dict, actor: str, tasks: BackgroundTasks) -> None:
    """The teacher's word on a claim (its status, the line, a request moved to another card — routes/asks.py): the student hears it."""
    if patch.get("status", claim.status) not in CLAIM_STATUSES:
        raise HTTPException(422, "Статус заявки — заявлено, зараховано або повернуто.")
    if changes := await record(claim, patch, actor=actor):
        tasks.add_task(game_alerts.verdict, owner, claim, changes)
