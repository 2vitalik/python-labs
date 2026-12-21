"""One call to the model as a row of its draft (T392): `calls` keeps each — its step, price, error, how much of the answer
was fitted to the shape, how long it took for how long a text and how big a game (T400, ai/eta.py) — the draft's usage and
cost are their sum, and every call is alerted with the budget's steps it crossed."""
import logging
import time

from fastapi import BackgroundTasks

from ai import counts, schema
from bot import ai_alerts
from core import ai_client as client
from core import ai_cost as cost
from core.config import settings
from core.models.user import User
from models.draft import Draft

logger = logging.getLogger(__name__)


def summed(calls: list[dict]) -> tuple[dict, float]:
    """(usage — the tokens summed, the model of the last one that answered; cost)."""
    usage = {}
    for c in calls:
        u = c["usage"]
        usage |= {"model": u["model"]} if u.get("model") else {}
        usage |= {k: usage.get(k, 0) + (u.get(k) or 0) for k in client.TOKENS if u}
    return usage, round(sum(c["cost"] for c in calls), 6)


async def ask(draft: Draft, step: str, system: str, message: str, shape: dict, strict: bool = True, size: int = 0,
              things: int = 0) -> dict | None:
    """The answer, or None — the call failed, its student's line is the call's `error`; paid or not, it is counted.
    `strict` — the API's grammar holds the answer to `shape`; else it is fitted here, and the repairs show a drifting model.
    `size` — the characters of the student's part of `message`, `things` — the game's parts and rules in it: what the call's
    seconds are set against."""
    model, answer, error, reason, repaired, start = settings.ai_model, None, "", "", [], time.monotonic()
    try:
        answer, usage = await client.ask(model, system, message, shape if strict else None)
    except client.AskError as e:
        usage, error, reason = e.usage, e.message, e.reason
    seconds = round(time.monotonic() - start, 1)
    if answer is not None and not strict:
        answer, repaired = schema.fit(answer, shape)
        if repaired:
            logger.warning("ai %s: виправлено за формою %d: %s", step, len(repaired), "; ".join(repaired[:5]))
    draft.calls.append({"step": step, "model": model, "usage": usage, "cost": cost.of(usage, model), "error": error,
                        "seconds": seconds, "size": size, "things": things} | ({"reason": reason} if reason else {}) | ({"repaired": len(repaired)} if repaired else {}))
    draft.usage, draft.cost = summed(draft.calls)
    return answer


async def tell(user: User, draft: Draft, before: float, tasks: BackgroundTasks | None = None) -> None:
    """The last call's alerts; `before` — the month's spending without it. No `tasks` — at once: the response is an error,
    background tasks would never run."""
    after = before + draft.calls[-1]["cost"]
    if tasks:
        tasks.add_task(ai_alerts.asked, user, draft, after)
        tasks.add_task(ai_alerts.steps, counts.crossed(before, after), after)
    else:
        await ai_alerts.asked(user, draft, after)
        await ai_alerts.steps(counts.crossed(before, after), after)
