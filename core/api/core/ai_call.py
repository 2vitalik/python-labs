"""One counted call to the model (T475): asked, timed, priced and kept as a row of `ai_calls` whether it answered or not;
the ceiling's steps it crossed are alerted. The game's drafts keep their calls themselves (app/api/ai/call.py)."""
import time

from core import ai_client, ai_cost, ai_spend
from core.models.ai_call import AiCall


async def ask(kind: str, by: str, model: str, system: str, message: str, schema: dict | None = None, effort: str = "",
              text: str = "") -> tuple[dict | None, AiCall, float]:
    """(the answer or None, the call's row — its `error` is the line for the person, the month's spending with it).
    `text` — the request in words, kept for the teacher's eyes."""
    before, start, answer, error, reason = await ai_spend.spent(), time.monotonic(), None, "", ""
    try:
        answer, usage = await ai_client.ask(model, system, message, schema, effort)
    except ai_client.AskError as e:
        usage, error, reason = e.usage, e.message, e.reason
    call = await AiCall(kind=kind, by=by, model=usage.get("model") or model, usage=usage, cost=ai_cost.of(usage, model),
                        seconds=round(time.monotonic() - start, 1), error=error, reason=reason, text=text).insert()
    await ai_spend.steps(ai_spend.crossed(before, before + call.cost), before + call.cost)
    return answer, call, before + call.cost
