"""A thing renamed in the same answer (T400): the model may still call it by its new title — a rule, a proposal about it, a
menu item, another change. While the answer is read the new title stands for the part being renamed (alias); at a click,
either title of this draft's rename is the part's title in the game now, whichever of the two was clicked first (follow)."""
import dataclasses

from ai.context import Ctx
from ai.out import text
from models.game import Part
from models.vocab import CONDITIONS, EFFECTS, SIDES, TRIGGERS


def alias(ctx: Ctx, changes: list[dict]) -> Ctx:
    """The context where a whole rename's new title also finds its entity or window; a title the game has stays its own."""
    more = {}
    for x in changes:
        what, value = text(x, "what"), text(x, "value")
        whole = what in ("entity", "window") and text(x, "act") == "rename" and not text(x, "part") and value
        if whole and (have := ctx.part(what, text(x, "name"))) and (what, value.lower()) not in ctx.parts:
            more.setdefault((what, value.lower()), have)
    return dataclasses.replace(ctx, parts=ctx.parts | more) if more else ctx


def titles(draft: list[dict], parts: list[Part]) -> dict:
    """(kind, either title of a rename in this draft) → the part's title now."""
    now = {str(p.id): p.title for p in parts}
    return {(d["what"], t.lower()): now[d["ref"]] for it in draft if it["group"] == "op" and (d := it["data"])["act"] == "rename"
            and not d["part"] and d["ref"] in now for t in (d["was"], d["now"]) if t}


def follow(draft: list[dict], parts: list[Part], items: list[dict]) -> None:
    """The titles `items` name, in place, as the game has them now: their titles, menu items, a rule's arguments."""
    if not (names := titles(draft, parts)):
        return

    def to(kind: str, v):
        return names.get((kind, v.lower()), v) if isinstance(v, str) and v not in SIDES else v

    def clause(dic: dict, c: dict) -> dict:
        kinds = {a["name"]: a["type"] for a in (dic.get(c.get("kind")) or {"args": []})["args"] if a["type"] in ("entity", "window")}
        return {k: to(kinds[k], v) if k in kinds else v for k, v in c.items()}
    for it in items:
        g, d = it["group"], it["data"]
        if g in ("entity", "window"):
            d["title"] = to(g, d["title"])
            if d.get("items"):
                d["items"] = [r | {"window": to("window", r["window"])} if r.get("window") else r for r in d["items"]]
        if rule := d if g == "rule" else d.get("rule") if g == "op" else None:
            rule["when"], rule["then"] = clause(TRIGGERS, rule["when"]), [clause(EFFECTS, e) for e in rule["then"]]
            if rule.get("cond"):
                rule["cond"] = [clause(CONDITIONS, c) for c in rule["cond"]]
        if g == "op" and d["part"] == "item" and d["act"] == "set":
            it["raw"]["value"] = to("window", it["raw"]["value"])
