"""Smoke: every game's page at the end of a day (T425, game_days.py) — the first round keeps a page per game, an etalon's
not; a day with no change keeps none, yet is looked at; a change (the teacher's word, the plan) — a new page that holds it;
a day is not taken twice; a page has what a dispute asks: the plan, the cards and their status, the wallet in ☘️, the pace,
the student's extension — on a scratch DB.
Run from app/api: DB_NAME=python_labs_days_smoke SESSION_SECRET=x TG_BOT_TOKEN= ~/.venvs/python-labs/bin/python tests/smoke_game_days.py"""
import os
import subprocess
import sys
from datetime import date, datetime, timezone

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
subprocess.run([sys.executable, "catalog_io.py", "import"], check=True, capture_output=True)
db = mongo[DB]

from fastapi.testclient import TestClient  # noqa: E402

import game_days  # noqa: E402
import main  # noqa: E402
from core.config import settings  # noqa: E402

settings.game_insides, settings.grade_scale = "students", "open"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1"}})


def day(d):
    return db.game_days.find_one({"owner": "owner@nure.ua", "day": d})


with TestClient(main.app) as c:
    take = lambda d: c.portal.call(game_days.take, d)  # noqa: E731 — the app's own loop: Beanie lives on it
    login(c, "owner@nure.ua", "student")
    c.post("/api/my/game", json={"title": "Знімок", "base_custom": "своя"})
    cid = c.post("/api/my/claims", json={"task": "lab1-loops"}).json()["id"]
    c.put("/api/my/game/defense", json={"defense": "async"})
    db.student_games.insert_one({"owner": "tanks@etalon", "title": "Еталон", "base_game": "tanks"})
    db.lab_marks.insert_one({"user": "owner@nure.ua", "lab": 3, "until": datetime(2026, 12, 5, 21, 59, tzinfo=timezone.utc), "open": False,
                             "reason": "хворів", "met": None, "grace": False, "note": "", "asked": True, "asked_for": "", "by": "admin@nure.ua"})

    run = take(date(2026, 11, 20))
    p = (day("2026-11-20") or {}).get("page", {})
    check("first round: one page, the etalon skipped", run and run.games == 1 and run.changed == 1 and db.game_days.count_documents({}) == 1, run)
    check("the page: the plan, the card and its status", p.get("game", {}).get("defense") == "async"
          and [(x["task"], x["status"]) for x in p.get("claims", [])] == [("lab1-loops", "claimed")], p.get("claims"))
    check("the page: the wallet in ☘️, the pace, the card's price", p.get("coins", {}).get("wood", {}).get("claimed", 0) > 0
          and "trail" in p["coins"] and p.get("cards", {}).get("lab1-loops", {}).get("coin"), p.get("coins"))
    check("the page: the student and the extension", p.get("student", {}).get("group") == "ПЗПІ-25-1"
          and [(m["lab"], m["reason"]) for m in p.get("marks", [])] == [(3, "хворів")], p.get("marks"))
    check("a round taken after its midnight says so", run.late is True)
    check("the same day again: nothing", take(date(2026, 11, 20)) is None and db.game_day_runs.count_documents({}) == 1)

    run = take(date(2026, 11, 21))
    check("a day with no change: looked at, no page", run and run.changed == 0 and not day("2026-11-21") and db.game_day_runs.count_documents({}) == 2, run)

    login(c, "admin@nure.ua", "admin")
    c.put(f"/api/students/owner/claims/{cid}", json={"status": "accepted", "verdict": "є"})
    run = take(date(2026, 11, 22))
    p = (day("2026-11-22") or {}).get("page", {})
    check("the teacher's word: a new page with it", run.changed == 1 and p.get("claims", [{}])[0].get("status") == "accepted"
          and p["coins"]["wood"]["accepted"] > 0, p.get("claims"))

    login(c, "owner@nure.ua", "student")
    c.put("/api/my/game/defense", json={"defense": "online"})
    take(date(2026, 11, 23))
    check("the plan changed: the page of that day holds it", (day("2026-11-23") or {}).get("page", {}).get("game", {}).get("defense") == "online")
    check("the older pages stay as they were", day("2026-11-20")["page"]["game"]["defense"] == "async")

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
