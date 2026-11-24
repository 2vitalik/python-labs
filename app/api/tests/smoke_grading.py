"""Smoke: the announced scale and the pace by deadlines (grading T394, T395, T398) — the scale's points off its bands, the grade
with the gold rule, who is handed the scale, a game's trail: what was claimed by each passed deadline, a moved deadline,
who sees it — on a scratch DB. Run from app/api: DB_NAME=python_labs_grading_smoke TG_BOT_TOKEN= uv run python tests/smoke_grading.py"""
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
subprocess.run([sys.executable, "catalog_io.py", "import"], check=True, capture_output=True)
db = mongo[DB]

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from grading import SCALE, gold, grade, wood  # noqa: E402
settings.game_insides = "students"  # the lock is smoke_insides's to check (T407): here a student has the game whole

results = []
NOW = datetime.now(timezone.utc).replace(tzinfo=None)


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1"}})


def days(n):
    return NOW + timedelta(days=n)


check("scale: a point of a band costs one coin of its kind", SCALE == [(0, 50), (20, 60), (80, 75), (200, 90), (296, 96), (424, 100)], SCALE)
check("grade: the points and between them", [grade(w) for w in (0, 10, 20, 50, 80, 140, 248, 424, 999)] == [50, 55, 60, 67.5, 75, 82.5, 93, 100, 100])
check("gold: over 85 counts by the gold cards", [grade(200, n) for n in range(6)] == [85, 86.25, 87.5, 88.75, 90, 90])
check("gold: up to 85 nothing is cut", grade(160, 0) == 85 and grade(100, 0) == 77.5)
check("a wallet: ☘️ and gold cards", wood({"tin": 3, "gold": 2, "crown": 1}) == 70 and gold({"tin": 3, "gold": 2, "crown": 1}) == 3 and gold({}) == 0)

WOOD = {"wood": 1, "tin": 2, "bronze": 4, "silver": 8, "gold": 16, "crown": 32}


def worth(*slugs):
    """What these cards give together in ☘️ — at the catalog's prices of the day."""
    return sum(WOOD[t["coin"]] * t["amount"] for t in db.tasks.find({"slug": {"$in": list(slugs)}}))


with TestClient(main.app) as c:
    settings.grade_scale = "draft"  # the site opens it (site.env); the smoke walks both states
    login(c, "stud@nure.ua", "student")
    seen = c.get("/api/vocab").json()["grade"]
    check("vocab, a student: no scale while it is closed; the rules are there", seen["scale"] == [] and seen["draft"] and seen["labs"] == 4
          and seen["gold"] == {"over": 85, "cards": 4}, seen)
    c.post("/api/my/game", json={"title": "Темп", "base_custom": "своя"})
    slugs = ["lab1-field-output", "lab1-loops", "lab2-sets", "logic-render-split"]  # all in the core
    ids = [c.post("/api/my/claims", json={"task": s}).json().get("id") for s in slugs]
    asked = c.post("/api/my/claims", json={"task": "save-progress", "why": "Рекорди й пройдені рівні лежать у файлі між запусками"})
    check("four claims made and a card asked for", all(ids) and asked.status_code == 200, (ids, asked.text[:200]))
    for slug, ago in zip([*slugs, "save-progress"], (40, 30, 12, 1, 20)):  # the third came 12 days ago, the fourth yesterday
        db.claims.update_one({"task": slug}, {"$set": {"created_at": days(-ago)}})
    db.deadlines.insert_many([{"lab": 1, "at": days(-40), "groups": []}, {"lab": 2, "at": days(-25), "groups": []},
                              {"lab": 3, "at": days(-5), "groups": []}, {"lab": 3, "at": days(-15), "groups": ["ПЗПІ-25-9"]}])
    mine = c.get("/api/students/stud/game").json()
    check("a student, the scale closed: the wallet without a trail", "trail" not in mine["coins"] and mine["coins"]["claimed"], mine["coins"])
    check("the wallet: the card asked for waits apart", mine["coins"]["asked"] and "save-progress" in mine["tasks"], mine["coins"])

    login(c, "admin@nure.ua", "admin")
    check("vocab, the teacher: the scale", c.get("/api/vocab").json()["grade"]["scale"] == [list(p) for p in SCALE])
    trail = c.get("/api/students/stud/game").json()["coins"]["trail"]
    check("trail: the pace counts from the third deadline", [r["lab"] for r in trail] == [3, 4] and [r["past"] for r in trail] == [True, False], trail)
    check("trail: everything claimed by the passed deadline, the card asked for too",
          trail[0]["wood"] == worth(*slugs[:3], "save-progress") and trail[0]["gold"] == 0, (trail, worth(*slugs[:3], "save-progress")))
    check("trail: no deadline — no date, nothing counted", trail[1]["due"] is None and "wood" not in trail[1], trail)

    db.lab_marks.insert_one({"user": "stud@nure.ua", "lab": 3, "until": days(3), "open": False})
    moved = c.get("/api/students/stud/game").json()["coins"]["trail"]
    check("a deadline moved by the teacher's word is the student's own", not moved[0]["past"] and "wood" not in moved[0] and moved[0]["due"], moved)
    db.lab_marks.update_one({"lab": 3}, {"$set": {"until": None, "open": True}})
    moved = c.get("/api/students/stud/game").json()["coins"]["trail"]
    check("moved with no date — not passed, no date", not moved[0]["past"] and moved[0]["due"] is None, moved)
    db.lab_marks.delete_many({})
    db.users.update_one({"email": "stud@nure.ua"}, {"$set": {"group": "ПЗПІ-25-9"}})
    own = c.get("/api/students/stud/game").json()["coins"]["trail"]
    check("a group's own deadline wins: the third claim came after it", own[0]["wood"] == worth(*slugs[:2], "save-progress"), own)
    db.users.update_one({"email": "stud@nure.ua"}, {"$set": {"group": "ПЗПІ-25-1"}})

    settings.grade_scale = "open"
    login(c, "stud@nure.ua", "student")
    check("the scale opened: a student is handed it", c.get("/api/vocab").json()["grade"]["scale"] and not c.get("/api/vocab").json()["grade"]["draft"])
    check("…and sees the trail of their own game", len(c.get("/api/students/stud/game").json()["coins"]["trail"]) == 2)
    login(c, "peer@nure.ua", "student")
    peer = c.get("/api/students/stud/game")
    check("…but not of another's", peer.status_code != 200 or "trail" not in peer.json()["coins"], peer.text[:200])

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
mongo.drop_database(DB)
sys.exit(0 if ok == len(results) else 1)
