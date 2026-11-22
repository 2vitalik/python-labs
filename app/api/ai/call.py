"""One call to the model as a row of its draft (T392): `calls` keeps each — its step, price and error — the draft's usage
and cost are their sum, and every call is alerted with the budget's steps it crossed."""
from fastapi import BackgroundTasks

from ai import client, cost, counts
from bot import ai_alerts
from core.config import settings
from core.models.user import User
from models.draft import Draft


def summed(calls: list[dict]) -> tuple[dict, float]:
    """(usage — the tokens summed, the model of the last one that answered; cost)."""
    usage = {}
    for c in calls:
        u = c["usage"]
        usage |= {"model": u["model"]} if u.get("model") else {}
        usage |= {k: usage.get(k, 0) + (u.get(k) or 0) for k in client.TOKENS if u}
    return usage, round(sum(c["cost"] for c in calls), 6)


async def ask(draft: Draft, step: str, system: str, message: str, schema: dict) -> dict | None:
    """The answer, or None — the call failed, its student's line is the call's `error`; paid or not, it is counted."""
    model, answer, error, reason = settings.ai_model, None, "", ""
    try:
        answer, usage = await client.ask(model, system, message, schema)
    except client.AskError as e:
        usage, error, reason = e.usage, e.message, e.reason
    draft.calls.append({"step": step, "model": model, "usage": usage, "cost": cost.of(usage, model), "error": error}
                       | ({"reason": reason} if reason else {}))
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
