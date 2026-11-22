"""The click on proposals about things the game has (T392): their new bits go into the parts — stats, states, a description
where there is none, the field's properties, menu items — each as a change in the game's history. Asked after templates.pour(),
so an item may lead to a window of the same click; each bit is looked for again (delta.py): a second click adds nothing, and
no value the part has is overwritten."""
from fastapi import HTTPException

import auto_claims
import options
from ai import delta
from core.models.history import record, record_new
from core.models.user import User
from models.game import Game, Part
from parts_clean import clean_states, clean_stats, kind_fields

GROUPS = ("entity", "window", "field")


async def entity(part: Part, d: dict, cat: dict, actor: str) -> dict:
    stats, _ = delta.stats(part.stats, d.get("stats", []), cat)
    states = delta.states(part.states, d.get("states", []))
    data = {"description": d["description"]} if d.get("description") and not part.description.strip() else {}
    if stats or states:
        clean_stats(part.stats + stats, cat)  # together with the part's own — the form's check; its own rows stay as they are
        clean_states(part.states + states)
        data |= {"stats": part.stats + clean_stats(stats, cat), "states": part.states + states}
    return await record(part, data, actor=actor)


async def field(part: Part, d: dict, cat: dict, actor: str) -> dict:
    add, _ = delta.props(part.props, d, cat)
    if not add:
        return {}
    props = delta.merged(part.props, add)
    kind_fields("field", {"props": props}, cat)
    return await record(part, {"props": props}, actor=actor)


async def window(game: Game, part: Part, d: dict, parts: list[Part], actor: str) -> dict:
    """The items go into the window's menu; a window without one gets it, titled as the page titles it (MenuItems.vue)."""
    menu = next((p for p in parts if p.kind == "menu" and p.window == str(part.id)), None)
    add, _ = delta.items(menu.items if menu else [], d.get("items", []), lambda _: "")
    ids = {p.title.lower(): str(p.id) for p in parts if p.kind == "window"}
    rows = [{"title": it["title"], "window": ids.get(it.get("window", "").lower(), ""), "task": it.get("task", ""),
             "note": it.get("note", "")} for it in add]
    if not rows:
        return {}
    if menu:
        return await record(menu, {"items": menu.items + rows}, actor=actor)
    menu = Part(game=game.id, kind="menu", title=f"Меню «{part.title}»", window=str(part.id), items=rows)
    await menu.insert()
    await record_new(menu, actor=actor)
    parts.append(menu)
    return {"items": rows}


async def extend(game: Game, user: User, items: list[dict]) -> tuple[int, dict[str, str]]:
    """How many parts grew; the proposals that could not — key → why in words."""
    todo = [it for it in items if it.get("on") and it["group"] in GROUPS]
    if not todo:
        return 0, {}
    cat = await options.catalog(options.is_admin(user))
    parts = await Part.find(Part.game == game.id).to_list()
    by_id = {str(p.id): p for p in parts}
    grew, failed = 0, {}
    for it in todo:
        g, d = it["group"], it["data"]
        part = by_id.get(it["on"]) or next((p for p in parts if p.kind == g and (g == "field" or p.title.lower() == d["title"].lower())), None)
        name = "Поле" if g == "field" else d["title"]
        if not part:
            failed[it["key"]] = f"«{name}»: у грі цього вже нема"
            continue
        try:
            if g == "window":
                grew += bool(await window(game, part, d, parts, user.email))
            else:
                grew += bool(await (entity if g == "entity" else field)(part, d, cat, user.email))
        except HTTPException as e:
            failed[it["key"]] = f"«{name}»: {e.detail}"
    if grew:
        await auto_claims.sync(game, user.email)
    return grew, failed
