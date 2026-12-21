"""Smoke: the python site's catalog of /table columns (T470 §3) — table_cols.json, built by `node core/ui/tools/catalog.mjs`, knows
every column the site's own views name and the date «Telegram оброблено» watches. No base. Run from app/api:
SESSION_SECRET=x UPLOADS_DIR=$TMPDIR/smoke-up ~/.venvs/python-labs/bin/python tests/smoke_catalog.py"""
import os
import sys

sys.path.insert(0, os.getcwd())
import main  # noqa: E402, F401 — table_seed.py: the site's file, its WATCH, its views
from core import fields_seed, table_catalog, views_seed  # noqa: E402

if not table_catalog.FILE or not table_catalog.FILE.is_file():
    print(f"FAIL no {table_catalog.FILE} yet: node core/ui/tools/catalog.mjs")
    sys.exit(1)
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


cols = {c["key"]: c for c in table_catalog.static()["cols"]}
check("the file has columns", len(cols) > 50, len(cols))
for s in views_seed.seeds(views_seed.course_labs()):
    check(f"«{s['title']}» names only known columns", table_catalog.unknown(s["query"]) == [], table_catalog.unknown(s["query"]))
watch = cols.get(fields_seed.WATCH, {})
check(f"«Telegram оброблено» watches {fields_seed.WATCH}, a date not of a lab", watch.get("type") == "date" and not watch.get("lab"), watch)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
