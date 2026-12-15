from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

import described
import field_claims
import moments
import uploads
from bot import game_alerts
from claims_clean import clean_link, clean_params, clean_why
from core.models.history import record, record_delete, record_new
from core.models.user import Status, User
from insides import insider
from models.game import Claim, Game
from models.rule import Rule
from models.task import Task
from own_cards import own
from pricing import cap, repeatable
from routes.my_game import author, in_sandbox, my_game
from routes.my_parts import part_of
from zones import kind_of, misplaced

router = APIRouter(prefix="/api/my/claims", dependencies=[Depends(insider)])
HELD = "Ця заявка тримається сама: зміни тип, параметр чи властивість."
DRAWN = "Ця картка заявляється сама, щойно намалюєш: мапу — у формі рівня, кадри — в секції «Розкадровка»."
DESCRIBED = "Ця картка заявляється сама: додай правило в «Правила», а стан чи свій параметр — на картку сутності."


class ClaimIn(BaseModel):
    task: str = ""
    part: str | None = None  # None on PUT = leave as is; "" = unanchored: game level / the drafts pool
    rule: str | None = None  # a rule's id — for cards of kind rule; the same None / "" as part
    params: dict | None = None  # None on PUT = leave as is
    note: str = ""
    why: str | None = None  # a card outside the core: what in the game does it (T319); None on PUT = leave as is
    link: str = ""


async def get_claim(id: PydanticObjectId, game: Game) -> Claim:
    claim = await Claim.get(id)
    if not claim or claim.game != game.id:
        raise HTTPException(404)
    return claim


async def check_place(game: Game, task: Task | None, part: str, rule: str) -> None:
    """The anchor exists in this game, and the card's kind may live there."""
    if part and rule:
        raise HTTPException(422, "Заявка — або на обʼєкті, або на правилі.")
    where = ""
    if part:
        if not (p := await part_of(game, part)):
            raise HTTPException(422, "Обʼєкт не знайдено.")
        where = p.kind
    if rule:
        r = await Rule.get(PydanticObjectId(rule)) if PydanticObjectId.is_valid(rule) else None
        if not r or r.game != game.id:
            raise HTTPException(422, "Правило не знайдено.")
        where = "rule"
    if task and (why := misplaced(kind_of(task), where)):
        raise HTTPException(422, why)


async def check_unique(game: Game, slug: str, part: str, rule: str, task: Task | None, me: Claim | None = None) -> None:
    """One claim of a card per place; a card with repeats goes again with no place, up to its cap (T291 §13)."""
    mine = [c for c in await Claim.find(Claim.game == game.id, Claim.task == slug).to_list() if not me or c.id != me.id]
    if not any(c.part == part and c.rule == rule for c in mine):  # compared here: old claims have no `rule`
        return
    if part or rule:
        raise HTTPException(409, "Така заявка вже є.")
    if not task or not repeatable(task):
        raise HTTPException(409, "Така заявка вже є серед заявок гри.")
    if (n := cap(task)) and len(mine) >= n:
        raise HTTPException(409, f"Цю картку вже заявлено {times(len(mine))} — більше не зараховується.")


def free(user: User) -> bool:
    """Who claims a card outside the core with no line why: the teacher (in a student's game too) and a sandbox."""
    return user.status == Status.admin or in_sandbox(user)


def times(n: int) -> str:
    few = n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14)
    return f"{n} " + ("раз" if n % 10 == 1 and n % 100 != 11 else "рази" if few else "разів")


@router.post("")
async def create_claim(data: ClaimIn, tasks: BackgroundTasks, game: Game = Depends(my_game),
                       user: User = Depends(author)):
    task = await Task.find_one(Task.slug == data.task)
    if not task or task.status == "archived":
        raise HTTPException(422, "Немає такої картки в каталозі.")
    if task.status != "active" and user.status != Status.admin:
        raise HTTPException(422, "Ця картка ще чернетка.")
    if task.slug in (moments.MAP, moments.FRAMES):  # what is drawn on the site claims itself (auto_claims.py)
        raise HTTPException(422, DRAWN)
    if task.slug in described.SELF:
        raise HTTPException(422, DESCRIBED)
    part, rule = data.part or "", data.rule or ""
    loose = not (part or rule)  # sent with no place («＋ у гру»): required params may wait, even once it sits on the field
    if loose:
        part = await field_claims.field_of(game, task)
        if part and repeatable(task) and await Claim.find_one(Claim.game == game.id, Claim.task == task.slug, Claim.part == part):
            part = ""  # the field holds it already: a repeat stays at game level (T291 §13)
    await check_place(game, task, part, rule)
    await check_unique(game, data.task, part, rule, task)
    claim = Claim(game=game.id, task=data.task, part=part, rule=rule, note=data.note.strip(), link=clean_link(data.link),
                  params=clean_params(task, data.params or {}, loose=loose), why=clean_why(task, data.why or "", free(user)))
    await claim.insert()
    await record_new(claim, actor=user.email)
    tasks.add_task(game_alerts.claim, user, claim, 0)
    return claim.api()


@router.put("/{id}")
async def update_claim(id: PydanticObjectId, data: ClaimIn, tasks: BackgroundTasks, game: Game = Depends(my_game),
                       user: User = Depends(author)):
    claim = await get_claim(id, game)
    task = await Task.find_one(Task.slug == claim.task)
    patch = {"note": data.note.strip(), "link": clean_link(data.link)}
    if data.why is not None:
        patch["why"] = clean_why(task, data.why, claim.auto or free(user))
        if claim.status == "returned" and task and not task.core and patch["why"] != claim.why:
            patch["status"] = "claimed"  # a returned request rewritten — back among the teacher's «Запити»; the verdict stays
        if own(task, game.owner):  # an own card is what its claim says it is (T443)
            await record(task, {"description": patch["why"]}, actor=user.email)
    if claim.auto:  # its anchor and value are the part's: only the note, the link and the line why are the student's
        if data.part not in (None, claim.part) or data.rule not in (None, claim.rule) or data.params not in (None, claim.params):
            raise HTTPException(422, HELD)
    else:
        part = data.part if data.part is not None else "" if data.rule else claim.part  # anchoring on one lets go of the other
        rule = data.rule if data.rule is not None else "" if data.part else claim.rule
        if (part, rule) != (claim.part, claim.rule):
            await check_place(game, task, part, rule)
            await check_unique(game, claim.task, part, rule, task, me=claim)
            patch |= {"part": part, "rule": rule}
        if task:  # card gone from the catalog → params frozen as claimed
            params = claim.params if data.params is None else data.params
            patch["params"] = clean_params(task, params, loose=not (part or rule))
    if changes := await record(claim, patch, actor=user.email):
        tasks.add_task(game_alerts.claim, user, claim, 1, changes)
    return claim.api()


@router.delete("/{id}")
async def delete_claim(id: PydanticObjectId, tasks: BackgroundTasks, game: Game = Depends(my_game),
                       user: User = Depends(author)):
    claim = await get_claim(id, game)
    if claim.auto:
        raise HTTPException(422, HELD)
    uploads.drop_shots(claim)
    await record_delete(claim, actor=user.email)
    tasks.add_task(game_alerts.claim, user, claim, 2)
    return {"ok": True}
