"""A lab's notebook shape through the API (T436, bin/content): what labs_shape.py builds from the lab's files on disk —
a site gets it without a copy of the database. Part of /api/content (routes/content.py takes the router in); editors only."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

import lab_io
import labs_shape
from core.config import settings
from core.deps import editor_user
from core.models.user import User
from models.lab_shape import LabShape

router = APIRouter(prefix="/shapes")


class ShapeIn(BaseModel):
    """labs_shape.wire(): the Jupyter template as text."""
    cells: list[dict]
    mcells: list[dict]
    tasks: list[dict]
    plots: int
    jupyter: str
    marimo: str
    live: bool


async def shas() -> dict[str, str]:
    """What the site has: lab → sha1 of its shape (labs_shape.sha)."""
    return {str(s.lab): labs_shape.sha(labs_shape.wire(s.model_dump())) for s in await LabShape.find_all().to_list()}


@router.put("/{lab}")
async def put_shape(lab: int, data: ShapeIn, user: User = Depends(editor_user)):
    if not 1 <= lab <= settings.labs:
        raise HTTPException(422, f"лаба — від 1 до {settings.labs}")
    state = await lab_io.put_shape({"lab": lab} | data.model_dump() | {"jupyter": data.jupyter.encode()})
    return {"state": state or "same"}
