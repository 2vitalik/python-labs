"""Catalog snapshot: Mongo ↔ data/catalog/*.yaml. Truth lives in Mongo; YAML is a git-diffable
snapshot and the bulk-edit channel (upsert by slug, logged in `history` as `import`). games.yaml — flat dicts; tasks.yaml — a tree
zone → subzone → one-line tasks (taskline.py), file position = order, family children nested, a card with price steps — a dict
with `tiers: [[upto, factor], …]` (T291 §13); aliases.yaml — slug → names,
a list (Ukrainian) or {uk, ru, en}; proof.yaml — slug → shot | gif | video | code (T284 §7), only the cards that ask for one;
core.yaml — the catalog's core (T319, catalog_core.py).
Usage: uv run python catalog_io.py export | import [--prune] | core (--prune: what the YAML lacks goes to the archive;
core — only core.yaml onto the cards, for the server)"""
import asyncio
import sys
from pathlib import Path

import yaml

import catalog_core
from core.models.history import record, record_new
from db import init_db
from models.base_game import BaseGame
from models.task import LANGS, PROOFS, Task, langs
from own_cards import IDEA
from pricing import clean_tiers
from taskline import parse_line, plain, render_line
from zones import ZONES

CATALOG = Path(__file__).resolve().parents[2] / "data" / "catalog"
PROOF_HEAD = ("# Чим найкраще показати зроблене за карткою (T284 §7): shot — скриншот · gif — гіфка чи коротке відео · video — відео\n"
              "# з поясненням · code — посилання на код. Підказка заявці, не вимога; картки, якої тут нема, доказ не просить.\n")


class Dumper(yaml.SafeDumper):
    """Texts of several lines go as literal blocks `|`: a field grid reads in the snapshot as it does in the text."""


class Flow(list):
    """A list on one line: `tiers: [[3, 1], [10, 0.5], [0, 0.25]]` (T291 §13)."""


Dumper.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))
Dumper.add_representer(Flow, lambda d, v: d.represent_sequence("tag:yaml.org,2002:seq", v, flow_style=True))


def dump(doc, exclude=("id", "created_at")) -> dict:
    d = doc.model_dump(exclude=set(exclude))
    return {k: v for k, v in d.items() if not (v == "" or v == [] or v == {})}


def reads_back(t) -> bool:
    """Does the one-line form read back as the same card: a title with « — », [ ], a #word or a mark inside does not."""
    d = parse_line(t.slug, render_line(t), t.zone, t.subzone, t.order)
    same = ("title", "description", "games", "kind", "rule", "coin", "amount", "max_count", "status")
    return all(d[k] == getattr(t, k) for k in same) and sorted(d["tags"]) == sorted(t.tags)


def task_node(t) -> dict | str:  # dict fallback for multi-line descriptions, slot specs, icons, opts, rule blanks, price steps; aliases, proofs, the core live apart
    if "\n" in t.description or t.slots or t.icon or t.opt or t.tiers or not plain(t.rule) or not reads_back(t):
        node = dump(t, exclude=("id", "created_at", "slug", "zone", "subzone", "order", "parent", "aliases", "proof", "core", "author"))
        return node | ({"tiers": Flow(node["tiers"])} if "tiers" in node else {})
    return render_line(t)


async def render() -> dict[str, str]:
    """File name → its YAML: the catalog as it is in Mongo."""
    games = await BaseGame.find_all().sort("order", "slug").to_list()
    tasks = await Task.find({"status": {"$ne": IDEA}}).sort("zone", "subzone", "order", "slug").to_list()  # a student's own card is no part of it (T443)
    kids = {}
    for t in tasks:
        if t.parent:
            kids.setdefault(t.parent, []).append(t)
    tree = {}
    for t in tasks:
        if t.parent:
            continue
        entry = {t.slug: task_node(t)}
        if t.slug in kids:
            entry["children"] = [{k.slug: task_node(k)} for k in kids[t.slug]]
        tree.setdefault(t.zone, {}).setdefault(t.subzone, []).append(entry)
    tree = {z: tree[z] for z in ZONES if z in tree}
    by_slug = sorted(tasks, key=lambda t: t.slug)
    aliases = {t.slug: alias_node(t.aliases) for t in by_slug if any(t.aliases.values())}
    proofs = {t.slug: t.proof for t in by_slug if t.proof}
    return {"games.yaml": yaml.dump([dump(g) for g in games], Dumper=Dumper, allow_unicode=True, sort_keys=False, width=120),
            "tasks.yaml": yaml.dump(tree, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=200),
            "aliases.yaml": yaml.dump(aliases, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=200, default_flow_style=None),
            "proof.yaml": PROOF_HEAD + (yaml.dump(proofs, allow_unicode=True, sort_keys=False) if proofs else ""),
            "core.yaml": catalog_core.render(tasks)}


