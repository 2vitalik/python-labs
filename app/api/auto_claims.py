"""Claims the description makes by itself (T270 §6): a window claims its type, an entity its role and its stats, the field
and a level their properties; what is drawn on the site (T276) — a level's map, a scenario of the game's moments; what
the description is worth by itself (T417, described.py) — a rule, a state, a parameter of the student's own.
Nobody adds or removes them by hand: sync() keeps them in step with the parts and the rules after each change.
After a catalog import that changes kinds, opts or stats — every game at once: uv run python auto_claims.py"""
import asyncio
from collections import Counter, defaultdict

import described
import moments
import options
import uploads
from auto_wants import drawn, wanted
from core.models.history import record, record_delete, record_new
from db import init_db
from models.game import Claim, Game, Part
from models.rule import Rule
from models.task import Task


def pair(wishes: list[dict], claims: list[Claim]) -> tuple[list[tuple[dict, Claim | None]], list[Claim]]:
    """Each wish with its claim — the one that says the same, else any still free — and the claims nothing asks for:
    a state taken from the middle of the list takes its own claim along, not the last one."""
    free, held = list(claims), []
    for params in wishes:
        if c := next((x for x in free if x.params == params), None):
            free.remove(c)
        held.append(c)
    return [(params, c or (free.pop(0) if free else None)) for params, c in zip(wishes, held)], free


async def sync(game: Game, actor: str) -> Counter:
    """Insert the missing auto-claims, refresh a stat's value, delete what the description no longer says. A place is a
    card on a part or on a rule. A hand-made claim of the same card on the same part (the window type before T270) is
    adopted rather than doubled. A card may be wanted on one place several times (a scenario, a state each). No alerts:
    the part's are enough. Returns how many claims were added, adopted, updated (a stat's value) and removed."""
    parts = await Part.find(Part.game == game.id).to_list()
    rules = await Rule.find(Rule.game == game.id).to_list()
    cat = await options.catalog(admin=True)
    own = [moments.MAP, moments.FRAMES, *described.SELF]  # a card the catalog has not (yet) — nothing
    cards = {t.slug for t in await Task.find({"slug": {"$in": own}, "status": {"$ne": "archived"}}).to_list()}
    want = defaultdict(list)
    for (slug, pid), params in wanted(parts, cat).items():
        want[(slug, pid, "")].append(params)
    for slug, pid in drawn(game, parts, cards):
        want[(slug, pid, "")].append({})
    for key, params in described.wanted(parts, rules, cat):
        if key[0] in cards:
            want[key].append(params)
    have, done = defaultdict(list), Counter()
    for c in await Claim.find(Claim.game == game.id).to_list():
        if slug := described.turned(c, want):
            await record(c, {"task": slug}, actor=actor)
            done["updated"] += 1
        if c.auto or (c.task, c.part, c.rule) in want:
            have[(c.task, c.part, c.rule)].append(c)
    for key in dict.fromkeys([*have, *want]):
        held, spare = pair(want.get(key, []), have.get(key, []))
        for c in spare:
            uploads.drop_shots(c)
            await record_delete(c, actor=actor)
            done["removed"] += 1
        for params, c in held:
            if c:
                if changes := await record(c, {"auto": True, "params": params}, actor=actor):
                    done["adopted" if "auto" in changes else "updated"] += 1
            else:
                c = Claim(game=game.id, task=key[0], part=key[1], rule=key[2], params=params, auto=True)
                await c.insert()
                await record_new(c, actor=actor)
                done["added"] += 1
    return done


async def main():
    await init_db()
    games = await Game.find_all().to_list()
    done = sum([await sync(g, actor="auto-sync") for g in games], Counter())
    print(f"ігор {len(games)} · авто-заявок додано {done['added']} · прийнято {done['adopted']} · "
          f"оновлено {done['updated']} · прибрано {done['removed']}")


if __name__ == "__main__":
    asyncio.run(main())
