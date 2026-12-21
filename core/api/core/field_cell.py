"""A composite cell the teacher puts together in the form of an own column (T473): a field of type `look` keeps no values —
its cell is made of other columns of the catalog (T470 §4)."""
from fastapi import HTTPException

from core.models.field import Cell, Field
from core.table_catalog import known, static
from core.table_catalog_db import generic

MAIN = 2  # the big value and what stands in for it when empty — as the form has them
PARTS = ("sub", "late", "tone", "mark", "link")


def fits(key: str, scope: str) -> bool:
    """A column the catalog knows: no family and no brick (`polls:lab`, `b:late`), no composite of the site's; a field on
    a student has none said of «this lab». No catalog to ask — any column."""
    if ":" in key:
        return False
    cols = static()["cols"]
    keys, labs, looks = {c["key"] for c in cols}, {c["key"] for c in cols if c.get("lab")}, {c["key"] for c in cols if c.get("cell")}
    this_lab = key in labs or key.endswith(".lab")
    return not cols or (known(key, keys, labs) and generic(key) not in looks and (scope == "lab" or not this_lab))


def keys_of(cell: Cell) -> list[str]:
    return [*cell.main, *(k for p in PARTS if (k := getattr(cell, p)))]


def part_of(key: str, fields: list[Field]) -> list[str]:
    """The composites a field is a part of, by their titles: such a field does not become a composite itself."""
    return [f.title for f in fields if f.type == "look" and f.cell and f.key != key
            and any(k.startswith("f.") and k.split(".")[1] == key for k in keys_of(f.cell))]


def clean_cell(cell: Cell, scope: str, banned: frozenset[str] | set[str] = frozenset()) -> Cell:
    """The cell as it is stored: the keys trimmed, a big value said twice — once. `banned` — the keys of the fields it may not
    be made of: itself and the other composites."""
    out = Cell(main=list(dict.fromkeys(k.strip() for k in cell.main if k.strip())), **{p: getattr(cell, p).strip() for p in PARTS})
    if not out.main:
        raise HTTPException(422, "Складеній клітинці потрібне велике значення")
    if len(out.main) > MAIN:
        raise HTTPException(422, f"Великих значень — не більше {MAIN}")
    keys = keys_of(out)
    if bad := [k for k in keys if k.startswith("f.") and k.split(".")[1] in banned]:
        raise HTTPException(422, f"Складена клітинка не складається з себе чи з іншої складеної: {', '.join(bad)}")
    if bad := [k for k in keys if not fits(k, scope)]:
        raise HTTPException(422, f"У складену клітинку не годяться: {', '.join(bad)} — колонки нема в каталозі, вона сама складена, "
                                 "або вона «цієї лаби», а поле на студента")
    return out


def cell_of(kind: str, cell: Cell | None, scope: str, now: Field | None = None, banned: frozenset[str] | set[str] = frozenset()) -> Cell | None:
    """The cell a field is saved with: only a `look` has one. A change that sends none (an older form) keeps the one it has —
    checked anew when the field moves between «на студента» and «на лабу»."""
    if kind != "look":
        return None
    if cell is None and now and now.cell:
        return now.cell if scope == now.scope else clean_cell(now.cell, scope, banned)
    return clean_cell(cell or Cell(), scope, banned)
