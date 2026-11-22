"""What a proposal adds to a thing the game already has (T392): only what the thing lacks, and where the game says otherwise
— in words, for the student to change by hand. A double is what the forms call one (parts_clean): a stat by key or label,
a state or a menu item by its words. Both the proposal (normalize) and the click (extend) ask here, so a second click adds nothing."""
from models.vocab import FIELD


def norm(s) -> str:
    return " ".join(str(s or "").split())


def label(spec: dict) -> str:
    """A field property's name: «Керування»; the long label of a bool stops at its colon."""
    return spec["label"].split(":")[0]


def shown(spec: dict, v, cat: dict) -> str:
    """A property's value as the form shows it: an option by its card's title."""
    if isinstance(v, list):
        return ", ".join(shown(spec, x, cat) for x in v)
    if spec["type"] == "bool":
        return "так" if v else "ні"
    card = cat["fieldopt"].get(f"{spec['key']}:{v}") if spec["type"] == "choice" else None
    return card.title.lower() if card else str(v)


def stats(have: list[dict], new: list[dict], cat: dict) -> tuple[list, list]:
    """The stats `have` lacks; one it has with another value — a line of «у грі інакше»."""
    names = {n.lower(): s for s in have for n in (s["key"], s.get("label") or s["key"])}
    add, differs = [], []
    for s in new:
        card = cat["stat"].get(s["key"])
        old = names.get(s["key"].lower()) or names.get((card.title if card else s["key"]).lower())
        if not old:
            add.append(s)
        elif norm(old["value"]) != norm(s["value"]):
            differs.append(f"{old.get('label') or old['key']}: у грі {old['value']}, тут {s['value']}")
    return add, differs


def states(have: list[str], new: list[str]) -> list[str]:
    add, taken = [], {norm(s).lower() for s in have}
    for s in map(norm, new):
        if s and s.lower() not in taken:
            add.append(s)
            taken.add(s.lower())
    return add


def listed(v) -> list:
    return v if isinstance(v, list) else [v] if v else []


def props(have: dict, new: dict, cat: dict) -> tuple[dict, list]:
    """The field's properties: an unset one is added, a list gains its new values, one set otherwise is a line."""
    add, differs = {}, []
    for spec in FIELD:
        k, v, old = spec["key"], new.get(spec["key"]), have.get(spec["key"])
        if v in (None, "", [], False):
            continue
        if spec.get("multi"):
            if more := [x for x in listed(v) if x not in listed(old)]:
                add[k] = more
        elif old in (None, "", [], False):
            add[k] = v
        elif old != v:
            differs.append(f"{label(spec)}: у грі {shown(spec, old, cat)}, тут {shown(spec, v, cat)}")
    return add, differs


def merged(have: dict, add: dict) -> dict:
    """The field's properties with what props() found new: a list gains its values, nothing set is touched."""
    multi = {f["key"] for f in FIELD if f.get("multi")}
    return have | {k: listed(have.get(k)) + v if k in multi else v for k, v in add.items()}


def items(have: list[dict], rows: list[dict], title_of) -> tuple[list, list]:
    """A menu's new items by title; `title_of` — a window id → its title. One with the same title leading elsewhere is a line."""
    old = {norm(it.get("title")).lower(): title_of(it.get("window") or "") for it in have if norm(it.get("title"))}
    add, differs = [], []
    for r in rows:
        k = r["title"].lower()
        if k not in old:
            add.append(r)
            old[k] = r.get("window", "")
        elif r.get("window") and r["window"].lower() != old[k].lower():
            was = f"у грі веде на «{old[k]}»" if old[k] else "у грі нікуди не веде"
            differs.append(f"пункт «{r['title']}»: {was}, тут — на «{r['window']}»")
    return add, differs
