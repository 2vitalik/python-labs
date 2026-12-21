"""The columns /table knows, for the server (T470 §3): the site's file built from the JS (`node core/ui/tools/catalog.mjs`)
and what the base adds; which columns a view's query names, which of them nobody knows — a view may not bring in new ones."""
import json
import re
from functools import cache
from pathlib import Path

from fastapi import HTTPException

from core.config import settings
from core.fields_seed import ensure_fields
from core.models.view import View
from core.table_catalog_db import db_cols

FILE: Path | None = None  # the site says where its file is: table_seed.py
FAMILY = re.compile(r"polls:.*|fields:(lab\d*)?")
OF_BASE = re.compile(r"poll\.[^.]+(\.doubt)?|f\.[^.]+(\.(lab|new|\d+))?")  # the base's columns, known by their shape without reading it
OF_LAB = re.compile(r"lab(\d+)(\..+)?")  # lab3.answer — lab.answer of lab 3


@cache
def _read(path: str, mtime: float) -> dict:
    return json.loads(Path(path).read_text())


def static() -> dict:
    """The site's file, read once for each version of it: rebuilt by the script, it is read again without a restart."""
    if not FILE or not FILE.is_file():
        return {"cols": [], "cats": []}
    return _read(str(FILE), FILE.stat().st_mtime)


async def catalog() -> dict:
    await ensure_fields()
    data = static()
    return {**data, "cols": [*data["cols"], *await db_cols({c["key"]: c["name"] for c in data["cols"]})]}


def cut(text: str, sep: str) -> list[str]:
    """`text` cut at `sep` with no \\ before it — tableWhere.js; the pieces keep their escapes."""
    out = [""]
    for m in re.finditer(r"\\.|.", text, re.S):
        if m[0] == sep:
            out.append("")
        else:
            out[-1] += m[0]
    return out


def split(s) -> list[str]:
    return [k for k in str(s or "").split(",") if k]


def ids(query: dict) -> set[str]:
    """Every column a view's query names: shown (`-name` hides «Студент»), grouped by (`-` — by nothing), sorted by (`-` — the
    other way), filtered on — a plain `f.<id>`, and each condition of `w`: [any;]row;row — row: cond|cond — cond: [!]id=spec."""
    out = {k for k in split(query.get("cols")) if k != "-name"} | {k for k in split(query.get("group")) if k != "-"}
    out |= {k.removeprefix("-") for k in split(query.get("sort"))} | {k[2:] for k, v in query.items() if k.startswith("f.") and v not in ("", None)}
    rows = cut(str(query.get("w") or ""), ";")
    for c in (c for row in (rows[1:] if rows[0] == "any" else rows) for c in cut(row, "|")):
        key, _, spec = c.removeprefix("!").partition("=")
        if key and spec:
            out.add(key)
    return out


def known(key: str, keys: set[str], labs: set[str]) -> bool:
    lab = OF_LAB.fullmatch(key)
    return (key == "name" or key in keys or key.startswith("b:") or bool(FAMILY.fullmatch(key) or OF_BASE.fullmatch(key))  # b:<slug> — a brick (T474)
            or bool(lab and 1 <= int(lab[1]) <= settings.labs and f"lab{lab[2] or ''}" in labs))


def unknown(query: dict) -> list[str]:
    """The query's columns the catalog does not know; with no catalog — none."""
    cols = static()["cols"]
    keys, labs = {c["key"] for c in cols}, {c["key"] for c in cols if c.get("lab")}
    return sorted(k for k in ids(query) if not known(k, keys, labs)) if cols else []


async def check(query: dict, slug: str = ""):
    """A view saved: 422 on the columns it brings in that the catalog does not know. Those the view `slug` — itself, or the one
    it is made from — named already pass: a view with a column long gone saves as it did."""
    if not (bad := unknown(query)):
        return
    old = await View.find_one(View.slug == slug) if slug else None
    if new := [k for k in bad if k not in unknown(old.query if old else {})]:
        raise HTTPException(422, f"Колонок нема в каталозі: {', '.join(new)}; якщо колонку щойно додано в код — node core/ui/tools/catalog.mjs")


def watchable(key: str) -> bool:
    """A date column of the catalog, not of a lab — what a checkmark may watch; with no catalog to ask — any."""
    cols = static()["cols"]
    return not cols or any(c["key"] == key and c.get("type") == "date" and not c.get("lab") for c in cols)
