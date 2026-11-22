"""An operation's card (T400, ops.py): «було → стало» in the page's words, its state — open, or «уже так» / «уже нема» — what
goes with it (a removal's cascade; an accepted auto-claim a stat or an option takes along), a hint about the rules that name a
state, and the values as the game stores them (raw) for the click and the undo. Off — «зроби сам»."""
from ai import op_gone, op_read
from ai.context import Ctx
from ai.op_read import GONE, SO, Off
from ai.op_write import parse
from routes.my_states import patches

MISS = {"stat": "параметра «{}» у неї нема — це доповнення: додай його сам", "state": "стану «{}» у неї нема — зміни сам",
        "item": "пункту «{}» у меню нема — зміни сам", "prop": "«{}» у полі ще не задано — це доповнення: задай сам"}


def hint(ctx: Ctx, d: dict, cur: str, new: str | None) -> str:
    """The rules that name a state: its new word follows into them; a removed one they keep naming."""
    if d["part"] != "state" or not (n := len(patches(ctx.docs[d["ref"]], list(ctx.docs.values()), list(ctx.laws.values()), cur, new or ""))):
        return ""
    return f"слово зміниться і в правилах: {n}" if new else f"цей стан називають правила: {n} — вони лишаться, перевір їх"


def plan(ctx: Ctx, d: dict, value: str, proposed: dict[str, str]) -> dict:
    """`d` filled in; the item's state, hint, raw and needs. `proposed` — this answer's new windows, title.lower() → title:
    a menu item may lead to one, the window to be added first."""
    if d["act"] == "remove" and not d["part"]:
        d["gone"], d["lost"] = op_gone.of(ctx, d["what"], d["ref"])
        d["was"], d["key"] = ctx.said(d["ref"]) if d["what"] == "rule" else "", ""
        return {"raw": {}}
    op_read.resolve(ctx, d)
    if (cur := op_read.read(ctx, d)) is None:
        if d["act"] == "remove":
            return {"state": "exists", "hint": GONE, "raw": {}}
        if d["act"] == "rename" and op_read.read(ctx, d, value) is not None:
            d["was"], d["now"] = d["key"], value
            return {"state": "exists", "hint": SO, "raw": {}}
        raise Off(MISS[d["part"]].format(d["label"] if d["part"] == "prop" else d["key"]))
    if d["part"] == "item" and d["act"] == "set" and not ctx.part("window", value) and (t := proposed.get(value.lower())):
        d["was"], d["now"] = op_read.shown(ctx, d, cur), f"веде на «{t}»"
        return {"raw": {"was": cur, "now": None, "value": t}, "needs": [("window", t.lower())]}
    new = parse(ctx, d, value, cur)
    d["was"], d["now"] = op_read.shown(ctx, d, cur), op_read.shown(ctx, d, new)
    raw = {"was": cur, "now": new, "value": value}
    if new is not None and op_read.alike(cur, new):
        return {"state": "exists", "hint": SO, "raw": raw}
    d["gone"], d["lost"] = op_gone.auto(ctx, d, new)
    return {"hint": hint(ctx, d, cur, new), "raw": raw}
