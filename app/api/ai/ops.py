"""The answer's `changes` (T400) → operations the student confirms one by one (contract 2): a value set, a name changed, a
bit or a whole thing removed — each checked as the forms check it, «було → стало» in the page's words and, for a removal,
what goes with it. Off the list, naming nothing the game has, or a value the form would not let through — «зроби сам» with
the reason. A rule replaced comes with the rules (op_rule.py)."""
from ai import op_gone, op_read
from ai.context import Ctx
from ai.op_read import GONE, SO, Off
from ai.op_write import parse
from ai.out import Out, quote, text
from routes.my_states import patches

ALLOWED = {  # (act, part) of each `what`
    "entity": {("remove", ""), ("rename", ""), ("set", "stat"), ("remove", "stat"), ("rename", "state"), ("remove", "state"),
               ("set", "description")},
    "window": {("remove", ""), ("rename", ""), ("remove", "item"), ("rename", "item"), ("set", "item"), ("set", "description")},
    "level": {("remove", ""), ("rename", ""), ("set", "description")},
    "rule": {("remove", "")},
    "field": {("set", "prop")},
}
KIND = {"entity": "Сутність", "window": "Вікно", "level": "Рівень"}
NONE = {"entity": "сутності «{}» у грі нема", "window": "вікна «{}» у грі нема", "level": "рівня «{}» у грі нема",
        "rule": "правила «{}» у грі нема", "field": "поля в грі ще нема"}
MISS = {"stat": "параметра «{}» у неї нема — це доповнення: додай його сам", "state": "стану «{}» у неї нема — зміни сам",
        "item": "пункту «{}» у меню нема — зміни сам", "prop": "«{}» у полі ще не задано — це доповнення: задай сам"}


def target(ctx: Ctx, what: str, name: str) -> tuple | None:
    """(id, title) of the thing the change is about."""
    if what == "field":
        return (ctx.field, "Поле") if ctx.field else None
    if what == "rule":
        return (rid, ctx.label(rid)) if (rid := ctx.rule(name)) else None
    return ctx.part(what, name)


def plan(ctx: Ctx, d: dict, value: str) -> tuple[str, str, dict]:
    """The card's words filled in; (state, hint, raw — the values as the game stores them, for the click and the undo)."""
    if d["act"] == "remove" and not d["part"]:
        d["gone"], d["lost"] = op_gone.of(ctx, d["what"], d["ref"])
        d["was"] = ctx.said(d["ref"]) if d["what"] == "rule" else ""
        return "open", "", {}
    op_read.resolve(ctx, d)
    if (cur := op_read.read(ctx, d)) is None:
        if d["act"] == "remove":
            return "exists", GONE, {}
        if d["act"] == "rename" and op_read.read(ctx, d, value) is not None:
            d["was"], d["now"] = d["key"], value
            return "exists", SO, {}
        raise Off(MISS[d["part"]].format(d["label"] if d["part"] == "prop" else d["key"]))
    new = parse(ctx, d, value, cur)
    d["was"], d["now"] = op_read.shown(ctx, d, cur), op_read.shown(ctx, d, new)
    raw = {"was": cur, "now": new, "value": value}
    if new is not None and op_read.alike(cur, new):
        return "exists", SO, raw
    named = patches(ctx.docs[d["ref"]], list(ctx.docs.values()), list(ctx.laws.values()), cur, new) if d["part"] == "state" and new else []
    return "open", f"слово зміниться і в правилах: {len(named)}" if named else "", raw


def op(out: Out, x: dict, seen: set) -> None:
    ctx, q = out.ctx, quote(x)
    what, name, act, part, key, value = (text(x, k) for k in ("what", "name", "act", "part", "key", "value"))
    if (act, part) not in ALLOWED.get(what, ()):
        return out.unknown(q, f"«{name or 'Поле'}»: такої зміни помічник не робить — зміни сам на сторінці гри", kind="change")
    if not (have := target(ctx, what, name)):
        why = NONE[what].format(name)
        return out.unknown(q, f"{why[0].upper()}{why[1:]} — перевір назву; зміни сам на сторінці гри", kind="change")
    ref, title = have
    d = {"act": act, "what": what, "ref": ref, "title": title, "part": part, "key": key, "label": "", "was": "", "now": "",
         "gone": [], "lost": {}, "back": False}
    try:
        state, hint, raw = plan(ctx, d, value)
    except Off as e:  # never a rule's: its removal always is
        head, where = ("Поле", "на картці поля") if what == "field" else (f"{KIND[what]} «{title}»", f"на картці «{title}»")
        return out.unknown(q, f"{head}: {e} {where}", kind="change")
    if (sig := (ref, act, part, d["key"].lower())) not in seen:
        seen.add(sig)
        out.add("op", d, q, hint, state=state, made=f"{'r' if what == 'rule' else 'p'}-{ref}", raw=raw)


def ops(out: Out, changes: list[dict]) -> None:
    seen = set()
    for x in changes:
        op(out, x, seen)
