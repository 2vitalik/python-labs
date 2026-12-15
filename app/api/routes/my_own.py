"""Own cards in «Моя гра» (T443, own_cards.py): made and claimed in one step at the place they were added from — or with no
place, from an idea of /ideas. The student renames one while it is theirs and changes its price until the teacher's word."""
from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException

import field_claims
from bot import game_alerts
from core.models.history import record, record_new
from core.models.user import User
from insides import insider
from models.game import Claim, Game
from models.ref import Ref
from models.task import Task
from own_cards import IDEA, OwnEdit, OwnIn, card_fields, clean_coin, clean_title, new_slug, own
from routes.my_claims import check_place
from routes.my_game import author, in_sandbox, my_game

router = APIRouter(prefix="/api/my/own-cards", dependencies=[Depends(insider)])
SAID = "Ціну вже вирішує викладач: не згоден — допиши чому в поясненні до картки."


async def idea_of(id: str, user: User) -> Ref:
    ref = await Ref.get(PydanticObjectId(id)) if PydanticObjectId.is_valid(id) else None
    if not ref or ref.author != user.email or ref.kind != "idea":
        raise HTTPException(422, "Такої твоєї ідеї нема.")
    if ref.task:
        raise HTTPException(409, "Ця ідея вже стала карткою.")
    return ref


@router.post("")
async def create(data: OwnIn, tasks: BackgroundTasks, game: Game = Depends(my_game), user: User = Depends(author)):
    if user.email != game.owner or in_sandbox(user):
        raise HTTPException(403, "Свою картку додає сам автор гри.")
    ref = await idea_of(data.ref, user) if data.ref else None
    card = Task(slug=await new_slug(), status=IDEA, author=game.owner, **card_fields(data))
    part, rule = data.part, data.rule
    if not (part or rule):
        part = await field_claims.field_of(game, card)
    await check_place(game, card, part, rule)
    await card.insert()
    await record_new(card, actor=user.email)
    claim = Claim(game=game.id, task=card.slug, part=part, rule=rule, why=card.description)
    await claim.insert()
    await record_new(claim, actor=user.email)
    if ref:
        await record(ref, {"task": card.slug}, actor=user.email)
    tasks.add_task(game_alerts.claim, user, claim, 0)
    return {"task": card.api(), "claim": claim.api()}


@router.put("/{slug}")
async def edit(slug: str, data: OwnEdit, game: Game = Depends(my_game), user: User = Depends(author)):
    card = await Task.find_one(Task.slug == slug)
    if not own(card, game.owner):
        raise HTTPException(404, "Такої твоєї картки нема: її вже забрав каталог або перенесено на іншу.")
    patch = {} if data.title is None else {"title": clean_title(data.title)}
    if data.coin is not None and data.coin != card.coin:
        if any(c.status != "claimed" or c.verdict for c in await Claim.find(Claim.task == slug).to_list()):
            raise HTTPException(409, SAID)
        patch["coin"] = clean_coin(data.coin)
    await record(card, patch, actor=user.email)
    return card.api()
