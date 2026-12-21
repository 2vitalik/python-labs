"""Step 1 on the real model, outside the site (T392): each in-<name>.txt of a folder — with have-<name>.json, what the game
has already (context.have()'s look), absent — an empty game — goes through the production pieces; the answer, what the
server kept and dropped with why, the tokens, the seconds and the price → real-<name>.json. --cards: step 2 too, on the
outline as the model wrote it, without answers, without the grammar as on the site → real-cards-<name>.json: the answer,
it fitted to the schema, what was repaired, what is still off (a word off the list). Costs money: the key must be set.
Run from app/api (--cards — on a base with the catalog): uv run python -m ai.pilot <folder> [--cards]"""
import asyncio
import json
import sys
import time
from pathlib import Path

from ai import outline, prompt, schema, source
from core import ai_client as client
from core import ai_cost as cost
from core.config import settings
from db import init_db


def write(path: Path, x: dict) -> None:
    path.write_text(json.dumps(x, ensure_ascii=False, indent=1) + "\n")


async def ask(system: str, message: str, shape: dict | None) -> tuple[dict, dict]:
    """(the answer or {}, {usage, cost, seconds} — and error, reason when it failed)."""
    start = time.monotonic()
    try:
        answer, usage = await client.ask(settings.ai_model, system, message, shape)
        out = {}
    except client.AskError as e:
        answer, usage, out = {}, e.usage, {"error": e.message, "reason": e.reason}
    return answer, out | {"usage": usage, "cost": cost.of(usage, settings.ai_model), "seconds": round(time.monotonic() - start, 1)}


async def one(folder: Path, name: str, src) -> float:
    text = (folder / f"in-{name}.txt").read_text().strip()
    have = json.loads(h.read_text()) if (h := folder / f"have-{name}.json").exists() else prompt.EMPTY
    raw, paid = await ask(outline.system(), prompt.message(have, text), outline.SCHEMA)
    md, questions, skipped = outline.tidy(raw, text, have)
    write(folder / f"real-{name}.json", {"raw": raw, "outline": md, "questions": questions, "skipped": skipped,
                                         "dropped": outline.sift(raw, text, have)[1]} | paid)
    total, line = paid["cost"], f"{name}: конспект ${paid['cost']:.4f} {paid['seconds']} с" + (f" ⚠️ {paid['error']}" if "error" in paid else "")
    if src and md:
        shape = schema.build(src)
        raw, more = await ask(prompt.stable(src), prompt.message(have, outline.approved(None, md, {}), "outline"), None)
        fitted, repaired = schema.fit(raw, shape) if raw else ({}, [])
        write(folder / f"real-cards-{name}.json", {"raw": raw, "fitted": fitted, "repaired": repaired,
                                                   "mismatch": schema.mismatch(fitted, shape) if raw else []} | more)
        total += more["cost"]
        line += f" · картки ${more['cost']:.4f} {more['seconds']} с, виправлено {len(repaired)}" + (f" ⚠️ {more['error']}" if "error" in more else "")
    print(line)
    return total


async def main(folder: Path, cards: bool) -> None:
    if not settings.anthropic_api_key:
        sys.exit("Нема ANTHROPIC_API_KEY — пілот іде на справжню модель")
    src = None
    if cards:
        await init_db()
        src = await source.load()
    names = sorted(p.name[3:-4] for p in folder.glob("in-*.txt"))
    total = 0.0
    for name in names:
        total += await one(folder, name, src)
    print(f"разом {len(names)} · ${total:.4f} · {settings.ai_model}")


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1]), "--cards" in sys.argv[2:]))
