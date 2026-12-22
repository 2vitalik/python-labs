"""The table of students (T240), for admins and agents alike; the teacher's settings of it (T315)."""
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from core.deps import editor_user
from core.models.pref import set_pref
from core.models.user import User
from core.table import table
from core.table_catalog import catalog
from core.views import QUIET, last_view, prefs

router = APIRouter(prefix="/api/table")


class PrefsIn(BaseModel):
    quiet: list[str] | None = None  # the columns grey everywhere (T315 §3)


@router.get("")
async def get_table(test: bool = False, user: User = Depends(editor_user)):
    return await table(test) | {"last": await last_view(user.email)}


@router.get("/catalog")
async def get_catalog(user: User = Depends(editor_user)):
    """Every column the table knows, with what it means (T470 §3): the site's file and the base's polls and fields."""
    return await catalog()


@router.put("/prefs")
async def put_prefs(data: PrefsIn, user: User = Depends(editor_user)):
    if data.quiet is not None:
        await set_pref(QUIET, list(dict.fromkeys(k.strip() for k in data.quiet if k.strip())))
    return await prefs()
