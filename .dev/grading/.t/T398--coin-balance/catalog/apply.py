"""One-off (T398): the price decisions (prices.yaml), the cross-category clusters (clusters.yaml) and the reviewers' sure
verdicts (review-*.yaml) → Mongo; `catalog_io export` then writes the YAML. A verdict changes title, description, price
and repeats of a card that exists; `merge` / `archive` put the card away and hand its other names to the card it goes
into. Slugs, homes, kinds stay. `certainty: unsure` is skipped — those are questions for the teacher. Later files win:
prices → clusters → reviews; a card gets one change, so a second run changes nothing. Everything goes through `record`, so /tasks/history shows each change and can take it back.
Run from app/api:  ~/.venvs/python-labs/bin/python ../../.dev/grading/.t/T398--coin-balance/catalog/apply.py [--dry] [--skip slug,slug]"""
import asyncio
import sys
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, ".")
from core.config import settings  # noqa: E402
from core.models.history import record  # noqa: E402
from db import init_db  # noqa: E402
from models.task import LANGS, Task  # noqa: E402
from pricing import clean_tiers  # noqa: E402
from zones import COINS  # noqa: E402

HERE = Path(__file__).parent
DRY = "--dry" in sys.argv
SKIP = set(sys.argv[sys.argv.index("--skip") + 1].split(",")) if "--skip" in sys.argv else set()
ACTOR = "claude@agent"
FIELDS = ("title", "description", "coin", "max_count", "tiers")


def verdicts() -> list[tuple[str, str, dict]]:
    """(source, slug, verdict) in the order they apply."""
    out = []
    prices = yaml.safe_load((HERE / "prices.yaml").read_text())
    for slug, coin in prices["coins"].items():
        out.append(("prices", slug, {"action": "edit", "coin": coin}))
    for slug, tiers in prices["tiers"].items():
        out.append(("prices", slug, {"action": "edit", "tiers": tiers, "max_count": tiers[-1][0]}))
    for slug, tags in (prices.get("tags") or {}).items():
        out.append(("prices", slug, {"action": "edit", "add_tags": tags}))
    if (HERE / "clusters.yaml").exists():
        for cl in yaml.safe_load((HERE / "clusters.yaml").read_text())["clusters"]:
            out += [(f"cluster «{cl['name']}»", slug, r) for slug, r in (cl.get("patches") or {}).items()]
    for path in sorted(HERE.glob("review-*.yaml")):
        data = yaml.safe_load(path.read_text())
        out += [(f"review {data['group']}", slug, r) for slug, r in data["cards"].items()]
    return out


def patch_for(task: Task, r: dict) -> dict:
    patch = {k: r[k] for k in FIELDS if k in r}
    patch |= {k: " ".join(v.split()) for k, v in patch.items() if isinstance(v, str)}
    if r["action"] in ("merge", "archive"):
        patch = {"status": "archived"}
    if r.get("add_tags"):
        patch["tags"] = list(dict.fromkeys(task.tags + r["add_tags"]))
    if "tiers" in patch:
        patch["tiers"] = clean_tiers(patch["tiers"])
    assert patch.get("coin", "wood") in COINS, f"{task.slug}: монетка {patch.get('coin')}"
    assert " — " not in patch.get("title", ""), f"{task.slug}: « — » у назві"
    assert len(patch.get("description", "")) <= 520, f"{task.slug}: опис {len(patch['description'])} знаків"
    return {k: v for k, v in patch.items() if getattr(task, k) != v}


async def main():
    await init_db()
    tasks = {t.slug: t for t in await Task.find_all().to_list()}
    log, was, before, names = [], "", {}, {}
    for source, slug, r in verdicts():  # in memory first: a card several files touch gets one change, the last word of each field
        if source != was:
            log.append(f"## {source}")
            was = source
        task = tasks.get(slug)
        if not task:
            log.append(f"{slug}: нема в каталозі — пропущено")
            continue
        if r.get("action", "keep") == "keep":
            continue
        if r.get("certainty") == "unsure" or slug in SKIP:
            log.append(f"{slug}: {r['action']} — не застосовано ({'відкладено' if slug in SKIP else 'питання викладачеві'})")
            continue
        patch = patch_for(task, r)
        if r["action"] == "merge" and task.status != "archived":  # its other names go on finding the card it became
            into = tasks[r["into"]]
            assert into.status == "active", f"{slug}: влито в неактивну {into.slug}"
            names[into.slug] = {k: list(dict.fromkeys(into.aliases[k] + task.aliases[k] + ([task.title] if k == "uk" else []))) for k in LANGS}
        if not patch:
            continue
        price = f" {task.coin} → {patch['coin']}" if "coin" in patch else ""
        log.append(f"{slug}: {r['action']}{' → ' + r['into'] if r.get('into') else ''} — {', '.join(patch)}{price}")
        for k, v in patch.items():
            before.setdefault(slug, {}).setdefault(k, getattr(task, k))
            setattr(task, k, v)
    changed = 0
    for slug, old in before.items():
        task = tasks[slug]
        patch = {k: getattr(task, k) for k, v in old.items() if getattr(task, k) != v}
        for k, v in old.items():  # back to what the base holds: `record` writes the difference
            setattr(task, k, v)
        if patch:
            changed += 1
            if not DRY:
                await record(task, patch, actor=ACTOR, note="T398")
    for slug, al in names.items():
        if al != tasks[slug].aliases and not DRY:
            await record(tasks[slug], {"aliases": al}, actor=ACTOR, note="T398")
    head = f"# {datetime.now():%Y-%m-%d %H:%M} · {settings.db_name}{' · dry' if DRY else ''} · змінено {changed}"
    with (HERE / "apply.log").open("a") as f:
        f.write("\n".join([head, *log]) + "\n\n")
    print(f"{'DRY · ' if DRY else ''}{settings.db_name}: змінено {changed} карток")
    print("\n".join(line for line in log if "не застосовано" in line or "merge" in line or "archive" in line or "пропущено" in line or "→" in line))


if __name__ == "__main__":
    asyncio.run(main())
