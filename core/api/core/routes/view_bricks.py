"""The bricks of views (T474): named pieces of a look — made, changed with what they held kept, archived, put in order."""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from core.bricks import BrickIn, all_bricks, clean, get_brick, kind, users
from core.deps import editor_user
from core.fields import free_key, slugify
from core.models.history import record, record_new
from core.models.user import User
from core.models.view import ViewBrick

router = APIRouter(prefix="/api/views/bricks")
PAST = 20


class ArchiveIn(BaseModel):
    on: bool = True


class OrderIn(BaseModel):
    slugs: list[str] = []


@router.get("")
async def list_bricks(user: User = Depends(editor_user)):
    return {"bricks": [b.api() for b in await all_bricks()]}


@router.post("")
async def create_brick(data: BrickIn, user: User = Depends(editor_user)):
    """The slug is the title in Latin; one taken, the site's own too, gets `-2`."""
    of = kind(data.kind)
    fields = clean(data, of)
    bricks = await all_bricks()
    slug = free_key(slugify(fields["title"]), {b.slug for b in bricks}, "brick")
    b = await ViewBrick(slug=slug, kind=of, **fields, order=max((x.order for x in bricks), default=-1) + 1, by=user.email).insert()
    await record_new(b, user.email)
    return b.api()


@router.post("/order")
async def order_bricks(data: OrderIn, user: User = Depends(editor_user)):
    """The named ones first, the rest after them as they were."""
    bricks = {b.slug: b for b in await all_bricks()}
    first = [s for s in dict.fromkeys(data.slugs) if s in bricks]
    for i, slug in enumerate([*first, *(s for s in bricks if s not in first)]):
        await ViewBrick.find(ViewBrick.slug == slug).update({"$set": {"order": i}})
    return {"bricks": [b.api() for b in await all_bricks()]}


@router.put("/{slug}")
async def update_brick(slug: str, data: BrickIn, user: User = Depends(editor_user)):
    """Only the fields sent. A new part pushes the old one onto `past` with who made it: the model keeps no author of the
    current part, so each entry also says who replaced it (`next_by`) — the author of the part after it."""
    b = await get_brick(slug)
    if "kind" in data.model_fields_set and data.kind != b.kind:
        raise HTTPException(422, "Рід цеглинки не змінюється — зроби нову")
    changed = {k: v for k, v in clean(data, b.kind, data.model_fields_set).items() if getattr(b, k) != v}
    if not changed:
        return b.api()
    if "part" in changed:
        made_by = b.past[-1].get("next_by", b.by) if b.past else b.by
        b.past = [*b.past, {"part": b.part, "at": b.updated_at or b.created_at, "by": made_by, "next_by": user.email}][-PAST:]
    b.updated_at = datetime.now(timezone.utc)  # saved with the change by record(), kept out of its diff like `past`
    await record(b, changed, user.email)
    return b.api()


@router.post("/{slug}/archive")
async def archive_brick(slug: str, data: ArchiveIn, user: User = Depends(editor_user)):
    """Not while a live view names it: that view would lose a piece of its look."""
    b = await get_brick(slug)
    if data.on and not b.archived_at and (views := await users(slug)):
        raise HTTPException(409, "Цеглинку вживають види: " + ", ".join(f"«{v.title}»" for v in views))
    await record(b, {"archived_at": (b.archived_at or datetime.now(timezone.utc)) if data.on else None}, user.email)
    return b.api()
