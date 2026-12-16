"""The teacher's own words at a defense (T449): phrases that turn into buttons and the questions asked. A page sends only
what it changed; the same text in another case or with a dot at the end is the same one. The bank is the defenses
themselves: what was written at one is offered at the next, the most used first, the first samples of the words after."""
import re

from fastapi import HTTPException

import defense_vocab as V
from models.defense import Defense

NOPE = "Такого значення в захисті нема."
ID = re.compile(r"[0-9A-Za-z]{1,24}")  # a question's id: the page gives it


def bad(say: str = NOPE):
    raise HTTPException(422, say)


def line(text: str, cut: int) -> str:
    """One line: no breaks, no doubled spaces, `cut` characters at most."""
    return " ".join(text.split())[:cut].rstrip()


def same(text: str) -> str:
    return text.lower().rstrip(". ")


def phrases(saved: list, sent: dict) -> list:
    """`{text: tone | null}`: a new phrase goes to the end, a known one keeps its first spelling and takes the new tone."""
    out = [dict(p) for p in saved]
    for text, tone in sent.items():
        text = line(text, V.PHRASE)
        if not text or not (tone is None or isinstance(tone, str) and tone in V.TONES):
            bad()
        at = next((p for p in out if same(p["text"]) == same(text)), None)
        if tone is None:
            out = [p for p in out if p is not at]
        elif at:
            at["tone"] = tone
        else:
            out.append({"text": text, "tone": tone})
    return out


def asks(saved: list, sent: dict) -> list:
    """`{id: {q?, a?, note?} | null}`: a new id is a new row at the end, never one without its question."""
    out = [dict(a) for a in saved]
    for id, row in sent.items():
        if not ID.fullmatch(id) or row is not None and not (isinstance(row, dict) and row.keys() <= {"q", "a", "note"}
                                                            and all(isinstance(v, str) for v in row.values())):
            bad()
        at = next((a for a in out if a["id"] == id), None)
        if row is None:
            out = [a for a in out if a is not at]
            continue
        row = {k: v if k == "a" else line(v, V.ASK if k == "q" else V.ASK_NOTE) for k, v in row.items()}
        if row.get("a", "") not in ("", *V.ANSWERS):
            bad()
        if not row.get("q", at and at["q"]):
            bad("Питання не може бути порожнім.")
        if at:
            at.update(row)
        else:
            out.append({"id": id, "q": "", "a": "", "note": ""} | row)
    return out


def bank(docs: list[dict]) -> dict:
    """`docs` — the defenses' phrases and asks, the oldest first; a phrase keeps its first spelling and its latest tone."""
    said, asked = {}, {}
    for d in docs:
        for p in d.get("phrases", []):
            row = said.setdefault(same(p["text"]), {"text": p["text"], "tone": p["tone"], "n": 0})
            row["tone"], row["n"] = p["tone"], row["n"] + 1
        for a in d.get("asks", []):
            asked.setdefault(same(a["q"]), {"q": a["q"], "n": 0})["n"] += 1
    for tone, texts in V.PHRASES.items():
        for text in texts:
            said.setdefault(same(text), {"text": text, "tone": tone, "n": 0})
    for q in V.ASKS:
        asked.setdefault(same(q), {"q": q, "n": 0})
    return {"phrases": sorted(said.values(), key=lambda r: -r["n"]), "asks": sorted(asked.values(), key=lambda r: -r["n"])}  # stable: a tie keeps the first seen first


async def of_all() -> dict:
    found = Defense.get_pymongo_collection().find({}, {"phrases": 1, "asks": 1, "_id": 0}).sort("created_at", 1)
    return bank(await found.to_list())
