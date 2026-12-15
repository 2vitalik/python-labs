"""Smoke: the grade after a defense (T441) — the teacher's word reaches the student only with «send»; a grade that may go up
takes the student's answer, a final one does not; a new grade asks anew; the teacher's table carries the newest word.
Run from app/api: DB_NAME=python_labs_defense_grade_smoke TG_BOT_TOKEN= uv run python tests/smoke_defense_grade.py"""
import os
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402

settings.agent_tokens = "claude:tok"
AGENT = {"Authorization": "Bearer tok"}
D, G = "/api/defenses", "/api/grades"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1", "stream": "pzpi-25"}})


def as_student(c, email="stud@nure.ua"):
    login(c, email, "student")


def last_event():
    e = mongo[DB].events.find_one({"kind": "defense"}, sort=[("_id", -1)])
    return e["text"] if e else ""


with TestClient(main.app) as c:
    as_student(c, "mate@nure.ua")
    as_student(c)
    login(c, "admin@nure.ua", "admin")
    did = c.post(D, json={"nick": "stud", "labs": [1, 2, 3, 4]}).json()["id"]

    check("a grade out of 0–100 or with a fraction → 422", all(c.put(f"{D}/{did}", json={"grade": g}).status_code == 422 for g in (101, -1, 78.5)))
    d = c.put(f"{D}/{did}", json={"grade": 78, "grade_note": "  до 85 — збереження й тести  " + "x" * 600}).json()
    check("the teacher's word is kept, the line trimmed", d["grade"] == 78 and not d["grade_final"] and d["grade_note"].startswith("до 85") and len(d["grade_note"]) == 500, d)
    check("a null for «final» leaves it as it was", c.put(f"{D}/{did}", json={"grade_final": None}).json()["grade_final"] is False)
    card = c.get(f"{G}/stud").json()
    check("nothing is told before «send»; the teacher's card shows it unsent", d["told"] == {} and "told" not in card and card["draft"]["grade"] == 78, card)
    c.put(f"{D}/{did}", json={"grade_note": "до 85 — збереження й тести"})

    as_student(c)
    check("the student sees no grade before «send»", c.get(f"{G}/stud").json() is None and c.get("/api/my/remarks").json()["defenses"] == [])
    login(c, "admin@nure.ua", "admin")
    c.post(f"{D}/{did}/send")
    check("the teacher's alert carries the grade", "🎓 Оцінка: 78 — може зрости" in last_event(), last_event())

    as_student(c)
    card = c.get(f"{G}/stud").json()
    check("sent: the student's card", card["told"]["grade"] == 78 and card["told"]["final"] is False and card["told"]["note"] == "до 85 — збереження й тести"
          and card["told"]["at"] and card["wish"] == {} and "draft" not in card and card["left"] == 0, card)
    row = c.get("/api/my/remarks").json()["defenses"][0]
    check("the remarks' page carries what was told, never the teacher's working word", row["told"]["grade"] == 78 and "grade" not in row and "grade_note" not in row, row)
    check("a fellow student reads nobody's grade", (as_student(c, "mate@nure.ua"), c.get(f"{G}/stud").status_code)[1] == 404)

    login(c, "admin@nure.ua", "admin")
    c.put(f"{D}/{did}", json={"grade": 82})
    check("a new word waits: the student still has 78, the teacher sees it unsent", c.get(f"{G}/stud").json()["draft"] == {"defense": did, "grade": 82, "final": False}
          and c.get(f"{D}/{did}").json()["told"]["grade"] == 78)
    as_student(c)
    check("…and the student's card has no draft", c.get(f"{G}/stud").json()["told"]["grade"] == 78 and "draft" not in c.get(f"{G}/stud").json())

    check("an unknown answer → 422", c.put(f"{G}/{did}/wish", json={"state": "maybe"}).status_code == 422)
    w = c.put(f"{G}/{did}/wish", json={"state": "take"}).json()["wish"]
    check("the student's answer: «мене влаштовує» to 78", w["state"] == "take" and w["grade"] == 78 and w["at"], w)
    check("the teacher hears it", "🎓 78: мене влаштовує" in last_event(), last_event())
    check("not another's defense", (as_student(c, "mate@nure.ua"), c.put(f"{G}/{did}/wish", json={"state": "raise"}).status_code)[1] == 404)

    login(c, "admin@nure.ua", "admin")
    check("the teacher's page shows the answer", c.get(f"{D}/{did}").json()["wish"]["state"] == "take")
    c.post(f"{D}/{did}/send")
    check("a new grade sent: «була 78», the old answer dropped", "🎓 Оцінка: 82 (була 78) — може зрости" in last_event() and c.get(f"{D}/{did}").json()["wish"] == {}, last_event())
    c.put(f"{D}/{did}", json={"grade_note": "дякую"})
    as_student(c)
    c.put(f"{G}/{did}/wish", json={"state": "raise"})
    login(c, "admin@nure.ua", "admin")
    c.post(f"{D}/{did}/send")
    check("a new line alone keeps the student's answer", c.get(f"{D}/{did}").json()["wish"]["state"] == "raise" and c.get(f"{D}/{did}").json()["told"]["note"] == "дякую")

    c.put(f"{D}/{did}", json={"grade_final": True})
    c.post(f"{D}/{did}/send")
    as_student(c)
    check("final: told so, no answer taken", c.get(f"{G}/stud").json()["told"]["final"] is True
          and c.put(f"{G}/{did}/wish", json={"state": "raise"}).status_code == 422)

    login(c, "admin@nure.ua", "admin")
    rows = {r["nick"]: r for r in c.get("/api/students").json()}
    check("the teacher's table: the newest word, sent", rows["stud"].get("grade") == {"value": 82, "final": True, "sent": True, "told": 82, "wish": "", "defense": did}, rows["stud"].get("grade"))
    as_student(c)
    check("a student's list carries no grades", all("grade" not in r for r in c.get("/api/students").json()))

    login(c, "admin@nure.ua", "admin")
    seen = c.get(D, headers=AGENT).json()[0]
    check("an agent reads the grade, not the impressions", seen["grade"] == 82 and "note" not in seen and "facts" not in seen, seen)
    c.put(f"{D}/{did}", json={"grade": None})
    check("taken back, not sent: the table says the student still has 82", c.get("/api/students").json() and
          {r["nick"]: r for r in c.get("/api/students").json()}["stud"]["grade"]["told"] == 82)
    c.post(f"{D}/{did}/send")
    as_student(c)
    check("taken back and sent: no grade for the student", c.get(f"{G}/stud").json() is None)
    login(c, "admin@nure.ua", "admin")
    check("…and the alert says so", "🎓 Оцінку знято" in last_event(), last_event())

    second = c.post(D, json={"nick": "stud"}).json()["id"]
    c.put(f"{D}/{second}", json={"grade": 90, "grade_final": True})
    c.put(f"{D}/{did}", json={"grade": 84})
    c.post(f"{D}/{did}/send")
    c.post(f"{D}/{second}/send")
    as_student(c)
    check("two defenses: the grade sent last is the student's", c.get(f"{G}/stud").json()["told"]["grade"] == 90)
    check("lessons' days still read the defenses", c.get("/api/lessons").status_code == 200)

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
