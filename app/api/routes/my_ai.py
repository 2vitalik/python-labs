"""«Описати словами» in «Моя гра» (T289, T291 §14, AI-CONTRACT §4, T392): the student's text → proposals at once, or an
outline first and the proposals from it; adding and rejecting them."""
from typing import Literal

from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

from ai import apply, describe, limits
from core.models.user import User
from models.draft import Draft
from models.game import Game
from routes.my_game import author, my_game

router = APIRouter(prefix="/api/my/game/ai")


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
    """The switch and the limits; the game's drafts, newest first."""
    drafts = await Draft.find(Draft.game == game.id).sort("-created_at").to_list()
    return await limits.state(user) | {"drafts": [d.api() for d in drafts]}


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


@router.post("/{id}/state")
async def set_state(id: PydanticObjectId, data: StateIn, game: Game = Depends(my_game)):
    """Reject or bring back: what is added or in the game already stays as it is. A phrase that became no proposal — a
    plan, a change to make by hand, a thing not laid — is put away the same way: read, done, off the list of the waiting."""
    draft = await get_draft(id, game)
    for it in draft.items:
        if it["key"] in data.keys and it["state"] in ("open", "rejected"):
            it["state"] = data.state
    await draft.save()
    return draft.api()
