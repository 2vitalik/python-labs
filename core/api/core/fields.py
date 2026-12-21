"""The teacher's own columns (T240): a new field cleaned, its key made of its title; a value — field_value.py."""
import re

from fastapi import HTTPException
from pydantic import BaseModel

from core.field_cell import cell_of
from core.models.field import COLORS, Cell, Field, Option, Scope, Type
from core.table_catalog import watchable

TRANSLIT = dict(zip("абвгґдеєжзиіїйклмнопрстуфхцчшщьюяыэёъ", ["a", "b", "v", "h", "g", "d", "e", "ie", "zh", "z", "y", "i", "i", "i", "k", "l", "m",
                                                           "n", "o", "p", "r", "s", "t", "u", "f", "kh", "ts", "ch", "sh", "shch", "", "iu", "ia", "y", "e", "e", ""]))
ABOUT = 300  # characters of a field's «Опис»
LATER = ("about", "watch", "spread")  # since T470: a change that does not send one leaves it be — an older form knows nothing of them


class OptionIn(BaseModel):
    id: str = ""  # an existing answer keeps its id; a new one gets the next free
    text: str = ""
    emoji: str = ""
    color: str = ""


class FieldIn(BaseModel):
    title: str = ""
    emoji: str = ""
    type: Type = "bool"
    options: list[OptionIn] = []
    scope: Scope = "student"
    about: str = ""
    watch: str = ""
    spread: bool | None = None  # a new field: None — only where it is added
    cell: Cell | None = None  # a `look`: what its cell is made of (field_cell.py)


def slugify(text: str) -> str:
    """«Якість коду» → `iakist-kodu`: the key of a field or a view, Latin only, so a URL reads."""
    latin = "".join(TRANSLIT.get(c, c) for c in text.lower().replace("'", "").replace("ʼ", "").replace("’", ""))
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", latin)).strip("-")


def free_key(key: str, taken: set[str], fallback: str) -> str:
    """`key`, or `key-2`, `key-3`… while it is taken; an empty key becomes `fallback`."""
    base = key or fallback
    out, n = base, 1
    while out in taken:
        n += 1
        out = f"{base}-{n}"
    return out


def clean_options(data: list[OptionIn]) -> list[Option]:
    options, taken = [], {o.id for o in data if o.id}
    for o in data:
        text, emoji = " ".join(o.text.split()), o.emoji.strip()
        if not text and not emoji:
            continue
        if o.color and o.color not in COLORS:
            raise HTTPException(422, f"Кольору «{o.color}» нема в палітрі")
        oid = o.id or free_key(slugify(text) or "o", taken, "o")
        taken.add(oid)
        options.append(Option(id=oid, text=text, emoji=emoji, color=o.color))
    if len({(o.emoji, o.text) for o in options}) < len(options):
        raise HTTPException(422, "Два однакові варіанти")
    return options


def clean(data: FieldIn, now: Field | None = None, banned: frozenset[str] | set[str] = frozenset()) -> dict:
    """A new field's own; a change to `now` — of LATER only those sent. `banned` — what a composite may not be made of."""
    title, about = " ".join(data.title.split()), " ".join(data.about.split())
    if not title:
        raise HTTPException(422, "Назви поле")
    if len(about) > ABOUT:
        raise HTTPException(422, f"Опис — до {ABOUT} символів")
    options = clean_options(data.options) if data.type in ("select", "multi") else []
    if data.type in ("select", "multi") and not options:
        raise HTTPException(422, "Селекту потрібен хоча б один варіант")
    out = {"title": title, "emoji": data.emoji.strip(), "type": data.type, "options": options, "scope": data.scope, "about": about,
           "watch": data.watch.strip(), "spread": bool(data.spread), "cell": cell_of(data.type, data.cell, data.scope, now, banned)}
    if now:
        out = {k: v for k, v in out.items() if k not in LATER or (k in data.model_fields_set and getattr(data, k) is not None)}
    was = now.watch if now else ""
    if out.get("watch", was) and (out["type"] != "bool" or out["scope"] != "student"):
        raise HTTPException(422, "Стежити за датою може лише галочка на студента")
    if out.get("watch", was) != was and out["watch"] and not watchable(out["watch"]):  # one set before stays, gone from the catalog or not
        raise HTTPException(422, f"Колонки-дати «{out['watch']}» нема в каталозі (лабові не годяться)")
    return out

