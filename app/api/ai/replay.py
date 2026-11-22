"""A model's answer through the site's own checks, without the site (T292): the proposals the student would see for an empty
game, or one with the named entities and windows; `--said` — the student's words the quotes must come from («loose», T392).
Schema mismatches go to stderr. Run from app/api on a base with the catalog:
uv run python -m ai.replay <answer.json> [--have "Сутність;Вікно;…"] [--said <text.md>]"""
import argparse
import asyncio
import json
import sys
from pathlib import Path

from ai import context, normalize, schema, source
from db import init_db


async def main(path: Path, have: str, said: str) -> None:
    await init_db()
    answer = json.loads(path.read_text())
    for p in schema.mismatch(answer, schema.build(await source.load())):
        print("schema:", p, file=sys.stderr)
    ctx = await context.of_names([n.strip() for n in have.split(";") if n.strip()])
    items = normalize.items(answer, ctx, said)
    unknown = sum(1 for it in items if it["group"] == "unknown")
    print(json.dumps({"items": items, "problems": unknown - len(answer.get("unknown") or [])}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("answer", type=Path)
    args.add_argument("--have", default="", help="names of the entities and windows the game has, by «;»")
    args.add_argument("--said", type=Path, help="a file with the student's text or the approved outline")
    a = args.parse_args()
    asyncio.run(main(a.answer, a.have, a.said.read_text() if a.said else ""))
