"""Who the model should read (T456): a grade no live defense confirmed, and the free numbers say the work may not be what
it claims. A hint for the teacher — it changes no grade and no student sees it. The words are in app/vue/src/checkCols.js."""
from scan.rules import LLM
from scan.types import FULL, PART, RULES

V = 2  # bump when a threshold changes: a stored check says which ones made it
MANY, LOW = 6, 0.5  # claimed at least MANY code cards and the scan confirms fewer than LOW of them
BARE = 200  # own Python lines: «almost no code» next to a full description
ONE_DAY, BIG = 0.9, 500  # this share of at least BIG own lines added within one 24 h: a lab 1 file written in an evening is not it
LIVE = {"online", "live"}  # a defense that confirms the grade face to face


def match(claims: list, findings: list[dict]) -> dict:
    """{ok, part, of}: the student's claims on cards the scan reads (not returned) and how many it finds whole or in part.
    A card only a model can read counts once the scan carries its verdict: the rules alone say nothing of it."""
    state = {f["task"]: f.get("state") for f in findings}  # no scan — nothing to compare with: no claim is called unconfirmed
    mine = {c.task for c in claims if findings and c.status != "returned" and (c.task in RULES or c.task in LLM and c.task in state)}
    return {"ok": sum(state.get(t) == FULL for t in mine), "part": sum(state.get(t) == PART for t in mine), "of": len(mine)}


def scanned(findings: list[dict]) -> dict:
    return {k: sum(f.get("state") == k for f in findings) for k in ("full", "part", "none")}


def risk(rep: dict, code: dict, m: dict, live: bool, k: float = 1) -> list[str]:
    """Why the student is in the group — empty when not. `k` < 1 — thresholds k times as strict, so fewer get in."""
    if live:
        return []
    why = []
    if m["of"] >= MANY / k and m["ok"] < m["of"] * LOW * k:
        why.append(f"заявлено {m['of']} карток коду, скан знайшов {m['ok']}")
    if rep["level"] == "full" and code["lines"] < BARE * k:
        why.append(f"докладний опис ({rep['text']} знаків), а коду {code['lines']} рядків")
    if code["lines"] >= BIG / k and code["day"] >= 1 - (1 - ONE_DAY) * k:
        why.append(f"{round(code['day'] * 100)} % коду — за одну добу")
    return why
