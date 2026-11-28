"""Smoke: a field emptied in the catalog is emptied by the import (T421) — a one-line card cannot say slots, dump() drops
empty fields, and what the YAML lacks must not keep its old value in Mongo. On a scratch DB.
Run from app/api: DB_NAME=python_labs_emptied_smoke uv run python tests/smoke_catalog_emptied.py"""
import os
import subprocess
import sys

from pymongo import MongoClient

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
tasks, games = mongo[DB].tasks, mongo[DB].games
LINE, DICT = "temporary-modes", "time-out"  # a one-line card and a dict one in data/catalog/tasks.yaml
SLOT = {"key": "n", "label": "N", "type": "int"}
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def imp() -> str:
    return subprocess.run(["uv", "run", "python", "catalog_io.py", "import"], check=True, capture_output=True, text=True).stdout


def card(slug) -> dict:
    return tasks.find_one({"slug": slug})


imp()
line, dic = card(LINE), card(DICT)
check("the two cards are as the smoke expects", line and dic and not (line["slots"] or line["games"] or line["tags"])
      and dic["slots"] and not (dic["games"] or dic["tags"]))

tasks.update_one({"slug": LINE}, {"$set": {"slots": [SLOT], "games": ["bomberman"], "tags": ["old"]}})
tasks.update_one({"slug": DICT}, {"$set": {"games": ["bomberman"], "tags": ["old"]}})
game = games.find_one({"examples": ""})
if game:
    games.update_one({"_id": game["_id"]}, {"$set": {"examples": "old"}})

out = imp()
check("import says both cards changed", "tasks: додано 0 · оновлено 2 ·" in out, out[-200:])
check("a one-line card: slots, games, tags emptied", not (card(LINE)["slots"] or card(LINE)["games"] or card(LINE)["tags"]))
check("a dict card: games, tags emptied, its slots stay", not (card(DICT)["games"] or card(DICT)["tags"]) and card(DICT)["slots"] == dic["slots"])
if game:
    check("a base game: examples emptied", games.find_one({"_id": game["_id"]})["examples"] == "" and "games: додано 0 · оновлено 1 ·" in out, out[:120])
check("again — nothing to change", "оновлено 0 · без змін" in (again := imp()) and "оновлено 1" not in again and "оновлено 2" not in again, again[-200:])

mongo.drop_database(DB)
ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
