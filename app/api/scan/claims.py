"""Claims the student makes from the scan in one click (T401 §5): the proof is the code the rules read."""
from aiogram import html
from core.bot.alerts import event
from core.models.history import record_new
from core.models.user import Status, User
from fastapi import HTTPException

import field_claims
from bot import game_alerts
from claims_clean import WHY_MIN, clean_params, clean_why
from models.game import Claim, Game
from models.scan import Scan
from models.task import Task
from routes.my_claims import check_place, check_unique
from scan.view import row


def code_of(f: dict) -> dict:
    refs = [{"label": p["label"], "file": r["file"], "line": r["line"], "end": r["end"]} | ({"sha": r["sha"]} if r.get("sha") else {})
            for p in f["parts"] for r in p.get("refs", [])]
    return {"sha": f["sha"], "since": f["since"], "refs": refs}


def found_at(f: dict) -> str:
    """«Сайт знайшов у коді: game/field.py:41 — for з range» — the line to a card outside the core the student left empty."""
    p, r = next(((p, r) for p in f["parts"] for r in p.get("refs", [])), ({"label": ""}, {}))
    where = f"{r['file']}:{r['line']}" if r.get("file") else r.get("text", "")
    return f"Сайт знайшов у коді: {where} — {p['label']}"


async def make(user: User, game: Game, owner: str, slugs: list[str], notes: dict[str, str], quick: bool) -> tuple[list[Claim], list[str]]:
    s = await Scan.find_one(Scan.user == owner)
    found = {f["task"]: f for f in s.findings} if s else {}
    tasks = {t.slug: t for t in await Task.find({"slug": {"$in": slugs}, "status": "active"}).to_list()}
    slugs = list(dict.fromkeys(slugs))
    if bad := [x for x in slugs if x not in tasks or found.get(x, {}).get("state") != "full"]:
        raise HTTPException(422, {"not_full": bad})
    notes = {k: " ".join(str(v).split()) for k, v in notes.items()}
    teacher = user.status == Status.admin  # a doubtful card asks the student's own line even of one who claims in one click
    if short := [x for x in slugs if (not quick or found[x].get("doubt") and not teacher) and len(notes.get(x, "")) < WHY_MIN]:
        raise HTTPException(422, {"need_note": short})
    have = {c.task for c in await Claim.find(Claim.game == game.id, {"task": {"$in": slugs}}).to_list()}
    made, skipped = [], [x for x in slugs if x in have]
    for slug in (x for x in slugs if x not in have):
        task, f = tasks[slug], row(s, found[slug], tasks[slug], None)
        part = await field_claims.field_of(game, task)
        await check_place(game, task, part, "")
        await check_unique(game, slug, part, "", task)
        note = notes.get(slug, "")
        link = next((r["url"] for p in f["parts"] for r in p["refs"] if r["url"]), "")
        claim = Claim(game=game.id, task=slug, part=part, note=note if task.core else "", link=link, code=code_of(f),
                      params=clean_params(task, {}, loose=True), why="" if task.core else clean_why(task, note or found_at(f), True))
        await claim.insert()
        await record_new(claim, actor=user.email)
        made.append(claim)
    return made, skipped


async def alert(user: User, game: Game, made: list[Claim]) -> None:
    """One line for the whole batch: a click on «Додати всі» is one piece of news, not ten."""
    titles = {t.slug: t.title for t in await Task.find({"slug": {"$in": [c.task for c in made]}}).to_list()}
    rows = [f"💻 {html.quote(titles.get(c.task, c.task))}" for c in made]
    await game_alerts.send("claim", event(0, f"Заявки з коду ({len(made)})", user, rows), user.email, game.id)