def alias_node(a: dict) -> list | dict:
    """The plain list while there are only Ukrainian names, the languages apart once there are others."""
    return {k: a[k] for k in LANGS if a[k]} if a["ru"] or a["en"] else a["uk"]


async def export():
    CATALOG.mkdir(parents=True, exist_ok=True)
    for name, text in (await render()).items():
        (CATALOG / name).write_text(text)
        print(f"{name}: {len(text.splitlines())} рядків → {CATALOG}")


def side(name: str) -> dict | None:
    """A file beside the tree, slug → value; None — no such file."""
    path = CATALOG / name
    return (yaml.safe_load(path.read_text()) or {}) if path.is_file() else None


def task_rows() -> list[dict]:
    tree = yaml.safe_load((CATALOG / "tasks.yaml").read_text()) or {}
    aliases, proofs, core = side("aliases.yaml") or {}, side("proof.yaml"), catalog_core.slugs(CATALOG / "core.yaml")
    if bad := {s: v for s, v in (proofs or {}).items() if v and v not in PROOFS}:
        sys.exit(f"proof.yaml: невідомий доказ {bad} — можна {', '.join(PROOFS)}")
    rows = []
    for zone, subs in tree.items():
        for sub, items in subs.items():
            for i, item in enumerate(items, 1):
                slug = next(k for k in item if k != "children")
                row = to_row(slug, item[slug], zone, sub, i * 10)
                rows.append(row)
                for j, ch in enumerate(item.get("children") or [], 1):
                    cslug = next(iter(ch))
                    rows.append(to_row(cslug, ch[cslug], zone, sub, j * 10) | {"parent": slug})
    catalog_core.unknown(core or set(), {r["slug"] for r in rows})
    for row in rows:
        try:
            row["tiers"] = clean_tiers(row.get("tiers"))
        except ValueError as e:
            sys.exit(f"tasks.yaml, {row['slug']}: {e}")
        if row["tiers"]:
            row["max_count"] = row["tiers"][-1][0]  # the last step says the cap
        row["aliases"] = langs(aliases.get(row["slug"]))
        if proofs is not None:  # no file — the proofs stay as they are in Mongo
            row["proof"] = proofs.get(row["slug"]) or ""
        if core is not None:  # …and so does the core
            row["core"] = row["slug"] in core
    return rows


def blank() -> dict:
    """What the YAML does not say is empty, not «as it was in Mongo»: dump() drops empty fields, a line cannot say slots."""
    return {"description": "", "kind": "", "icon": "", "opt": "", "tags": [], "games": [], "coin": "", "parent": "", "slots": [], "rule": {}}


def to_row(slug, node, zone, sub, order) -> dict:
    if isinstance(node, str):
        return blank() | parse_line(slug, node, zone, sub, order)
    return blank() | {"slug": slug, "zone": zone, "subzone": sub, "order": order} | node


async def upsert(model, rows) -> None:
    added = updated = same = 0
    for row in rows:
        doc = await model.find_one(model.slug == row["slug"])
        if not doc:
            doc = model(**row)
            await doc.insert()
            await record_new(doc, actor="import")
            added += 1
        elif await record(doc, row, actor="import"):
            updated += 1
        else:
            same += 1
    print(f"{model.Settings.name}: додано {added} · оновлено {updated} · без змін {same}")


async def import_():
    games = yaml.safe_load((CATALOG / "games.yaml").read_text()) or []
    await upsert(BaseGame, [{"icon": "", "klass": "", "axes": {}, "summary": "", "description": "", "examples": ""} | g for g in games])
    rows = task_rows()
    await upsert(Task, rows)
    if "--prune" in sys.argv:
        await prune({r["slug"] for r in rows})


async def prune(slugs: set[str]) -> None:
    gone = await Task.find({"slug": {"$nin": list(slugs)}, "status": {"$nin": ["archived", IDEA]}}).to_list()
    for t in gone:
        await record(t, {"status": "archived"}, actor="import")
        print(f"в архів: {t.slug} · {t.title}")
    print(f"tasks: в архів {len(gone)}")


async def main():
    await init_db()
    await {"export": export, "import": import_, "core": lambda: catalog_core.apply(CATALOG / "core.yaml")}[sys.argv[1]]()


if __name__ == "__main__":
    asyncio.run(main())
