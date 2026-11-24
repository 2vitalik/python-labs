"""One-off (T410): patch.yaml → Mongo; `catalog_io.py core` puts the base, `catalog_io.py export` writes the YAML. Every change
goes through `record`, so /tasks/history shows it and can take it back; a second run changes nothing.
Run from app/api:  ~/.venvs/python-labs/bin/python ../../.dev/tasks/.t/T410--base-bricks/catalog/apply.py [--dry]"""
import asyncio
import sys
from pathlib import Path

import yaml

sys.path.insert(0, ".")
from core.config import settings  # noqa: E402
from core.models.history import record  # noqa: E402
from db import init_db  # noqa: E402
from models.task import Task  # noqa: E402

DRY = "--dry" in sys.argv
LIMIT = 520  # an description's length the catalog keeps to (T398)


def patch_for(task: Task, r: dict) -> dict:
    patch = {}
    text = " ".join(r["description"].split()) if "description" in r else task.description
    for old, new in r.get("replace", []):
        assert old in text or new in text, f"{task.slug}: нема шматка «{old}»"
        text = text.replace(old, new)
    assert len(text) <= LIMIT, f"{task.slug}: опис {len(text)} знаків"
    patch["description"] = text
    if "rule" in r:
        patch["rule"] = r["rule"]
    if "untag" in r:
        patch["tags"] = [t for t in task.tags if t not in r["untag"]]
    return {k: v for k, v in patch.items() if getattr(task, k) != v}


async def main():
    await init_db()
    cards = yaml.safe_load((Path(__file__).parent / "patch.yaml").read_text())["cards"]
    changed = 0
    for slug, r in cards.items():
        task = await Task.find_one(Task.slug == slug)
        assert task, f"нема картки {slug}"
        patch = patch_for(task, r)
        if not patch:
            continue
        changed += 1
        size = f" · {len(patch['description'])} знаків" if "description" in patch else ""
        print(f"{slug} «{task.title}»: {', '.join(patch)}{size}")
        if not DRY:
            await record(task, patch, actor="claude@agent", note="T410")
    print(f"{'DRY · ' if DRY else ''}{settings.db_name}: змінено {changed} з {len(cards)}")


if __name__ == "__main__":
    asyncio.run(main())
