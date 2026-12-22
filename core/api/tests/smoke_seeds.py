"""Smoke: what a site seeds into /table (T484) — its factory views, bricks and standard fields are written once, so their
contents are checked here: only columns of the site's catalog, only the site's bricks and each where its kind fits; on a
fresh base the views stand in the order they are listed, on a base in use — after the tabs that are there; each gets its
version 1; nothing is made twice. Run from a site's api folder:
DB_NAME=<db>_seeds_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_seeds.py"""
import os
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)
db = MongoClient()[DB]
from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core import bricks_seed, fields_seed, table_catalog, views_seed  # noqa: E402
from core.config import settings  # noqa: E402

ADMIN = "admin@nure.ua"
settings.admin_emails, settings.tg_bot_token = ADMIN, ""
SEEDS = views_seed.seeds(views_seed.course_labs())
SLUGS = [s["slug"] for s in SEEDS]
BRICKS = {b["slug"]: b for b in bricks_seed.SEEDS}
AT = {"cols": ("cols",), "group": ("group",), "sort": ("sort",), "filter": ("w",)}  # where a brick of a kind may be named
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def named(q: dict, kind: str) -> set[str]:
    part = {k: q.get(k) for k in AT[kind]} | ({k: v for k, v in q.items() if k.startswith("f.")} if kind == "filter" else {})
    return {k[2:] for k in table_catalog.ids(part) if k.startswith("b:")}


check("the site has a catalog, views of its own and bricks", table_catalog.static()["cols"] and len(SLUGS) == len(set(SLUGS)) and BRICKS
      and len(BRICKS) == len(bricks_seed.SEEDS), (len(SLUGS), len(BRICKS)))
bad = {s["slug"]: table_catalog.unknown(s["query"]) for s in SEEDS if table_catalog.unknown(s["query"])}
check("every factory view names only columns of the catalog", not bad, bad)
bad = {b["slug"]: table_catalog.unknown(b["part"]) for b in BRICKS.values() if table_catalog.unknown(b["part"])}
check("every factory brick names only columns of the catalog", not bad, bad)
bad = {(s["slug"], kind): sorted(b for b in named(s["query"], kind) if BRICKS.get(b, {}).get("kind") != kind)
       for s in SEEDS for kind in AT if any(BRICKS.get(b, {}).get("kind") != kind for b in named(s["query"], kind))}
check("a view names only the site's bricks, each where its kind fits", not bad, bad)
check("a brick names no brick", not any(named(b["part"], kind) for b in BRICKS.values() for kind in AT))
check("a view, a brick and a field say what they are for", all(s.get("about") for s in SEEDS) and all(b["about"] for b in BRICKS.values())
      and all(f["about"] for f in fields_seed.STANDARD))
lab = [s["slug"] for s in SEEDS if any(k.startswith("lab.") or k == "lab" for k in table_catalog.ids(s["query"])) and not s["query"].get("lab")]
check("a view with a lab's columns says which lab", not lab, lab)

with TestClient(main.app) as c:
    settings.fake_user_email = ADMIN
    c.get("/api/auth/dev-login", follow_redirects=False)

    views = c.get("/api/table").json()["views"]
    check("a fresh base: the views in the order they are listed", [v["slug"] for v in views] == SLUGS, [v["slug"] for v in views])
    check("each at version 1, one version stored", all(v["version"] == 1 for v in views) and db.view_versions.count_documents({"n": 1}) == len(SLUGS)
          and db.view_versions.count_documents({}) == len(SLUGS))
    bricks = c.get("/api/views/bricks").json()["bricks"]
    check("the bricks in the order they are listed", [b["slug"] for b in bricks] == list(BRICKS), [b["slug"] for b in bricks])
    check("the standard fields", [f["key"] for f in db.fields.find().sort("order", 1)] == [f["key"] for f in fields_seed.STANDARD])
    c.get("/api/table")
    c.get("/api/views/bricks")
    check("read again: nothing doubled", (db.views.count_documents({}), db.view_bricks.count_documents({}), db.fields.count_documents({}))
          == (len(SLUGS), len(BRICKS), len(fields_seed.STANDARD)))

    # a base in use, as a server's: some of the site's views are there, moved about, next to the teacher's own
    db.views.delete_many({})
    db.view_versions.delete_many({})
    was = [SLUGS[1], "mine", SLUGS[0]]
    db.views.insert_many([{"slug": s, "title": s, "query": {"cols": "fio"}, "version": 1, "order": i, "by": ADMIN} for i, s in enumerate(was)])
    views = c.get("/api/table").json()["views"]
    new = [s for s in SLUGS if s not in was]
    check("a base in use: the tabs that were there stay first, the new views follow in their order", [v["slug"] for v in views] == [*was, *new],
          [v["slug"] for v in views])
    check("a view that was there is left as it is", all(v["query"] == {"cols": "fio"} for v in views[:3]))
    check("the new ones got their version 1", all(v["version"] == 1 for v in views) and db.view_versions.count_documents({"view": {"$in": new}}) == len(new))

MongoClient().drop_database(DB)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
