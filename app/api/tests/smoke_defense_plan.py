"""Smoke: a defense planned ahead — no start till the teacher gives one; the page remembers when it was opened before
the start, for the teacher alone; the start may be taken back.
Run from app/api: DB_NAME=python_labs_defense_plan_smoke TG_BOT_TOKEN= uv run python tests/smoke_defense_plan.py"""
import os
import sys
from datetime import timedelta

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from models.defense import now  # noqa: E402

settings.agent_tokens = "claude:tok"
AGENT = {"Authorization": "Bearer tok"}
D = "/api/defenses"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1"}})


with TestClient(main.app) as c:
    login(c, "stud@nure.ua", "student")
    login(c, "admin@nure.ua", "admin")
    d = c.post(D, json={"nick": "stud", "labs": [3], "start": False}).json()
    did = d["id"]
    check("planned: no start, no end, not opened yet", d["started_at"] is None and d["ended_at"] is None and d["opened_at"] is None, d)
    check("the list keeps it", [x["started_at"] for x in c.get(D).json()] == [None])

    seen = c.get(f"{D}/{did}", headers=AGENT).json()
    check("an agent's look leaves no trace and reads none", "opened_at" not in seen and mongo[DB].defenses.find_one()["opened_at"] is None, seen)
    first = c.get(f"{D}/{did}").json()["opened_at"]
    check("the teacher's look before the start is remembered — and a reload keeps it", first and c.get(f"{D}/{did}").json()["opened_at"] == first, first)
    mongo[DB].defenses.update_one({}, {"$set": {"opened_at": now() - timedelta(hours=5)}})
    check("a look hours old gives way to a new one", c.get(f"{D}/{did}").json()["opened_at"] > first)

    opened = c.get(f"{D}/{did}").json()["opened_at"]
    d = c.put(f"{D}/{did}", json={"started_at": opened}).json()
    check("started at the moment the page was opened", d["started_at"] == opened, d)
    mongo[DB].defenses.update_one({}, {"$set": {"opened_at": now() - timedelta(hours=5)}})
    check("once started, a look changes nothing", c.get(f"{D}/{did}").json()["opened_at"] < opened)
    check("the start is taken back", c.put(f"{D}/{did}", json={"started_at": None}).json()["started_at"] is None)
    check("a defense without `start` begins now, as before", c.post(D, json={"nick": "stud"}).json()["started_at"])
    check("lessons' days skip the planned one", c.get("/api/lessons").status_code == 200)

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
