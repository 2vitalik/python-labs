"""The bit an operation is about (T400): a part's title or description, a stat, a state, a menu item, the field's property —
found the way the forms find a double (parts_clean, delta.py), read as the game stores it and said as the page says it.
The proposal reads it from the answer's context (ops.py), the click from the base again (op_run.py)."""
from ai.context import Ctx
from ai.delta import label, norm
from ai.delta import shown as option
from models.game import Part
from models.vocab import FIELD

GONE, SO = "у грі цього вже нема", "у грі вже так"
DRIFT, LATE = "у грі вже інакше — перевір картку ще раз", "Гру після цього змінено — поверни вручну"
LABEL = {"": "назва", "description": "опис", "state": "стан", "item": "пункт меню"}


class Off(Exception):
    """The operation cannot be: why, ending with what the student does by hand."""


def same(a, b) -> bool:
    return norm(a).lower() == norm(b).lower()


def alike(a, b) -> bool:
    """The same value: words whatever their spaces, a list whatever its order."""
    if isinstance(a, list) and isinstance(b, list):
        return sorted(map(str, a)) == sorted(map(str, b))
    return norm(a) == norm(b) if isinstance(a, str) and isinstance(b, str) else a == b


def stat_of(doc: Part, key: str, cat: dict) -> dict | None:
    """By key, label or its catalog card's title, any case — as delta.stats finds one."""
    card = cat["stat"].get(key)
    names = {key.lower(), (card.title if card else key).lower()}
    return next((s for s in doc.stats if {s["key"].lower(), (s.get("label") or s["key"]).lower()} & names), None)


def item_of(menu: Part | None, title: str) -> dict | None:
    return next((it for it in (menu.items if menu else []) if same(it.get("title"), title)), None)


def spec_of(key: str) -> dict | None:
    return next((f for f in FIELD if f["key"] != "layers" and key.lower() in (f["key"], label(f).lower())), None)


def resolve(ctx: Ctx, d: dict) -> None:
    """`key` as the game has it and `label` — how the card names the bit; Off for a property the field has not."""
    doc, part, key = ctx.docs[d["ref"]], d["part"], d["key"]
    d["key"], d["label"] = ("" if part in ("", "description") else key), LABEL.get(part, "")
    if part == "stat" and (s := stat_of(doc, key, ctx.cat)):
        d["key"], d["label"] = s["key"], s.get("label") or s["key"]
    elif part == "state":
        d["key"] = next((s for s in doc.states if same(s, key)), key)
    elif part == "item":
        d["key"] = (item_of(ctx.menu(d["ref"]), key) or {}).get("title", key)
    elif part == "prop":
        if not (spec := spec_of(key)):
            raise Off(f"властивості «{key}» у поля нема — зміни сам")
        d["key"], d["label"] = spec["key"], label(spec)


def read(ctx: Ctx, d: dict, word: str = ""):
    """The bit now, as the game stores it; None — not there. `word` — a state or an item looked for under another word."""
    doc, part, key = ctx.docs[d["ref"]], d["part"], word or d["key"]
    if part == "stat":
        return (stat_of(doc, key, ctx.cat) or {}).get("value")
    if part == "state":
        return next((s for s in doc.states if same(s, key)), None)
    if part == "item":
        it = item_of(ctx.menu(d["ref"]), key)
        return None if it is None else (it.get("window") or "") if d["act"] == "set" else it["title"]
    if part == "prop":
        v = doc.props.get(key)
        return None if v in (None, "", []) else v
    return doc.description if part == "description" else doc.title


def shown(ctx: Ctx, d: dict, raw) -> str:
    """A value in the page's words: a stat with its unit, where an item leads, an option by its card's title."""
    if raw is None:
        return ""
    if d["part"] == "stat":
        unit = (stat_of(ctx.docs[d["ref"]], d["key"], ctx.cat) or {}).get("unit") or ""
        return f"{raw} {unit}".strip()
    if d["part"] == "item" and d["act"] == "set":
        return f"веде на «{t}»" if (t := ctx.title(raw)) else "нікуди не веде"
    return option(spec_of(d["key"]), raw, ctx.cat) if d["part"] == "prop" else str(raw)
