"""«Описати словами» in «Моя гра» (T289, T291 §14, AI-CONTRACT §4, T392): the student's text → proposals at once, or an
outline first and the proposals from it; adding and rejecting them; an operation on what the game has applied alone and
brought back (T400)."""
from typing import Literal

from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

from ai import apply, describe, limits, op_run
from core.models.user import User
from insides import insider
from models.draft import Draft
from models.game import Game, Part
from models.rule import Rule
from routes.my_game import author, in_sandbox, my_game


async def own(user: User = Depends(author)) -> None:
    """The assistant describes the reader's own game: a sample's sandbox would be a second set of limits (T407)."""
    if in_sandbox(user):
        raise HTTPException(403, "У пісочниці зразка ШІ-помічника нема: він описує твою гру.")


router = APIRouter(prefix="/api/my/game/ai", dependencies=[Depends(insider), Depends(own)])


class TextIn(BaseModel):
    text: str = ""
    mode: Literal["cards", "outline"] = "cards"


class CardsIn(BaseModel):
    outline: str = ""  # as the student left it; "" — as the model wrote it
    answers: dict[str, str] = {}  # question key → answer
    skips: dict[str, str] = {}  # question key → skip · later · odd: put away on purpose (T400)


class KeysIn(BaseModel):
    keys: list[str] = []


class StateIn(KeysIn):
    state: Literal["rejected", "open"]


async def get_draft(id: PydanticObjectId, game: Game) -> Draft:
    draft = await Draft.get(id)
    if not draft or draft.game != game.id:
        raise HTTPException(404)
    return draft


@router.get("")
async def get_ai(game: Game = Depends(my_game), user: User = Depends(author)):
    """The switch and the limits; the game's drafts, newest first; `things` — its parts and rules, what the estimate of
    the wait counts besides the text (ai/eta.py): two counts, the panel asks this while a request runs."""
    drafts = await Draft.find(Draft.game == game.id).sort("-created_at").to_list()
    things = await Part.find(Part.game == game.id).count() + await Rule.find(Rule.game == game.id).count()
    return await limits.state(user) | {"drafts": [d.api() for d in drafts], "things": things}


@router.post("")
async def post_text(data: TextIn, tasks: BackgroundTasks, game: Game = Depends(my_game), user: User = Depends(author)):
    """A new draft: `cards` — the proposals at once; `outline` — step 1, the outline with «Уточни» waits for the student."""
    text = data.text.strip()
    await limits.check(user, text)
    async with limits.alone(user.email, "outline" if data.mode == "outline" else "direct"):
        return await (describe.outline if data.mode == "outline" else describe.describe)(game, user, text, tasks)


@router.post("/{id}/cards")
async def post_cards(id: PydanticObjectId, data: CardsIn, tasks: BackgroundTasks, game: Game = Depends(my_game),
                     user: User = Depends(author)):
    """Step 2: the outline and the answers → the proposals; the same request in the limits, a failed one may be retried."""
    async with limits.alone(user.email, "cards"):
        return await describe.cards(await get_draft(id, game), game, user, data.outline.strip(), data.answers, tasks, data.skips)


@router.post("/{id}/drop")
async def drop(id: PydanticObjectId, game: Game = Depends(my_game)):
    """The student closes an outline without the proposals; a draft past it stays as it is."""
    draft = await get_draft(id, game)
    if draft.stage == "outline":
        draft.stage = "dropped"
        await draft.save()
    return draft.api()


@router.post("/{id}/apply")
async def apply_items(id: PydanticObjectId, data: KeysIn, game: Game = Depends(my_game), user: User = Depends(author)):
    return await apply.apply(await get_draft(id, game), game, user, data.keys)


@router.post("/{id}/undo")
async def undo(id: PydanticObjectId, data: KeysIn, game: Game = Depends(my_game), user: User = Depends(author)):
    """An applied change brought back (T400): a value, a name, a replaced rule — never a removal."""
    return await op_run.undo(await get_draft(id, game), game, user, data.keys)


@router.post("/{id}/state")
async def set_state(id: PydanticObjectId, data: StateIn, game: Game = Depends(my_game)):
    """Reject or bring back: what is added or in the game already stays as it is — unless the student has deleted it on the
    page since, then it may be added again (T400). A phrase that became no proposal — a plan, a change to make by hand, a
    thing not laid — is put away the same way: read, done, off the list of the waiting."""
    draft = await get_draft(id, game)
    gone = []
    for it in (it for it in draft.items if it["key"] in data.keys):
        if it["state"] in ("open", "rejected"):
            it["state"] = data.state
        elif data.state == "open" and it["state"] == "added" and it["group"] not in ("op", "unknown") and not it.get("on"):
            gone.append(it)
    there = await apply.places(game, gone) if gone else {}
    for it in gone:
        if it["key"] not in there:
            it["state"], it["made"] = "open", ""
    await draft.save()
    return draft.api()
