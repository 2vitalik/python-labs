"""The request without the site, to measure the models on (T292, T392): for the proposals and for step 1's outline — the
system prompt, the schema and a user's message for an empty game, into a folder. Run from app/api on a base with the
catalog: uv run python -m ai.dump <folder>"""
import asyncio
import json
import sys
from pathlib import Path

from ai import outline, prompt, schema, source
from db import init_db

TEXT = "Тут текст студента: що є в його грі, словами."


def write(path: Path, x) -> None:
    path.write_text(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, indent=1) + "\n")


async def main(folder: Path) -> None:
    await init_db()
    src = await source.load()
    folder.mkdir(parents=True, exist_ok=True)
    system, step1 = prompt.stable(src), outline.system()
    write(folder / "system.md", system)
    write(folder / "schema.json", schema.build(src))
    write(folder / "user-example.md", prompt.message(prompt.EMPTY, TEXT) + "\n")
    write(folder / "outline-system.md", step1)
    write(folder / "outline-schema.json", outline.SCHEMA)
    write(folder / "outline-user-example.md", prompt.message(prompt.EMPTY, TEXT) + "\n")
    print(f"{folder}: system.md {len(system)} знаків, schema.json, user-example.md; "
          f"outline-system.md {len(step1)} знаків, outline-schema.json, outline-user-example.md")


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1])))
