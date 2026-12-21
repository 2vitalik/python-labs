"""Smoke: the deadline a student is held to (T458) — the later of their extension and the lab's (or the group's) deadline.
A table of effective() itself, then the same cases through /api/labs and /api/table: the date, the cell, the verdict,
the window of the next lab. Run from a site's api folder:
DB_NAME=<db>_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_deadline_later.py"""
import os
import sys
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace as NS

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)
db = MongoClient()[DB]
from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from core.labs import effective, extended  # noqa: E402

ADMIN = "admin@nure.ua"
settings.admin_emails, settings.tg_bot_token, settings.fake_user_email, settings.labs = ADMIN, "", ADMIN, 4
D, NOW = datetime(2026, 10, 20, 21, 59), datetime.now(timezone.utc).replace(tzinfo=None)
at = lambda hours: D + timedelta(hours=hours)  # noqa: E731
SOON, LATER, FAR = NOW + timedelta(days=3), NOW + timedelta(days=30), NOW + timedelta(days=40)
G1, G2 = "ПЗПІ-25-1", "ПЗПІ-25-2"  # G2 has its own deadline of lab 1: two days later
SIX = ["done"] * 6
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def utc(d):
    return d.replace(tzinfo=timezone.utc) if d else None


# effective() and extended() alone: (extension, the lab's deadline) → (the date in force, is it the student's own)
mark = lambda until=None, open=False: NS(until=until, open=open)  # noqa: E731
base = lambda d: NS(at=d)  # noqa: E731
for name, m, b, want in (
    ("only the common deadline", None, base(D), (D, False)),
    ("own later → own", mark(at(48)), base(D), (at(48), True)),
    ("own earlier → the common one (the bug: was own)", mark(at(-24)), base(D), (D, False)),
    ("own on the very moment → the common one, not «extended»", mark(D), base(D), (D, False)),
    ("own without a common deadline → own", mark(at(100)), None, (at(100), True)),
    ("open, no date → the common one (the caller reads open)", mark(open=True), base(D), (D, False)),
    ("neither → none", None, None, (None, False)),
):
    got = effective(m, b), extended(m, b)
    check(f"effective: {name}", got == (utc(want[0]), want[1]), got)

# nick → group, commits (hours from D), the teacher's marks by lab, the agent's review of lab 1 (verdict at the cut, at the head);
# want: lab → (due, base, state, case)
CASES = {
    "common": dict(commits=[-30], want={1: (D, D, "check", "unreviewed")}),
    "later": dict(commits=[-30, 24], marks={1: {"until": at(48)}, 3: {"until": FAR}},
                  want={1: (at(48), D, "check", "unreviewed"), 3: (FAR, LATER, "wait", "ext_run")}),
    # extended to the 10th, then the deadline for everyone moved to the 11th: the 11th, the commit of the 10.5th in time
    "earlier": dict(commits=[-10, 100], marks={1: {"until": at(-24)}, 3: {"until": SOON}},
                    want={1: (D, D, "check", "unreviewed"), 3: (LATER, LATER, "wait", "ahead")}),
    # …and the agent's review was cut at the 10th: done at the head, the head before the 11th — «так»
    "cut": dict(commits=[-60, -10], marks={1: {"until": at(-24)}}, review=("none", "done"), want={1: (D, D, "late", "ontime")}),
    "own": dict(commits=[-30], marks={4: {"until": at(100)}}, want={4: (at(100), None, "check", "unreviewed")}),
    "open": dict(commits=[-30], marks={1: {"open": True}}, want={1: (D, D, "open", "ext_open")}),
    "grp": dict(group=G2, commits=[-30], want={1: (at(48), at(48), "check", "unreviewed")}),
    "grp_earlier": dict(group=G2, commits=[-30], marks={1: {"until": at(24)}}, want={1: (at(48), at(48), "check", "unreviewed")}),
    "grp_later": dict(group=G2, commits=[-30], marks={1: {"until": at(72)}}, want={1: (at(72), at(48), "check", "unreviewed")}),
}

for i, (nick, c) in enumerate(CASES.items()):
    email, shas = f"{nick}@nure.ua", [f"{nick}c{k}" for k in range(len(c["commits"]))]
    db.users.insert_one({"email": email, "name": nick, "status": "student", "last_name": nick.title(), "first_name": "X", "patronymic": "", "picture": "",
                         "group": c.get("group", G1), "test": False, "github": f"https://github.com/{nick}/game", "tg_username": "", "aliases": [],
                         "tg_token": "", "tg_chat_id": 100 + i, "tg_linked_at": at(-200), "first_seen_at": at(-300)})
    db.repos.insert_one({"user": email, "url": "u", "ok": True, "error": "", "branch": "main", "head": shas[-1], "pulled_at": NOW, "by": "",
                         "commits": [{"sha": s, "at": at(h), "author": nick, "msg": "m", "files": 1, "add": 10, "rm": 0} for s, h in zip(shas, c["commits"])]})
    for lab, m in c.get("marks", {}).items():
        db.lab_marks.insert_one({"user": email, "lab": lab, "until": None, "open": False, "reason": "", "met": None, "grace": False, "note": "",
                                 "asked": False, "asked_for": "", "by": ADMIN, "at": NOW} | m)
    if "review" in c:
        db.reviews.insert_one({"user": email, "lab": 1, "commit": shas[0], "verdict": c["review"][0], "head": shas[-1], "head_verdict": c["review"][1],
                               "kind": "game", "required": SIX, "summary": "", "report": "", "profile": {}, "by": "", "at": NOW})
db.deadlines.insert_many([{"lab": 1, "at": D, "groups": [], "created_at": NOW}, {"lab": 1, "at": at(48), "groups": [G2], "created_at": NOW},
                          {"lab": 2, "at": at(240), "groups": [], "created_at": NOW}, {"lab": 3, "at": LATER, "groups": [], "created_at": NOW}])


def moment(iso):
    return datetime.fromisoformat(iso).astimezone(timezone.utc).replace(tzinfo=None, second=0, microsecond=0) if iso else None


minute = lambda d: d.replace(second=0, microsecond=0) if d else None  # noqa: E731

with TestClient(main.app) as c:
    c.get("/api/auth/dev-login", follow_redirects=False)
    cells = {r["nick"]: r["cells"] for r in c.get("/api/labs").json()["rows"]}
    cases = {r["nick"]: r["labs"] for r in c.get("/api/table").json()["rows"]}
    for nick, spec in CASES.items():
        for lab, (due, base_at, st, code) in spec["want"].items():
            cell, case = cells[nick][str(lab)], cases[nick][str(lab)]["case"]
            got = moment(cell["due"]), moment(cell["base"]), cell["state"], case["code"]
            check(f"{nick}, lab {lab}: due · base · {st} · {code}", got == (minute(due), minute(base_at), st, code), got)
    window = cells["earlier"]["2"]["facts"]
    check("earlier: lab 2's window opens at the common deadline of lab 1, not at the shorter extension",
          (window["before"], window["window"]) == (2, 1), window)
    card = c.get("/api/students/earlier/labs").json()["labs"][0]
    check("the student's card says the same", moment(card["due"]) == D and card["mark"]["until"] and card["case"]["code"] == "unreviewed", card)
    r = c.put("/api/students/earlier/labs/1", json={"until": at(48).isoformat() + "Z"}).json()
    check("the extension moved past the common deadline → it is in force again", moment(r["due"]) == at(48) and moment(r["base"]) == D, r)

print(f"\n{sum(results)}/{len(results)}")
MongoClient().drop_database(DB)
sys.exit(0 if all(results) else 1)
