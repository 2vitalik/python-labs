"""Smoke: the first hand-in of the answer line (T483) — a file brought over from Telegram later does not make the student later:
the lateness of /table, «Моя лаба», the card freed, `line_at` filled out of history at the API's start. Made-up data.
Run from sites/ods/api: DB_NAME=ods_t483_first_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python tests/smoke_first.py"""
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path[:0] = [os.getcwd(), str(Path(__file__).parent)]
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]
os.environ["LAB_GATES"] = ""
results = []
NOW = datetime.now(ZoneInfo("Europe/Kyiv")).replace(hour=12, minute=0, second=0, microsecond=0).astimezone(timezone.utc).replace(tzinfo=None)
DUE = 30  # days ago


def check(name, cond, extra=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def ago(days):
    return NOW - timedelta(days=days)


from fastapi.testclient import TestClient  # noqa: E402

import lab_first  # noqa: E402
import main  # noqa: E402
import nb_fixture as fx  # noqa: E402
from core.config import settings  # noqa: E402
from core.models.history import record  # noqa: E402
from core.models.user import User  # noqa: E402
from lab_line import attempt  # noqa: E402
from lab_store import store  # noqa: E402
from models.lab import LabVariant  # noqa: E402

KEY = {"x": {"value": 2, "step": 0, "traps": []}, "y": {"value": 3, "step": 0, "traps": []}}
WHO = {n: f"s{n}@nure.ua" for n in range(1, 7)}


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "КН-1", "last_name": email[:2]}})


def card(n):
    return db.variants.find_one({"lab": 1, "vid": f"КН-1-{n:02d}"})


async def line(n, days, x=2):
    """The line pasted on «Моя лаба» `days` ago."""
    v = await LabVariant.find_one(LabVariant.lab == 1, LabVariant.vid == f"КН-1-{n:02d}")
    fields, note = attempt(v, f"LAB1 {v.vid} x={x} y=3", ago(days))
    await record(v, fields, actor=v.student, note=note)


async def file(n, days):
    """The file of a message written `days` ago, forwarded to the bot."""
    user = await User.find_one(User.email == WHO[n])
    await store(1, user, "lab1.ipynb", fx.notebook(fx.student(f"КН-1-{n:02d}", 1)), at=ago(days), via="telegram", by="admin@nure.ua")


# a card checked before the update: the API's start fills it by itself
old = db.variants.insert_one({"lab": 2, "vid": "КН-1-01", "group": "КН-1", "n": 1, "card": "", "answers": KEY, "student": WHO[1], "attempts": 2, "checked_at": ago(3)}).inserted_id
db.history.insert_many([{"coll": "variants", "doc_id": old, "actor": WHO[1], "at": ago(d), "changes": {"checked_at": {"old": None, "new": ago(d)}}, "note": ""} for d in (8, 3)])

with TestClient(main.app) as c:
    for _ in range(100):
        if db.variants.find_one({"_id": old}).get("line_at"):
            break
        time.sleep(0.05)
    check("filled at the API's start: the first of two lines", db.variants.find_one({"_id": old}).get("line_at") == ago(8), db.variants.find_one({"_id": old}))
    db.variants.insert_many([{"lab": 1, "vid": f"КН-1-{n:02d}", "group": "КН-1", "n": n, "card": "", "answers": KEY, "student": e} for n, e in WHO.items()])
    for e in WHO.values():
        login(c, e, "student")
    login(c, "admin@nure.ua", "admin")
    db.deadlines.insert_one({"lab": 1, "at": ago(DUE), "groups": [], "created_at": ago(60)})
    do = c.portal.call

    do(line, 1, 29), do(file, 1, 3)   # a day late, the file much later
    do(line, 2, 32), do(file, 2, 3)   # in time, a late file
    do(line, 3, 25), do(line, 3, 5, 5)  # five days late, a redo
    do(line, 4, 28), do(file, 4, 31)  # the message brought over later is the earlier one
    do(file, 5, 27)                   # the file only
    row = {r["email"]: r["variants"]["1"] for r in c.get("/api/table").json()["rows"]}
    late = {n: (row[e].get("late_days"), row[e].get("late_open")) for n, e in WHO.items()}
    check("a line a day late, then the file → 1 day, not 27", late[1] == (1, False), late)
    check("…both times are kept: the first and the last", (card(1)["line_at"], card(1)["checked_at"]) == (ago(29), ago(3)), card(1))
    check("a line in time, then a late file → on time", late[2] == (None, None), late)
    check("a line and a redo → by the first", late[3] == (5, False) and card(3)["attempts"] == 2, late)
    check("an earlier message brought over later → the earlier time, the card's last line stays", late[4] == (None, None)
          and (card(4)["line_at"], card(4)["checked_at"]) == (ago(31), ago(28)), (late, card(4)))
    check("the file only → by the file; nothing at all → the days till now", late[5] == (3, False) and late[6] == (30, True), late)
    check("the row carries the first time", row[WHO[1]]["line_at"][:16] == ago(29).isoformat()[:16], row[WHO[1]])

    def my(n):
        settings.fake_user_email = WHO[n]
        c.get("/api/auth/dev-login")
        return c.get("/api/variants/1/my").json()
    m = {n: (my(n)["late"], my(n)["in_time"]) for n in (1, 2, 3)}
    check("MY: late with nothing in time · the first in time, the last late · late", m == {1: (True, False), 2: (True, True), 3: (True, False)}, m)

    # cards checked before `line_at` was kept: out of history; no history — by the last line; freed — nothing of the past
    login(c, "admin@nure.ua", "admin")
    c.put("/api/variants/1/results/КН-1-03", json={"student": ""})
    check("a freed card forgets both", (card(3)["line_at"], card(3)["checked_at"]) == (None, None), card(3))
    c.put("/api/variants/1/results/КН-1-03", json={"student": WHO[3]})
    do(line, 3, 4), do(line, 3, 2)
    db.variants.update_one({"lab": 1, "vid": "КН-1-06"}, {"$set": {"checked_at": ago(9), "attempts": 2}})
    db.variants.update_many({}, {"$unset": {"line_at": ""}})
    do(lab_first.fill)
    got = {n: card(n).get("line_at") for n in WHO}
    check("filled: the first of history", (got[1], got[2], got[5]) == (ago(29), ago(32), ago(27)), got)
    check("filled: a card freed since — by its new holder's first line", got[3] == ago(4), got)
    check("filled: no history — the last line", got[6] == ago(9), got)

mongo.drop_database(DB)
print(f"\n{sum(ok for _, ok in results)}/{len(results)} PASS")
sys.exit(not all(ok for _, ok in results))
