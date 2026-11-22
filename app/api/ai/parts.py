"""Entities and levels of the answer → proposals: checked as the parts' forms check them (parts_clean.kind_fields). A thing the
game has under the same title carries only what it lacks (delta.py) and says where the game differs; with nothing new it is
«exists». Windows — windows.py."""
from fastapi import HTTPException

from ai import delta
from ai.out import Out, quote, text, title
from parts_clean import clean_states, clean_stats, kind_fields


def checked(out: Out, kind: str, d: dict, x: dict, label: str) -> bool:
    try:
        kind_fields(kind, d, out.ctx.cat)
        return True
    except HTTPException as e:
        out.unknown(quote(x), f"{label}: {e.detail}")
        return False


def named(out: Out, label: str, x: dict, taken: set) -> str:
    """The thing's title, or "" with the reason told; `taken` — the titles of its kind seen in this answer."""
    t = title(x)
    if not t:
        out.unknown(quote(x), f"{label} без назви")
        return ""
    if t.lower() in taken:
        out.unknown(quote(x), f"{label} «{t}» уже є серед пропозицій вище")
        return ""
    taken.add(t.lower())
    return t


def part(out: Out, kind: str, label: str, x: dict, d: dict, needs=(), more=None) -> None:
    """A new thing as it came; one the game has — `more(doc)` → (its title and type, only the new, «у грі інакше», needs)."""
    have = out.ctx.part(kind, d["title"])
    claims, new = out.claims(x, kind, f"{label} «{d['title']}»", (have[0], "") if have else None)
    if not have:
        key = out.add(kind, d | ({"claims": claims} if claims else {}), quote(x), needs=needs, like=out.like(x, kind, d["title"]))
        out.keys[(kind, d["title"].lower())] = key
        return
    base, add, differs, needs = more(out.ctx.docs[have[0]]) if more else ({"title": have[1]}, {}, [], [])
    add |= {"claims": new} if new else {}
    out.onto(kind, have[0], base | add, quote(x), bool(add), differs, needs)


def grown(out: Out, d: dict):
    """An entity the game has: its role stays, a description only where there is none. The stats and states it gets must
    pass the form's checks together with its own — the click writes them so (extend.py)."""
    def more(doc):
        stats, differs = delta.stats(doc.stats, d.get("stats", []), out.ctx.cat)
        add = {"stats": stats, "states": delta.states(doc.states, d.get("states", [])),
               "description": "" if doc.description.strip() else d.get("description", "")}
        if add["stats"] or add["states"]:
            clean_stats(doc.stats + add["stats"], out.ctx.cat)
            clean_states(doc.states + add["states"])
        return {"title": doc.title, "role": doc.role or d["role"]}, {k: v for k, v in add.items() if v}, differs, []
    return more


def entity(out: Out, x: dict, taken: set) -> None:
    if not (t := named(out, "Сутність", x, taken)):
        return
    stats = [{k: str(s.get(k, "")).strip() for k in ("key", "value", "unit")} for s in x.get("stats") or []]
    d = {"title": t, "role": x.get("role", ""), "icon": text(x, "icon"), "description": text(x, "description"),
         "stats": [{k: v for k, v in s.items() if v} for s in stats if s["key"] and s["value"]],
         "states": [s for s in map(str, x.get("states") or []) if s.strip()]}
    d = {k: v for k, v in d.items() if v or k == "role"}
    if not checked(out, "entity", d, x, f"Сутність «{t}»"):
        return out.failed.add(("entity", t.lower()))
    if not out.ctx.part("entity", t):
        out.name("entity", t)
    try:
        part(out, "entity", "Сутність", x, d, more=grown(out, d))
    except HTTPException as e:
        out.unknown(quote(x), f"Сутність «{t}»: {e.detail}")


def level(out: Out, x: dict, taken: set) -> None:
    if not (t := named(out, "Рівень", x, taken)):
        return
    props = {k: text(x, k) for k in ("mode", "count", "size")}
    d = {"title": t} | ({"description": s} if (s := text(x, "description")) else {}) | {k: v for k, v in props.items() if v}
    if checked(out, "level", {"props": props, "stats": []}, x, f"Рівень «{t}»"):
        part(out, "level", "Рівень", x, d)
