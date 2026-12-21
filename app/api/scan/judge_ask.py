"""One student's request to the judge (T401): the code on HEAD → the model → verdicts with the lines that exist."""
import time
from pathlib import Path

from core import ai_client as client
from core import ai_cost as cost
from scan.judge_code import MAX, code
from scan.judge_prompt import asked, check, message, schema, system


async def judge(s: dict, home: Path, model: str) -> dict:
    """{verdicts, fake, usage, cost, seconds} — or {error} with what was paid."""
    doubt, blind = asked(s)
    files, rest = code(home, s["head"]["sha"], doubt)
    text = message(s, files, rest)
    if len(text) > MAX or not any(name.endswith(".py") for name in files):
        why = f"код завеликий ({len(text)} знаків)" if len(text) > MAX else "у репозиторії нема коду Python"
        return {"error": why, "usage": {}, "cost": 0, "seconds": 0}
    start = time.monotonic()
    try:
        answer, usage = await client.ask(model, system(), text, schema())
        out = dict(zip(("verdicts", "fake"), check(answer, files, {f["task"] for f in doubt} | set(blind)), strict=True))
    except client.AskError as e:
        usage, out = e.usage, {"error": f"{e.message} · {e.reason}"}
    return out | {"usage": usage, "cost": cost.of(usage, model), "seconds": round(time.monotonic() - start, 1)}


def key(s: dict) -> dict:
    """What a stored verdict was asked about: the same HEAD, engine and cards — no new request."""
    doubt, blind = asked(s)
    return {"head": s["head"]["sha"], "engine": s.get("engine", ""), "cards": sorted({f["task"] for f in doubt} | set(blind))}
