"""What a removal (T400) takes with it, exactly as the manual delete does (my_parts.drop_part, my_rules.drop_rule): the rules
that name the part, the claims on it and on those rules, the screenshots and proof shots, a window's menu items left leading
nowhere. The red card lists the rules and the claims — an auto one only when the teacher accepted it — and counts them all;
the click removes only when that is still what goes."""
from ai.context import Ctx
from ai.op_read import DRIFT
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
    lost = {"rules": len(rules), "claims": len(told), "accepted": sum(c.status == "accepted" for c in told),
            "shots": shots + sum(len(c.shots) for c in claims), "items": items}
    return gone, {k: v for k, v in lost.items() if v}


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
