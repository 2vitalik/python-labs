"""What the model's answer is checked against (T291 §14): the cards a claim may name, the catalog's options, and what the
game already has — to say «уже є», to add to a thing only what it lacks (T392) and to point rules at its entities and windows."""
import dataclasses
import re
from dataclasses import dataclass

from beanie import PydanticObjectId

import options
from ai.delta import label, shown
from models.base_game import BaseGame
from models.game import Claim, Game, Part
from models.rule import Rule
from models.task import Task
from models.vocab import FIELD, sentence
from template_rules import sentence_key


@dataclass
class Ctx:
    cards: dict[str, Task]  # slug → card: active ones, drafts too for the admin (as options.catalog)
    cat: dict  # options.catalog(): roles, stats, field options
    parts: dict[tuple, tuple]  # (kind, title.lower()) → (id, title) of the game's parts
    field: str  # the game's field part id; "" — none
    rules: dict[str, str]  # sentence_key() → id of the game's rules
    claimed: set  # (task, part, rule) of the game's claims
    docs: dict[str, Part] = dataclasses.field(default_factory=dict)  # id → the game's part: by its order, then as made
    labels: dict[str, str] = dataclasses.field(default_factory=dict)  # «П1» → rule id: the rules in the order they were made
    laws: dict[str, Rule] = dataclasses.field(default_factory=dict)  # rule id → the rule
    claims: list[Claim] = dataclasses.field(default_factory=list)  # the game's claims: what a removal takes with it (T400)

    def part(self, kind: str, title: str) -> tuple | None:
        return self.parts.get((kind, title.strip().lower()))

    def rule(self, label: str) -> str:
        """A rule's id by its label: «П3», «п3.», «П 3»; "" — none."""
        return self.labels.get(re.sub(r"[\s.]", "", label).upper(), "")

    def label(self, rid: str) -> str:
        return next((n for n, r in self.labels.items() if r == rid), "")

    def menu(self, window: str) -> Part | None:
        return next((p for p in self.docs.values() if p.kind == "menu" and p.window == window), None)

    def title(self, pid: str) -> str:
        return self.docs[pid].title if pid in self.docs else ""

    def said(self, rid: str) -> str:
        """A rule's sentence as the site shows it, its entities and windows by title."""
        return sentence(self.laws[rid], lambda v: self.title(v) or str(v))


async def cards(admin: bool) -> dict[str, Task]:
    return {t.slug: t for t in await Task.find({"status": {"$in": ["active", "draft"] if admin else ["active"]}}).to_list()}


async def of_game(game: Game, admin: bool) -> Ctx:
    parts = sorted(await Part.find(Part.game == game.id).to_list(), key=lambda p: (p.order, p.created_at, p.id))
    rules = sorted(await Rule.find(Rule.game == game.id).to_list(), key=lambda r: (r.created_at, r.id))
    claims = await Claim.find(Claim.game == game.id).to_list()
    return Ctx(await cards(admin), await options.catalog(admin), {(p.kind, p.title.lower()): (str(p.id), p.title) for p in parts},
               next((str(p.id) for p in parts if p.kind == "field"), ""),
               {sentence_key(r.when, r.cond, r.then): str(r.id) for r in rules}, {(c.task, c.part, c.rule) for c in claims},
               {str(p.id): p for p in parts}, {f"П{i}": str(r.id) for i, r in enumerate(rules, 1)}, {str(r.id): r for r in rules}, claims)


async def of_names(names: list[str]) -> Ctx:
    """ai.replay: an empty game, or one with these entities and windows (a name stands for both), each with nothing in it."""
    parts = {(kind, n.lower()): (f"have-{kind}-{i}", n) for i, n in enumerate(names) for kind in ("entity", "window")}
    docs = {pid: Part(game=PydanticObjectId(), kind=kind, title=t) for (kind, _), (pid, t) in parts.items()}
    return Ctx(await cards(False), await options.catalog(False), parts, "", {}, set(), docs)


def stat(s: dict) -> str:
    return " ".join(x for x in (s.get("label") or s["key"], str(s["value"]), s.get("unit") or "") if x)


def named(card: Task | None) -> str:
    """A role or a window's type as the forms name it."""
    return card.title.lower() if card else ""


def entity(ctx: Ctx, p: Part) -> dict:
    return {"title": p.title, "role": named(ctx.cat["role"].get(p.role)) or p.role, "stats": [stat(s) for s in p.stats], "states": p.states}


def window(ctx: Ctx, p: Part) -> dict:
    """Its menu's items: «Грати → Гра», where an item leads somewhere."""
    menu = ctx.menu(str(p.id))
    items = [(it.get("title") or "без назви") + (f" → {ctx.title(w)}" if (w := it.get("window")) in ctx.docs else "")
             for it in (menu.items if menu else [])]
    return {"title": p.title, "type": named(ctx.cards.get(p.task)) or p.task, "items": items}


async def have(game: Game, ctx: Ctx) -> dict:
    """The «Уже є в грі» block of the user's message (prompt.have_text): each thing as the student's page shows it."""
    base = await BaseGame.find_one(BaseGame.slug == game.base_game) if game.base_game else None
    parts, rules = list(ctx.docs.values()), list(ctx.laws.values())
    props = ctx.docs[ctx.field].props if ctx.field in ctx.docs else {}
    out = {"base": base.title if base else game.base_custom,
           "field": [f"{label(s).lower()}: {shown(s, props[s['key']], ctx.cat)}" for s in FIELD if props.get(s["key"]) not in (None, "", [], False)],
           "entities": [entity(ctx, p) for p in parts if p.kind == "entity"],
           "rules": [{"n": n, "text": ctx.said(rid)} for n, rid in ctx.labels.items()],
           "windows": [window(ctx, p) for p in parts if p.kind == "window"],
           "levels": [p.title for p in parts if p.kind == "level"],
           # T400: what is claimed by hand on the game at large or on the field — a student may say such a thing is gone
           "cards": list(dict.fromkeys(ctx.cards[c.task].title for c in ctx.claims
                                       if not c.auto and not c.rule and c.part in ("", ctx.field) and c.task in ctx.cards))}
    effects = {e.get("kind") for r in rules for e in r.then}
    return out | {"empty": not (ctx.field or out["entities"] or out["rules"] or out["windows"] or out["levels"]),
                  "has": {"win": "win" in effects, "lose": "lose" in effects,
                          "controls": bool(props.get("control")) or any(r.when.get("kind") == "input" for r in rules)}}
