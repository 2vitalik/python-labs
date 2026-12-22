"""How much a student wrote about the game (T456): the characters of the description, «моменти», the parts, the notes of
rules and claims — their own words only: a line poured from a reference description (templates.py) does not count."""
import re
from functools import lru_cache

import yaml

from templates import DIR

# rep.level by own characters; the words of these lines are in app/vue/src/checkCols.js — change both
# measured on a copy of the server's base with every text in (T484): of 109 students 33 · 24 · 23 · 29
EMPTY, THIN, FULL = 100, 1500, 6000  # < EMPTY порожній · < THIN поверхневий · < FULL нормальний · else докладний
LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")  # a picture or a link counts by its words, not its address
URL = re.compile(r"https?://\S+")
MARKS = re.compile(r"[#*_>`|~-]{2,}|^[#>*\-\s]+", re.MULTILINE)


def plain(md: str) -> str:
    return " ".join(MARKS.sub(" ", URL.sub(" ", LINK.sub(r"\1", md or ""))).split())


def strings(node) -> list[str]:
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        node = list(node.values())
    return [s for x in node for s in strings(x)] if isinstance(node, list) else []


@lru_cache(1)
def poured() -> frozenset[str]:
    """Every line of every reference description, as plain(): what a student may have poured rather than written."""
    return frozenset(plain(s) for p in DIR.glob("*.yaml") for s in strings(yaml.safe_load(p.read_text())) if len(s) > 12)


def level(n: int) -> str:
    return "empty" if n < EMPTY else "thin" if n < THIN else "normal" if n < FULL else "full"


def measure(game=None, parts=(), rules=(), claims=()) -> dict:
    """{text, level, by: {game, moments, parts, rules, claims}, poured}: characters by where they stand; no game — nothing."""
    by, tpl = dict.fromkeys(("game", "moments", "parts", "rules", "claims"), 0), 0
    texts = [("game", game.description if game else ""), ("moments", game.moments if game else ""), *(("parts", p.description) for p in parts),
             *(("rules", r.note) for r in rules), *(("claims", t) for c in claims if not c.auto for t in (c.note, c.why))]
    for where, md in texts:
        s = plain(md)
        if s in poured():
            tpl += len(s)
        else:
            by[where] += len(s)
    n = sum(by.values())
    return {"text": n, "level": level(n), "by": by, "poured": tpl}
