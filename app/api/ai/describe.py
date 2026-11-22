"""A request of «Описати словами» (T291 §14, T392): the text → proposals at once (describe), or in two steps — the text → an
outline with questions (outline), the outline the student approved → proposals (cards). One draft in the base, one row in
the game's history, alerts. A draft whose first call failed keeps the error and its price and is not counted in the limits;
a failed step 2 leaves the outline to be tried again. The proposals' schema is too big for the API's grammar: their answer
is fitted to it here (strict=False), the outline's is held by the API."""
from fastapi import BackgroundTasks, HTTPException

import options
from ai import call, context, counts, limits, normalize, prompt, schema, source
from ai import outline as step1
from core.config import settings
from core.models.history import Change
from core.models.user import User
from models.draft import SKIPS, Draft
from models.game import Game


async def failed(draft: Draft, user: User, before: float) -> None:
    draft.error = draft.calls[-1]["error"]
    await draft.insert()
    await call.tell(user, draft, before)
    raise HTTPException(502, draft.error)


async def born(draft: Draft, game: Game, user: User, before: float, tasks: BackgroundTasks) -> dict:
    await draft.insert()
    # not record_new: the history shows the text, the outline or the proposals are the draft's (game_log_text.title)
    await Change(coll=Draft.Settings.name, doc_id=draft.id, actor=user.email,
                 changes={"game": {"old": None, "new": game.id}, "text": {"old": None, "new": draft.text}}).insert()
    await call.tell(user, draft, before, tasks)
    return draft.api()


def things(ctx: context.Ctx) -> int:
    """The game's parts and rules: the model reads them all, the time grows with them (ai/eta.py)."""
    return len(ctx.docs) + len(ctx.laws)


async def describe(game: Game, user: User, text: str, tasks: BackgroundTasks) -> dict:
    src, ctx = await source.load(), await context.of_game(game, options.is_admin(user))
    before, draft = await counts.spent(), Draft(game=game.id, owner=user.email, text=text, model=settings.ai_model)
    answer = await call.ask(draft, "cards", prompt.stable(src), prompt.message(await context.have(game, ctx), text), schema.build(src),
                            strict=False, size=len(text), things=things(ctx))
    if answer is None:
        await failed(draft, user, before)
    draft.items = normalize.items(answer, ctx, text)
    return await born(draft, game, user, before, tasks)


async def outline(game: Game, user: User, text: str, tasks: BackgroundTasks) -> dict:
    ctx = await context.of_game(game, options.is_admin(user))
    have, before = await context.have(game, ctx), await counts.spent()
    draft = Draft(game=game.id, owner=user.email, text=text, model=settings.ai_model, mode="outline", stage="outline")
    answer = await call.ask(draft, "outline", step1.system(), prompt.message(have, text), step1.SCHEMA,
                            size=len(text), things=things(ctx))
    if answer is None:
        await failed(draft, user, before)
    draft.outline, draft.questions, draft.skipped = step1.tidy(answer, text, have)
    return await born(draft, game, user, before, tasks)


async def cards(draft: Draft, game: Game, user: User, text: str, answers: dict[str, str], tasks: BackgroundTasks,
                skips: dict[str, str] | None = None) -> dict:
    """`text` — the outline as the student left it ("" — as the model wrote it); `answers` — question key → answer;
    `skips` — question key → skip · later · odd; an answer given wins over it."""
    if draft.stage != "outline":
        raise HTTPException(409, "Цей конспект закрито" if draft.stage == "dropped" else "Картки з цього конспекту вже зроблено")
    skips = {k: s for k, s in (skips or {}).items() if s in SKIPS}
    approved = step1.approved(draft, text or draft.outline, answers, skips)
    await limits.check_cards(user, approved)
    for q in draft.questions:
        q["answer"] = str(answers.get(q["key"]) or "").strip()[:step1.ANSWER]
        q["skip"] = "" if q["answer"] else skips.get(q["key"], "")
    src, ctx = await source.load(), await context.of_game(game, options.is_admin(user))
    before = await counts.spent()
    answer = await call.ask(draft, "cards", prompt.stable(src), prompt.message(await context.have(game, ctx), approved, "outline"),
                            schema.build(src), strict=False, size=len(approved), things=things(ctx))
    if answer is None:  # not draft.error: the request is counted already, the outline waits to be tried again
        await draft.save()
        await call.tell(user, draft, before)
        raise HTTPException(502, draft.calls[-1]["error"])
    draft.items, draft.approved, draft.stage = normalize.items(answer, ctx, approved), approved, "done"
    await draft.save()
    await call.tell(user, draft, before, tasks)
    return draft.api()
