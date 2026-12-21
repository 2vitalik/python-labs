"""A person's steps on the views (T460 §5): every change of a look is kept, the step touched last is where they are."""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from pymongo.errors import DuplicateKeyError

from core.deps import editor_user
from core.models.user import User
from core.models.view import ViewStep
from core.views import get_view
from core.views_in import query, words

router = APIRouter(prefix="/api/views")
KEEP, TEXT, RECENT = 300, 300, 8  # steps kept per person and view · letters of a step's words · latest looks told
LAST = [{"$sort": {"on": -1, "n": -1}}, {"$group": {"_id": "$view", "step": {"$first": "$$ROOT"}}}, {"$replaceRoot": {"newRoot": "$step"}},
        {"$sort": {"on": -1, "n": -1}}]  # of each view — the step touched last


class StepIn(BaseModel):
    query: dict = {}
    text: str = ""
    kind: str = "change"
    prev: int = 0
    clean: bool = False


class GoIn(BaseModel):
    clean: bool = False


def mine(user: User, slug: str, *more):
    return ViewStep.find(ViewStep.by == user.email, ViewStep.view == slug, *more)


@router.get("/steps/mine")
async def my_steps(user: User = Depends(editor_user)):
    """Where the person is on each view: `drafts` — the looks that wait unsaved, by view; `recent` — the latest looks."""
    found = await ViewStep.get_pymongo_collection().aggregate([{"$match": {"by": user.email}}, *LAST])
    steps = [ViewStep.model_validate(s).api() async for s in found]
    return {"drafts": {s["view"]: s for s in steps if not s["clean"]}, "recent": steps[:RECENT]}


@router.get("/{slug}/steps")
async def view_steps(slug: str, limit: int = 60, user: User = Depends(editor_user)):
    """The latest steps, oldest first, and the one the person is on whatever its age; `more` — how many older are kept."""
    await get_view(slug)
    steps = await mine(user, slug).sort("-n").limit(max(1, min(limit, KEEP))).to_list()
    here = await mine(user, slug).sort("-on", "-n").first_or_none()
    if here and all(s.n != here.n for s in steps):
        steps.append(here)
    return {"steps": [s.api() for s in sorted(steps, key=lambda s: s.n)], "more": await mine(user, slug).count() - len(steps)}


@router.post("/{slug}/steps")
async def add_step(slug: str, data: StepIn, user: User = Depends(editor_user)):
    """A look written as the person's newest step — the place they are now; the oldest beyond KEEP go."""
    await get_view(slug)
    fields = {"query": query(data.query), "text": words(data.text)[:TEXT], "kind": "start" if data.kind == "start" else "change",
              "prev": max(0, data.prev), "clean": data.clean}
    for _ in range(3):  # two browsers of one person may write at once
        last = await mine(user, slug).sort("-n").first_or_none()
        try:
            step = await ViewStep(by=user.email, view=slug, n=(last.n if last else 0) + 1, **fields).insert()
            break
        except DuplicateKeyError:
            continue
    else:
        raise HTTPException(409, "Крок не записався — спробуй ще раз")
    await mine(user, slug, ViewStep.n <= step.n - KEEP).delete()
    return step.api()


@router.post("/{slug}/steps/{n}/go")
async def go_step(slug: str, n: int, data: GoIn, user: User = Depends(editor_user)):
    """The person is on this step again; the later ones stay."""
    step = await mine(user, slug, ViewStep.n == n).first_or_none()
    if not step:
        raise HTTPException(404, "Такого кроку нема")
    await step.set({"on": datetime.now(timezone.utc), "clean": data.clean})
    return step.api()
