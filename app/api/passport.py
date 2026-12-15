"""A described game as the pages show it (the passport, T270 §14.5): its parts, claims and rules with the cards they name
and what the claims are worth. A student's game (routes/student_games.py) and a base game's etalon (routes/etalon.py) alike."""
from insides import head_of
from models.game import Claim, Game, Part
from models.rule import Rule
from models.task import Task
from own_cards import IDEA
from pricing import worth
from zones import kind_of


def task_index(tasks: list[Task]) -> dict:
    """Minimal card info for rendering claims/parts, drafts included (viewer may not see them in the catalog)."""
    return {t.slug: {"title": t.title, "coin": t.coin, "amount": t.amount, "slots": t.slots, "tags": t.tags,
                     "zone": t.zone, "subzone": t.subzone, "status": t.status, "kind": kind_of(t), "icon": t.icon,
                     "opt": t.opt, "description": t.description, "max_count": t.max_count, "tiers": t.tiers,
                     "parent": t.parent, "rule": t.rule, "proof": t.proof, "core": t.core} for t in tasks}


def coins_of(claims: list[Claim], tasks: list[Task]) -> dict:
    """What the claims are worth by kind of coin, claimed and accepted apart (T240; informational until grading).
    A card counts at most max_count times a game (0 — no cap): five enemies are one coin for the role «ворог» (T270);
    its repeats get cheaper by its price steps, the accepted ones taking the dearest places (pricing.py, T291 §13).
    A card outside the core (T319) counts as claimed only what the teacher accepted; the rest is `asked` — waits for the card.
    `idea` — the part of `asked` on the student's own cards (T443): its price is the student's guess."""
    out: dict[str, dict] = {"claimed": {}, "accepted": {}, "asked": {}, "idea": {}}
    for t in tasks:
        if not t.coin:
            continue
        mine = [c for c in claims if c.task == t.slug]
        every, ok = worth(t, len(mine)), worth(t, sum(c.status == "accepted" for c in mine))
        for key, w in (("claimed", every if t.core else ok), ("accepted", ok), ("asked", 0 if t.core else every - ok),
                       ("idea", every - ok if t.status == IDEA else 0)):
            if w:
                out[key][t.coin] = round(out[key].get(t.coin, 0) + w * t.amount, 2)
    return out


def head(game: Game) -> dict:
    """The same shape with the game's head alone: for a reader its insides are locked for (insides.py)."""
    return {"game": head_of(game), "parts": [], "claims": [], "rules": [], "coins": coins_of([], []), "tasks": {}}


async def passport(game: Game) -> dict:
    parts = await Part.find(Part.game == game.id).sort("order", "created_at").to_list()
    claims = await Claim.find(Claim.game == game.id).sort("created_at").to_list()
    rules = await Rule.find(Rule.game == game.id).sort("created_at").to_list()
    slugs = {p.task for p in parts if p.task} | {c.task for c in claims} | {i["task"] for p in parts for i in p.items if i.get("task")}
    tasks = await Task.find({"slug": {"$in": list(slugs)}}).to_list()
    return {"game": game.api(), "parts": [p.api() for p in parts], "claims": [c.api() for c in claims],
            "rules": [r.api() for r in rules], "coins": coins_of(claims, tasks), "tasks": task_index(tasks)}
