"""Smoke: the grade for the labs on the student's page (T545) — the number of the teacher's table, what it is made of, what a
defense would change; the lecturer's tests never leave; nobody else's grade.
Run from app/api: DB_NAME=python_labs_labs_grade_smoke TG_BOT_TOKEN= uv run python tests/smoke_labs_grade.py"""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from labs_grade import card  # noqa: E402

URL = "/api/grades/stud/labs"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status="student"):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-3", "stream": "pzpi-25"}})


def facts(coins, cap, calc, delta, was, how="up", lab=0, missed=()):
    """What T541 writes; `lab` 0 — the same as the count, None — a defense only meant."""
    return {"dl-bare": coins, "dl-cap": cap, "fin-calc": calc, "fin-delta": delta, "fin-was": was, "fin-how": how, "fin-test": 41,
            "fin-lab": calc if lab == 0 else lab, **{f"dl-sum.{n}": "late" if n in missed else "ok" for n in (1, 2, 3, 4)}}


def put(values):
    mongo[DB].field_values.delete_many({})
    for column, value in values.items():
        key, _, lab = column.partition(".")
        if value is not None:
            mongo[DB].field_values.insert_one({"user": "stud@nure.ua", "field": key, "lab": int(lab or 0), "value": value, "by": "claude", "at": datetime(2026, 12, 28, 9, 47)})


x = card(facts(85, 100, 89, 4, "захист 85"))
check("after a defense: from the teacher's grade, no ways", (x["grade"], x["base"], x["balance"], x["defended"], x["ways"]) == (89, 85, 4, True, []), x)
x = card(facts(83, 79, 79, 0, "було 79", "same", missed=(2, 3, 4)))
check("async held, a minus the spare coins covered", (x["grade"], x["base"], x["balance"], x["missed"], x["way"], x["ways"]) == (79, 79, -2, [2, 3, 4], "async", []), x)
x = card(facts(82, 100, 86, 4, "⚠️ було 82", "plan", lab=None))
check("only meant: now by the demo, an async one lifts it, an online one is over", (x["grade"], x["cap"], x["base"]) == (73, 69, 69)
      and x["ways"] == [{"way": "async", "grade": 83}] and not x["nodemo"], x)
x = card(facts(82, 100, 86, 4, "⚠️ було 82", "plan", lab=None), demo=False)
check("no demo: 60, the count stays for the rows, the demo is the first way", (x["grade"], x["count"], x["nodemo"]) == (60, 73, True)
      and x["ways"] == [{"way": "demo", "grade": 73}, {"way": "async", "grade": 83}], x)
x = card(facts(62, 69, 66, 4, "було 62"), demo=False)
check("no demo, few coins: the demo alone is promised", x["grade"] == 60 and x["ways"] == [{"way": "demo", "grade": 66}], x)
x = card(facts(51, 69, 53, 2, "було 51", missed=(4,)), demo=False)
check("no demo, under 60: the number is the count's", (x["grade"], x["nodemo"], x["ways"]) == (53, False, []), x)
x = card(facts(83, 79, 83, 4, "було 79"), demo=False)
check("no demo, an async defense held: the number stands", (x["grade"], x["nodemo"], x["ways"]) == (83, False, []), x)
x = card(facts(76, 69, 73, 4, "було 69"))
check("no defense: the async one would give more", x["grade"] == 73 and x["ways"] == [{"way": "async", "grade": 80}], x)
check("no defense, few coins: nothing to promise", card(facts(62, 69, 66, 4, "було 62"))["ways"] == [])
check("60 once reached is kept", card(facts(61, 69, 60, -1, "було 61", "down", missed=(1, 2, 3, 4)))["grade"] == 60)
x = card(facts(76, 69, 73, 4, "було 69", lab=78))
check("the teacher's word by hand stands over the count", (x["grade"], x["count"], x["word"], x["ways"]) == (78, 73, True, []), x)
x = card(facts(76, 69, 73, 4, "було 69", missed=(1,)))
check("the facts moved on: the number alone", x["grade"] == 73 and "base" not in x and x["ways"] == [], x)
check("…and none that stands on a defense only meant", card(facts(82, 100, 86, 4, "⚠️ було 82", "plan", lab=None, missed=(1,))) is None)
check("no grade yet", card({"dl-sum.1": "ok", "fin-test": 41}) is None)

with TestClient(main.app) as c:
    login(c, "mate@nure.ua")
    login(c, "stud@nure.ua")
    check("null before the count", c.get(URL).json() is None)
    put(facts(76, 69, 73, 4, "було 69") | {"fin-say": "молодець"})
    r = c.get(URL).json()
    check("no demo video: 60, and what the demo gives", (r["grade"], r["ways"][0]) == (60, {"way": "demo", "grade": 73}), r)
    game = mongo[DB].student_games.insert_one({"owner": "stud@nure.ua", "title": "гра"}).inserted_id
    video = mongo[DB].videos.insert_one({"game": game, "slot": "demo4", "versions": []}).inserted_id
    check("a demo without a link is none", c.get(URL).json()["grade"] == 60)
    mongo[DB].videos.update_one({"_id": video}, {"$set": {"versions": [{"link": "https://youtu.be/x", "at": "2026-12-20", "by": "stud@nure.ua"}]}})
    r = c.get(URL)
    check("the student's own, with the date and the teacher's line", r.json()["grade"] == 73 and r.json()["at"].startswith("2026-12-28") and r.json()["held"] == ""
          and r.json()["say"] == "молодець", r.text)
    check("the tests stay with the teacher", "41" not in r.text and "test" not in r.text, r.text)
    login(c, "mate@nure.ua")
    check("a fellow student reads nobody's grade", c.get(URL).status_code == 404)
    login(c, "admin@nure.ua", "admin")
    check("the teacher sees the same", c.get(URL).json() == r.json())
    tape = mongo[DB].videos.insert_one({"game": game, "slot": "defense1", "versions": [{"link": "https://youtu.be/y", "at": datetime(2026, 12, 28, 12), "by": "stud@nure.ua"}]}).inserted_id
    check("a defense video after the count is seen", c.get(URL).json()["held"] == "record")
    put(facts(62, 69, 66, 4, "було 62"))
    r = c.get(URL).json()
    check("…with few coins too, where it lifts nothing", (r["held"], r["ways"]) == ("record", []), r)
    put(facts(76, 79, 80, 4, "було 76"))
    check("a defense the count knew is no news", c.get(URL).json()["held"] == "")
    mongo[DB].videos.delete_one({"_id": tape})

mongo.drop_database(DB)
print(f"{sum(results)}/{len(results)}")
sys.exit(not all(results))
