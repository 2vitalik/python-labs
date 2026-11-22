"""What a removal (T400) takes with it, exactly as the manual delete does (my_parts.drop_part, my_rules.drop_rule): the rules
that name the part, the claims on it and on those rules, the screenshots and proof shots, a window's menu items left leading
nowhere. The red card lists the rules and the claims — an auto one only when the teacher accepted it — and counts them all;
the click removes only when that is still what goes. A change that is no removal may take an auto-claim along too (auto)."""
from ai.context import Ctx
from ai.op_read import DRIFT
from auto_claims import wanted
from models.game import Claim, Game
from routes.my_parts import drop_part
from routes.my_rules import drop_rule


def card(ctx: Ctx, c: Claim) -> dict:
    t = ctx.cards.get(c.task)
    return {"ref": f"c-{c.id}", "text": f"картка «{t.title if t else c.task}»", "accepted": c.status == "accepted"}


def of(ctx: Ctx, what: str, ref: str) -> tuple[list[dict], dict]:
    """(gone — the rules and the claims in words, lost — the counts; {} when nothing) of a part or a rule removed."""
    if what == "rule":
        rules, shots, items = [], 0, 0
        claims = [c for c in ctx.claims if c.rule == ref]
    else:
        rules = [rid for rid, r in ctx.laws.items() if r.uses(ref)]
        claims = [c for c in ctx.claims if c.part == ref or (c.rule and c.rule in rules)]
        shots = len(ctx.docs[ref].screenshots)
        items = sum(it.get("window") == ref for p in ctx.docs.values() if p.kind == "menu" for it in p.items)
    told = [c for c in claims if not c.auto or c.status == "accepted"]
    gone = [{"ref": f"r-{rid}", "text": f"{ctx.label(rid)}: {ctx.said(rid)}"} for rid in rules] + [card(ctx, c) for c in told]
    if what != "rule":  # the menu items that lead to this window stay, leading nowhere: named, so the student can check
        gone += [{"ref": f"p-{p.window}", "text": f"пункт «{it.get('title') or 'без назви'}» у «{ctx.title(p.window)}» — лишиться без цілі"}
                 for p in ctx.docs.values() if p.kind == "menu" for it in p.items if it.get("window") == ref]
    lost = {"rules": len(rules), "claims": len(told), "accepted": sum(c.status == "accepted" for c in told),
            "shots": shots + sum(len(c.shots) for c in claims), "items": items}
    return gone, {k: v for k, v in lost.items() if v}


def auto(ctx: Ctx, d: dict, new) -> tuple[list[dict], dict]:
    """A stat removed or a field's option swapped takes its auto-claim along (auto_claims.sync): the card names the ones the
    teacher accepted — a coin lost — and counts the proof shots that go."""
    doc = ctx.docs[d["ref"]]
    if d["part"] == "stat" and new is None:
        after = doc.model_copy(update={"stats": [s for s in doc.stats if s["key"] != d["key"]]})
    elif d["part"] == "prop":
        after = doc.model_copy(update={"props": doc.props | {d["key"]: new}})
    else:
        return [], {}
    left = set(wanted([doc], ctx.cat)) - set(wanted([after], ctx.cat))
    going = [c for c in ctx.claims if c.auto and (c.task, c.part) in left]
    told = [c for c in going if c.status == "accepted"]
    lost = {"claims": len(told), "accepted": len(told), "shots": sum(len(c.shots) for c in going)}
    return [card(ctx, c) for c in told], {k: v for k, v in lost.items() if v}


def what_goes(gone: list[dict], lost: dict) -> tuple:
    """A card by what it takes, not by its words: a rule's label shifts when an earlier rule goes."""
    return [(g["ref"], g.get("accepted")) for g in gone], lost


async def drop(ctx: Ctx, it: dict, game: Game, actor: str) -> str:
    """The click (op_run.step): "" — removed; DRIFT — something else would go now, the card shows it."""
    d = it["data"]
    gone, lost = of(ctx, d["what"], d["ref"])
    was, before = ctx.said(d["ref"]) if d["what"] == "rule" else "", (what_goes(d["gone"], d["lost"]), d["was"])
    d.update(gone=gone, lost=lost, was=was)
    if (what_goes(gone, lost), was) != before:
        return DRIFT
    await (drop_rule(ctx.laws[d["ref"]], actor) if d["what"] == "rule" else drop_part(game, ctx.docs[d["ref"]], actor))
    it.update(state="added", made="")
    return ""
