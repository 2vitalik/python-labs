"""The click on an operation (T400) — alone, never in «Додати все» — and its undo. The target is read from the base again:
gone — «у грі цього вже нема»; already so — «у грі вже так»; changed since the card was made — nothing written, the card is
brought up to the game, so it always shows what the click does. Written through the forms' own paths: the history, the
delete's cascade, the state's rename with its rules, the auto-claims. A value, a name, a replaced rule may be brought back."""
from fastapi import HTTPException

import auto_claims
import options
from ai import context, op_gone, op_names, op_read, op_rule, op_write
from ai.op_read import DRIFT, GONE, LATE, SO, Off
from core.models.user import User
from models.draft import Draft
from models.game import Game


def renames(d: dict) -> bool:
    """A state or a menu item renamed: found by its word, which the rename changes."""
    return d["act"] == "rename" and d["part"] in ("state", "item")


async def step(ctx: context.Ctx, it: dict, game: Game, actor: str) -> str:
    """"" — written, or found so; else why not, the card brought up to the game."""
    d, raw = it["data"], it["raw"]
    if d["act"] == "replace":
        why = await op_rule.run(ctx, it, game, actor)
        await auto_claims.sync(game, actor)  # the rule's own coin follows its sentence (described.py)
        return why
    if d["ref"] not in (ctx.laws if d["what"] == "rule" else ctx.docs):
        it.update(state="exists", hint=GONE, made="")
        return ""
    if d["act"] == "remove" and not d["part"]:
        return await op_gone.drop(ctx, it, game, actor)
    if (cur := op_read.read(ctx, d)) is None:
        it.update(state="exists", hint=SO if renames(d) and op_read.read(ctx, d, raw["now"]) is not None else GONE)
        return ""
    try:
        new = op_write.parse(ctx, d, raw["value"], cur)
    except Off as e:  # a menu item's only need: the window proposed with it
        return f"спершу додай: вікно «{raw['value']}»" if it["needs"] else str(e)
    if new is not None and op_read.alike(cur, new):
        it.update(state="exists", hint=SO)
        return ""
    gone, lost = op_gone.auto(ctx, d, new)
    before = op_gone.what_goes(d["gone"], d["lost"])
    d.update(gone=gone, lost=lost)
    if cur != raw["was"] or op_gone.what_goes(gone, lost) != before:
        d["was"], raw["was"] = op_read.shown(ctx, d, cur), cur
        return DRIFT
    await op_write.write(game, ctx, d, cur, new, actor)
    await auto_claims.sync(game, actor)
    raw["now"], d["back"] = new, new is not None
    it.update(state="added", made=it["made"] if new is not None else "")
    return ""


async def run(draft: Draft, game: Game, user: User, it: dict) -> dict:
    """`it` — the one operation clicked; one not open stays as it is."""
    why, opened = "", it["state"] == "open"
    if opened:
        ctx = await context.of_game(game, options.is_admin(user))
        op_names.follow(draft.items, list(ctx.docs.values()), [it])
        try:
            why = await step(ctx, it, game, user.email)
        except HTTPException as e:
            why = e.detail
        await draft.save()
    return {"draft": draft.api(), "added": {"ops": 1} if opened and it["state"] == "added" else {},
            "skipped": [f"«{it['data']['title']}»: {why}"] if why else []}


async def undo(draft: Draft, game: Game, user: User, keys: list[str]) -> dict:
    it = next((x for x in draft.items if [x["key"]] == keys), None)
    if not it or it["group"] != "op" or it["state"] != "added" or not it["data"]["back"]:
        raise HTTPException(409, "Цю зміну не повернути")
    ctx, d, raw = await context.of_game(game, options.is_admin(user)), it["data"], it["raw"]
    if d["act"] == "replace":
        await op_rule.back(ctx, it, user.email)
    else:
        cur = op_read.read(ctx, d, raw["now"] if renames(d) else "") if d["ref"] in ctx.docs else None
        if cur is None or cur != raw["now"]:
            raise HTTPException(409, LATE)
        try:
            await op_write.write(game, ctx, d, cur, raw["was"], user.email)
        except HTTPException as e:
            raise HTTPException(409, e.detail)
    await auto_claims.sync(game, user.email)
    it["state"], d["back"] = "open", False
    await draft.save()
    return draft.api()
