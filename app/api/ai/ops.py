"""The answer's `changes` (T400) → operations the student confirms one by one (contract 2): a value set, a name changed, a
bit or a whole thing removed — each checked as the forms check it, its card made by op_plan.py. Off the list, naming nothing
the game has, or a value the form would not let through — «зроби сам» with the reason. A rule's removal that the removal of a
thing it names takes anyway is left out: that card lists it. A rule replaced comes with the rules (op_rule.py)."""
from ai.context import Ctx
from ai.op_plan import plan
from ai.op_read import Off
from ai.out import Out, quote, text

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


def target(ctx: Ctx, what: str, name: str) -> tuple | None:
    """(id, title) of the thing the change is about."""
    if what == "field":
        return (ctx.field, "Поле") if ctx.field else None
    if what == "rule":
        return (rid, ctx.label(rid)) if (rid := ctx.rule(name)) else None
    return ctx.part(what, name)


def op(out: Out, x: dict, seen: set, proposed: dict[str, str]) -> None:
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
        item = plan(ctx, d, value, proposed)
    except Off as e:  # never a rule's: its removal always is
        head, where = ("Поле", "на картці поля") if what == "field" else (f"{KIND[what]} «{title}»", f"на картці «{title}»")
        return out.unknown(q, f"{head}: {e} {where}", kind="change")
    if (sig := (ref, act, part, d["key"].lower())) not in seen:
        seen.add(sig)
        out.add("op", d, q, made=f"{'r' if what == 'rule' else 'p'}-{ref}", **item)


def ops(out: Out, changes: list[dict]) -> None:
    ctx = out.ctx
    removed = {have[0] for x in changes if text(x, "act") == "remove" and not text(x, "part") and text(x, "what") in ("entity", "window")
               and (have := target(ctx, text(x, "what"), text(x, "name")))}
    seen = {(rid, "remove", "", "") for rid, r in ctx.laws.items() if removed & r.refs()}  # as if already made: the cascade takes them
    proposed = {t: out.names[(k, t)][1] for k, t in out.keys if k == "window"}
    for x in changes:
        op(out, x, seen, proposed)
