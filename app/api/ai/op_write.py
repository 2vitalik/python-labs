"""What an operation (T400) writes: the new value checked as the forms check it (parts_clean, my_states.rename, the menu's
targets), then put into the part through the history — the same paths as the student's own edit."""
from fastapi import HTTPException

from ai.context import Ctx
from ai.delta import norm
from ai.op_read import Off, item_of, same, spec_of, stat_of
from core.models.history import record
from models.game import Game
from options import unit
from parts_clean import choices, clean_states, clean_stats, kind_fields
from routes.my_states import rename

YES = {"true", "так", "yes", "1", "on"}


def form(e: HTTPException) -> Off:
    return Off(f"{e.detail.rstrip('.')} — зміни сам")


def bare(v: str, stat: dict, cat: dict) -> str:
    """A value said with the unit the page adds itself — the stat's own or its card's: «2 кл/тік» → «2»; any other word stays."""
    card = cat["stat"].get(stat["key"])
    for u in {stat.get("unit") or "", unit(card) if card else ""} - {""}:
        if v.lower().endswith(" " + u.lower()):
            return v[:-len(u)].strip()
    return v


def prop(ctx: Ctx, d: dict, value: str):
    """A choice by its value or its card's title, any case; a `multi` one — the whole new list, by commas."""
    spec, props = spec_of(d["key"]), ctx.docs[d["ref"]].props
    if spec["type"] == "choice":
        opts = choices(spec, ctx.cat)
        named = {o.lower(): o for o in opts} | {t.title.lower(): o for o in opts if (t := ctx.cat["fieldopt"].get(f"{spec['key']}:{o}"))}
        v = [named.get(w.strip().lower(), w.strip()) for w in (value.split(",") if spec.get("multi") else [value]) if w.strip()]
    else:
        v = value.strip().lower() in YES if spec["type"] == "bool" else value.strip()
    try:
        new = kind_fields("field", {"props": props | {spec["key"]: v}}, ctx.cat)["props"].get(spec["key"])
    except HTTPException as e:
        raise form(e)
    if new is None:
        raise Off("нове значення порожнє — зміни сам")
    return new


def parse(ctx: Ctx, d: dict, value: str, cur):
    """The new value as the game would store it, None — the bit goes; `cur` — the bit now. Off — what the form would not let through."""
    doc, part, v = ctx.docs[d["ref"]], d["part"], norm(value)
    if d["act"] == "remove":
        return None
    if part == "prop":
        return prop(ctx, d, value)
    if not v:
        raise Off("нове значення порожнє — зміни сам")
    if part == "" and (other := ctx.part(d["what"], v)) and other[0] != d["ref"]:
        raise Off(f"«{other[1]}» у грі вже є — перейменуй сам")
    if part == "stat":
        v = bare(v, stat_of(doc, d["key"], ctx.cat), ctx.cat)
        try:
            clean_stats([s | {"value": v} if s["key"] == d["key"] else s for s in doc.stats], ctx.cat)
        except HTTPException as e:
            raise form(e)
    if part == "state" and len(clean_states(states := [v if s == cur else s for s in doc.states])) != len(states):
        raise Off(f"стан «{v}» у неї вже є — перейменуй сам")
    if part == "item" and d["act"] == "set":
        if not (w := ctx.part("window", v)):
            raise Off(f"вікна «{v}» у грі нема — зміни сам")
        return w[0]
    if part == "item" and (it := item_of(ctx.menu(d["ref"]), v)) and not same(it["title"], cur):
        raise Off(f"пункт «{it['title']}» у цьому меню вже є — перейменуй сам")
    return value.strip() if part == "description" else v


def swap(rows: list[dict], row: dict, key: str, new) -> list[dict]:
    """`rows` with `row` changed in `key`, or without it (`new` None)."""
    i = rows.index(row)
    return rows[:i] + ([] if new is None else [row | {key: new}]) + rows[i + 1:]


async def write(game: Game, ctx: Ctx, d: dict, old, new, actor: str) -> None:
    """`old` → `new` in the bit (None — the bit goes); `old` is the bit now: a state or a renamed item is found by it."""
    doc, part = ctx.docs[d["ref"]], d["part"]
    if part == "state" and new is not None:
        await rename(game, doc, old, new, actor)  # the rules that name it follow
    elif part == "state":
        await record(doc, {"states": [s for s in doc.states if s != old]}, actor=actor)
    elif part == "stat":
        await record(doc, {"stats": swap(doc.stats, stat_of(doc, d["key"], ctx.cat), "value", new)}, actor=actor)
    elif part == "item":
        menu, is_set = ctx.menu(d["ref"]), d["act"] == "set"
        row = item_of(menu, d["key"] if is_set else old)
        await record(menu, {"items": swap(menu.items, row, "window" if is_set else "title", new)}, actor=actor)
    elif part == "prop":
        await record(doc, {"props": {k: v for k, v in (doc.props | {d["key"]: new}).items() if v is not None}}, actor=actor)
    else:
        await record(doc, {"description" if part == "description" else "title": new}, actor=actor)
