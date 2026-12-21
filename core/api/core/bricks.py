"""The bricks of views (T474): read; what their forms send, cleaned and checked; which a view names, which live views name one."""
from fastapi import HTTPException
from pydantic import BaseModel

from core.bricks_seed import ensure_bricks
from core.models.view import View, ViewBrick
from core.table_catalog import ids, split, unknown
from core.views_in import query, short, words

KEYS = {"cols": ("cols",), "filter": ("w",), "group": ("group",), "sort": ("sort",)}  # a filter keeps its plain f.<column> too
TITLE, ABOUT, SECTION = 80, 200, 40


class BrickIn(BaseModel):
    title: str = ""
    about: str = ""
    section: str = ""
    kind: str = ""
    part: dict = {}


async def all_bricks() -> list[ViewBrick]:
    """Every brick, archived too; the site's own are made first if missing."""
    await ensure_bricks()
    return await ViewBrick.find_all().sort("order", "created_at").to_list()


async def get_brick(slug: str) -> ViewBrick:
    b = await ViewBrick.find_one(ViewBrick.slug == slug)
    if not b:
        raise HTTPException(404, f"Цеглинки «{slug}» нема")
    return b


def named(q: dict) -> set[str]:
    """The slugs of the bricks a view's query names: `b:<slug>` wherever a column may stand."""
    return {k[2:] for k in ids(q) if k.startswith("b:")}


async def users(slug: str) -> list[View]:
    """The live views that name the brick."""
    return [v for v in await View.find({"archived_at": None}).sort("order", "created_at").to_list() if slug in named(v.query)]


def kind(s: str) -> str:
    if s not in KEYS:
        raise HTTPException(422, "Рід цеглинки — cols, filter, group або sort")
    return s


def title(s: str) -> str:
    if not words(s):
        raise HTTPException(422, "Назви цеглинку")
    return short(words(s), TITLE, "Назва цеглинки")


def part(of: str, raw: dict) -> dict:
    """Only the keys of its kind. «Студент» (`name`) is the view's own, not a brick's; a filter of no condition, a sort by
    nothing — empty; `-` of a grouping is «no groups»."""
    out = {k: v for k, v in query(raw).items() if (k in KEYS[of] or (of == "filter" and k.startswith("f."))) and v.strip()}
    if "cols" in out:
        out["cols"] = ",".join(k for k in split(out["cols"]) if k not in ("name", "-name"))
    out = {k: v for k, v in out.items() if v}
    if not out or (of != "group" and not ids(out) - {""}):
        raise HTTPException(422, "Цеглинка порожня")
    if named(out):
        raise HTTPException(422, "У цеглинці не може бути іншої цеглинки")
    if bad := unknown(out):
        raise HTTPException(422, f"Колонок нема в каталозі: {', '.join(bad)}")
    return out


CLEAN = {"title": title, "about": lambda s: short(s.strip(), ABOUT, "«Для чого»"), "section": lambda s: short(words(s), SECTION, "Розділ")}


def clean(data: BrickIn, of: str, keys=("title", "about", "section", "part")) -> dict:
    """The brick's own fields among `keys`, cleaned; `part` — as one of the kind `of`."""
    out = {k: f(getattr(data, k)) for k, f in CLEAN.items() if k in keys}
    return out | ({"part": part(of, data.part)} if "part" in keys else {})
