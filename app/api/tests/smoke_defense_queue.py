"""Smoke: the queue to a defense (T448) — the teacher's days, a student's one turn, the order and the guessed time, a defense
started right from the queue; who sees what: the aim — the owner and the teacher only, the game and the labs — the teacher
and an agent, a test student — the test ones, another stream — a row without a name; the night till 06:00 is the day before.
Run from app/api: DB_NAME=python_labs_t448_queue_smoke TG_BOT_TOKEN= uv run python tests/smoke_defense_queue.py"""
import json
import os
import sys
from datetime import UTC, datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.getcwd())
from bson import ObjectId  # noqa: E402
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]

from fastapi.testclient import TestClient  # noqa: E402

import defense_queue  # noqa: E402
import main  # noqa: E402
from bot import defense_alerts  # noqa: E402
from core.config import settings  # noqa: E402

settings.agent_tokens = "claude:tok"
AGENT = {"Authorization": "Bearer tok"}
Q, MINE, DAYS, TURNS, D = "/api/queue", "/api/queue/mine", "/api/queue/days", "/api/queue/turns", "/api/defenses"
TEACHER = {"game", "missed", "labs", "before", "defense"}
AWAY = {"nick": "", "name": "Студент іншого потоку", "group": "", "picture": "", "status": "student", "test": False}
PEOPLE = {"admin": ("admin", "", False), "stud": ("student", "ПЗПІ-25-1", False), "fellow": ("student", "ПЗПІ-25-2", False),
          "away": ("student", "КН-24-1", False), "tester": ("student", "", True), "tester2": ("student", "", True)}
NOWHERE = str(ObjectId())
results, told = [], []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, nick):
    status, group, test = PEOPLE[nick]
    settings.fake_user_email = f"{nick}@nure.ua"
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": f"{nick}@nure.ua"}, {"$set": {"status": status, "group": group, "test": test}})


def kyiv(at: str):
    defense_queue.clock = lambda: datetime.fromisoformat(at).replace(tzinfo=ZoneInfo("Europe/Kyiv")).astimezone(UTC)


async def tell(owner, rows, page=defense_alerts.PAGE, word=""):
    told.append({"to": owner.email, "rows": rows, "page": page, "word": word})


defense_alerts.tell = tell  # the student's own chat — caught here: a dev site keeps quiet anyway


def day(v, date):
    return next((d for d in v["days"] if d["date"] == date), None)


def row(v, nick):
    return next((t for t in v["turns"] if t["student"]["nick"] == nick), None)


def nicks(v):
    return [t["student"]["nick"] for t in v["turns"]]


def events():
    return [e["text"] for e in db.events.find({"kind": "defense"}).sort("_id")]


def seed():
    """stud: a game on a base game, a core card accepted and a card outside the core asked for; lab 1 overdue.
    fellow: an older defense with a grade that may still go up."""
    db.games.insert_one({"slug": "snake", "title": "Змійка", "icon": "🐍"})
    game = db.student_games.insert_one({"owner": "stud@nure.ua", "title": "Моя змійка", "base_game": "snake"}).inserted_id
    for slug, coin, amount, core in (("c1", "gold", 1, True), ("x1", "silver", 2, False)):
        db.tasks.insert_one({"slug": slug, "title": slug, "zone": "z", "subzone": "s", "coin": coin, "amount": amount, "core": core, "status": "active"})
    db.claims.insert_many([{"game": game, "task": "c1", "status": "accepted"}, {"game": game, "task": "x1", "status": "claimed"}])
    db.deadlines.insert_one({"lab": 1, "at": datetime(2026, 10, 1), "groups": []})
    db.defenses.insert_one({"student": "fellow@nure.ua", "grade": 85, "grade_final": False, "started_at": datetime(2026, 12, 1),
                            "ended_at": datetime(2026, 12, 1), "created_at": datetime(2026, 12, 1)})


with TestClient(main.app) as c:
    for nick in PEOPLE:
        login(c, nick)
    seed()
    kyiv("2026-12-16 12:00")

    # — the teacher's days —
    login(c, "admin")
    v = c.post(DAYS, json={"date": "2026-12-17", "start": 18, "end": 23, "text": "  Після пари  "}).json()
    d17 = day(v, "2026-12-17")
    check("a day: the text trimmed, open, not past; today in Kyiv", d17 and d17["text"] == "Після пари" and d17["state"] == "open"
          and not d17["past"] and d17["start"] == 18 and v["today"] == "2026-12-16", v)
    d18 = day(c.post(DAYS, json={"date": "2026-12-18", "state": "hard", "text": "Майже ніяк"}).json(), "2026-12-18")
    d19 = day(c.post(DAYS, json={"date": "2026-12-19", "state": "shut"}).json(), "2026-12-19")
    d20 = day(c.post(DAYS, json={"date": "2026-12-20", "state": "hidden"}).json(), "2026-12-20")
    r = c.post(DAYS, json={"date": "2026-12-17"})
    check("the same date twice → 422 «Цей день уже є.»", r.status_code == 422 and r.json()["detail"] == "Цей день уже є.", r.text)
    check("a past date, a bad date, no date, an unknown state → 422",
          all(c.post(DAYS, json=b).status_code == 422 for b in ({"date": "2026-12-15"}, {"date": "17.12"}, {}, {"date": "2026-12-22", "state": "maybe"})))
    check("hours: past 30, not by half an hour, the end before the start → 422",
          all(c.post(DAYS, json={"date": "2026-12-22"} | b).status_code == 422 for b in ({"start": 31}, {"start": 18.25}, {"start": 20, "end": 18})))
    v = c.put(f"{DAYS}/{d17['id']}", json={"text": "Після другої пари", "end": None}).json()
    check("a day's edit: the fields sent only", day(v, "2026-12-17")["text"] == "Після другої пари" and day(v, "2026-12-17")["end"] is None
          and day(v, "2026-12-17")["start"] == 18, day(v, "2026-12-17"))
    check("a day moved onto another's date → 422", c.put(f"{DAYS}/{d18['id']}", json={"date": "2026-12-17"}).status_code == 422)
    d15 = str(db.defense_days.insert_one({"date": "2026-12-15", "state": "open", "text": "", "created_at": datetime(2026, 12, 1)}).inserted_id)
    check("unknown day → 404", c.put(f"{DAYS}/{NOWHERE}", json={}).status_code == 404 and c.delete(f"{DAYS}/{NOWHERE}").status_code == 404)

    # — students sign up —
    login(c, "stud")
    check("a student: the teacher's routes are closed", c.post(DAYS, json={"date": "2026-12-23"}).status_code == 403
          and c.put(f"{TURNS}/{NOWHERE}", json={}).status_code == 403)
    v = c.get(Q).json()
    check("a student sees the days ahead, not hidden, not past", [d["date"] for d in v["days"]] == ["2026-12-17", "2026-12-18", "2026-12-19"]
          and v["mine"] is None and v["been"] is False and v["turns"] == [], v)
    for name, body, code in (("hidden", {"day": d20["id"]}, 422), ("shut", {"day": d19["id"]}, 422), ("past", {"day": d15}, 422),
                             ("unknown", {"day": NOWHERE}, 404), ("best before start", {"day": d17["id"], "start": 20, "best": 19}, 422),
                             ("start = till", {"day": d17["id"], "start": 20, "till": 20}, 422), ("past 30", {"day": d17["id"], "till": 30.5}, 422),
                             ("not half an hour", {"day": d17["id"], "start": 18.3}, 422)):
        r = c.put(MINE, json=body)
        check(f"sign up: {name} → {code}", r.status_code == code, r.text)
    v = c.put(MINE, json={"day": d17["id"], "start": 18, "best": 19, "good": 21, "till": 23, "note": "  пропустіть першим <b>  ", "aim": "SECRET-AIM-1"}).json()
    me = row(v, "stud")
    check("signed up: mine, the note trimmed, own aim, no teacher's fields", v["mine"] == me["id"] and me["note"] == "пропустіть першим <b>"
          and me["aim"] == "SECRET-AIM-1" and me["mine"] and me["live"] is None and me["at"] is None and not TEACHER & me.keys(), me)
    e = events()
    check("the teacher's line 🟢: day, time, the note quoted, no aim", len(e) == 1 and e[0].startswith("🟢") and "📅 чт, 17.12" in e[0]
          and "з 18:00 · краще з 19:00 · добре б до 21:00 · найпізніше до 23:00" in e[0] and "&lt;b&gt;" in e[0] and "SECRET" not in e[0], e)
    login(c, "fellow")
    v = c.put(MINE, json={"day": d17["id"], "note": "x" * 400, "aim": "SECRET-AIM-2"}).json()
    check("a note is cut at 300", len(row(v, "fellow")["note"]) == 300)
    login(c, "away")
    check("the hard day is free to pick", c.put(MINE, json={"day": d18["id"], "start": 20}).status_code == 200)
    login(c, "tester")
    c.put(MINE, json={"day": d17["id"], "till": 25.5})
    login(c, "tester2")
    c.put(MINE, json={"day": d17["id"]})

    # — who sees what —
    login(c, "fellow")
    v = c.get(Q).json()
    anon = next((t for t in v["turns"] if t["day"] == d18["id"]), {})
    check("a fellow: the real students only, another stream without a name", nicks(v) == ["stud", "fellow", ""] and anon.get("student") == AWAY, v["turns"])
    check("a fellow: no one's aim but own, no teacher's fields anywhere", "aim" not in row(v, "stud") and row(v, "fellow")["aim"] == "SECRET-AIM-2"
          and "SECRET-AIM-1" not in json.dumps(v) and all(not TEACHER & t.keys() for t in v["turns"]))
    login(c, "tester")
    v = c.get(Q).json()
    check("a test student: the test ones by name, a real one beyond the lists — without", row(v, "tester2") and row(v, "tester2")["student"]["test"]
          and [t["student"]["name"] for t in v["turns"]][:1] == ["Студент іншого потоку"] and "SECRET" not in json.dumps(v), v["turns"])
    login(c, "admin")
    v = c.get(Q).json()
    s = row(v, "stud")
    check("the teacher: every day ahead, the hidden one too", [d["date"] for d in v["days"]] == ["2026-12-17", "2026-12-18", "2026-12-19", "2026-12-20"])
    check("the teacher: everyone, by day then order, with the aims", nicks(v) == ["stud", "fellow", "tester", "tester2", "away"]
          and s["aim"] == "SECRET-AIM-1" and all(TEACHER <= t.keys() and "aim" in t for t in v["turns"]), nicks(v))
    check("the game: all claimed and accepted apart, the grade with no ceiling", s["game"] == {
        "title": "Моя змійка", "icon": "🐍", "wood": 32, "wood_accepted": 16, "coins": {"gold": 1, "silver": 2}, "coins_accepted": {"gold": 1},
        "grade": 63.0, "grade_accepted": 58.0, "claims": 2, "waiting": 1}, s["game"])
    check("the labs: the deadline's verdict, missed", s["labs"]["1"] == "no" and len(s["labs"]) == settings.labs and s["missed"] == 1
          and s["before"] is None and s["defense"] is None, s)
    check("before: the newest grade; no game — null", row(v, "fellow")["before"] == {"grade": 85, "final": False, "wish": ""}
          and row(v, "fellow")["game"] is None, row(v, "fellow"))
    v = c.get(Q, headers=AGENT).json()
    check("an agent: the teacher's view without the aims", nicks(v) == ["stud", "fellow", "tester", "tester2", "away"]
          and all(TEACHER <= t.keys() and "aim" not in t for t in v["turns"]) and "SECRET" not in json.dumps(v))

    # — a student changes the turn —
    login(c, "stud")
    n = len(events())
    c.put(MINE, json={"day": d17["id"], "start": 18, "best": 19, "good": 21, "till": 23, "note": "пропустіть першим <b>", "aim": "SECRET-AIM-1b"})
    check("only the aim changed — no line to the teacher", len(events()) == n)
    c.put(MINE, json={"day": d17["id"], "start": 18, "till": 24, "note": "пропустіть першим"})
    check("another time → 🟠", len(events()) == n + 1 and events()[-1].startswith("🟠") and "найпізніше до 00:00" in events()[-1], events()[-1:])
    login(c, "admin")
    sid = s["id"]
    n, k = len(events()), len(told)
    v = c.put(f"{TURNS}/{sid}", json={"at": 21}).json()
    check("the guessed time: set, nobody told", row(v, "stud")["at"] == 21 and len(events()) == n and len(told) == k)
    check("a guess past 30 → 422, an unknown turn → 404, a bad id → 422",
          c.put(f"{TURNS}/{sid}", json={"at": 31}).status_code == 422 and c.put(f"{TURNS}/{NOWHERE}", json={"at": 20}).status_code == 404
          and c.put(f"{TURNS}/zzz", json={"at": 20}).status_code == 422)
    login(c, "stud")
    v = c.put(MINE, json={"day": d18["id"], "start": 18}).json()
    check("moved to another day: the end of its queue, the guess gone",
          [t["student"]["nick"] for t in v["turns"] if t["day"] == d18["id"]] == ["", "stud"] and row(v, "stud")["at"] is None, v["turns"])
    check("the teacher hears of the other day", events()[-1].startswith("🟠") and "📅 пт, 18.12 (був чт, 17.12)" in events()[-1], events()[-1:])
    check("a shut day is not for a new pick", c.put(MINE, json={"day": d19["id"]}).status_code == 422)

    # — the teacher moves, orders, drops —
    login(c, "admin")
    k = len(told)
    v = c.put(f"{TURNS}/{sid}", json={"day": d19["id"]}).json()
    check("moved by the teacher to a shut day; the student is told", row(v, "stud")["day"] == d19["id"] and len(told) == k + 1
          and told[-1]["to"] == "stud@nure.ua" and "перенесено: пт, 18.12 → сб, 19.12" in told[-1]["rows"][0] and told[-1]["page"] == "/defenses", told[-1:])
    login(c, "stud")
    check("on one's own shut day the time may change", c.put(MINE, json={"day": d19["id"], "start": 19}).status_code == 200)
    login(c, "admin")
    v = c.put(f"{TURNS}/{sid}", json={"day": d20["id"], "at": 19}).json()
    check("to a hidden day with a guess sent along", row(v, "stud")["day"] == d20["id"] and row(v, "stud")["at"] == 19)
    login(c, "stud")
    v = c.get(Q).json()
    check("a student sees own hidden day as it is", day(v, "2026-12-20") and day(v, "2026-12-20")["state"] == "hidden" and row(v, "stud"))
    check("the hidden day is not for a change of hours", c.put(MINE, json={"day": d20["id"]}).status_code == 422)
    login(c, "admin")
    check("not to a past day", c.put(f"{TURNS}/{sid}", json={"day": d15}).status_code == 422)
    c.put(f"{TURNS}/{sid}", json={"day": d17["id"]})
    ids = {t["student"]["nick"]: t["id"] for t in c.get(Q).json()["turns"]}
    n = len(events())
    v = c.put(f"{DAYS}/{d17['id']}/order", json={"ids": [ids["tester2"], "bogus", NOWHERE, ids["fellow"]]}).json()
    check("the order: the named first, the rest after as they were", [t["student"]["nick"] for t in v["turns"] if t["day"] == d17["id"]]
          == ["tester2", "fellow", "tester", "stud"], nicks(v))
    check("the order and the guesses: no lines, no history of the places", len(events()) == n
          and db.history.count_documents({"coll": "defense_turns", "changes.order.old": {"$ne": None}, "changes.order": {"$exists": True}}) == 0)
    r = c.delete(f"{DAYS}/{d17['id']}")
    check("a day somebody waits on is not deleted", r.status_code == 422 and "записано: 4" in r.json()["detail"], r.text)

    # — the night after a day is still that day —
    kyiv("2026-12-18 05:59")
    check("05:59 — still yesterday", defense_queue.today() == "2026-12-17")
    kyiv("2026-12-18 06:00")
    check("06:00 — the next day", defense_queue.today() == "2026-12-18")
    v = c.get(Q).json()
    check("the teacher: a past day with turns left stays, marked past", day(v, "2026-12-17")["past"] and not day(v, "2026-12-15")
          and nicks(v)[:4] == ["tester2", "fellow", "tester", "stud"], v["days"])
    login(c, "tester")
    v = c.get(Q).json()
    check("a student: own past day stays, the others on it do not", day(v, "2026-12-17")["past"] and nicks(v) == ["tester", ""], nicks(v))
    check("«обери інший день»: the past one is not for a change", c.put(MINE, json={"day": d17["id"]}).status_code == 422)
    login(c, "away")
    v = c.get(Q).json()
    check("another's past day is gone for a student", not day(v, "2026-12-17") and nicks(v) == ["away"], v)
    kyiv("2026-12-16 12:00")

    # — a defense from the queue —
    login(c, "admin")
    did = c.post(f"{TURNS}/{ids['fellow']}/start").json()["defense"]
    made = db.defenses.find_one({"_id": ObjectId(did)})
    check("started from the queue: a new online defense, no labs, the teacher's", made["started_at"] and made["kind"] == "online" and made["labs"] == []
          and made["by"] == "admin@nure.ua" and db.history.count_documents({"coll": "defenses", "doc_id": ObjectId(did)}) == 1, made)
    v = c.get(Q).json()
    check("the teacher sees it going and its defense", row(v, "fellow")["live"] and row(v, "fellow")["defense"] == did, row(v, "fellow"))
    login(c, "fellow")
    v = c.get(Q).json()
    check("the student sees own turn going, no defense id", row(v, "fellow")["live"] and "defense" not in row(v, "fellow"))
    check("while it goes the turn does not change", c.put(MINE, json={"day": d18["id"]}).json().get("detail") == "Захист уже йде — запис не змінити."
          and c.delete(MINE).status_code == 422)
    login(c, "admin")
    check("nor does the teacher move or drop it — a guess is fine", c.delete(f"{TURNS}/{ids['fellow']}").status_code == 422
          and c.put(f"{TURNS}/{ids['fellow']}", json={"day": d18["id"]}).status_code == 422
          and c.put(f"{TURNS}/{ids['fellow']}", json={"at": 20}).status_code == 200)
    page = c.get(f"{D}/{did}").json()
    check("the defense's page: the turn it started from, the aim too", page["turn"] == {
        "date": "2026-12-17", "start": None, "best": None, "good": None, "till": None, "note": "x" * 300, "aim": "SECRET-AIM-2", "at": 20}, page.get("turn"))
    check("an agent's page has no turn", "turn" not in c.get(f"{D}/{did}", headers=AGENT).json())
    check("a page of a defense not from the queue: turn null", c.get(f"{D}/{db.defenses.find_one({'grade': 85})['_id']}").json()["turn"] is None)
    c.put(f"{D}/{did}", json={"ended_at": datetime.now(UTC).isoformat()})
    v = c.get(Q).json()
    check("ended — the turn has left the queue", not row(v, "fellow"))
    check("a turn that left is not there any more", c.put(f"{TURNS}/{ids['fellow']}", json={"at": 20}).status_code == 404
          and c.post(f"{TURNS}/{ids['fellow']}/start").status_code == 404)
    login(c, "fellow")
    v = c.get(Q).json()
    check("…and gone for the student, who may sign up anew", v["mine"] is None and v["been"] is True
          and c.put(MINE, json={"day": d18["id"]}).status_code == 200 and db.defense_turns.count_documents({"student": "fellow@nure.ua"}) == 2)

    login(c, "admin")
    planned = c.post(D, json={"nick": "tester", "start": False}).json()["id"]
    v = c.get(Q).json()
    check("a defense by the search is tied to the turn that waits", row(v, "tester")["defense"] == planned and row(v, "tester")["live"] is None)
    check("the start takes the planned one and starts it", c.post(f"{TURNS}/{ids['tester']}/start").json()["defense"] == planned
          and db.defenses.find_one({"_id": ObjectId(planned)})["started_at"])
    c.post(D, json={"nick": "tester"})
    check("another defense does not take a turn already tied", row(c.get(Q).json(), "tester")["defense"] == planned
          and db.defenses.count_documents({"student": "tester@nure.ua"}) == 2)
    loose = str(db.defenses.insert_one({"student": "tester2@nure.ua", "created_at": datetime(2026, 12, 10)}).inserted_id)
    check("the start takes the student's defense not ended, though not tied", c.post(f"{TURNS}/{ids['tester2']}/start").json()["defense"] == loose
          and db.defenses.find_one({"_id": ObjectId(loose)})["started_at"] and db.defenses.count_documents({"student": "tester2@nure.ua"}) == 1)
    away = next(t for t in c.get(Q).json()["turns"] if t["student"]["nick"] == "away")
    gone = c.post(D, json={"nick": "away", "start": False}).json()["id"]
    c.delete(f"{D}/{gone}")
    check("a deleted defense — the turn waits again", next(t for t in c.get(Q).json()["turns"] if t["id"] == away["id"])["defense"] is None)

    # — the teacher is not in the queue; looking as a student —
    check("the teacher does not sign up", c.put(MINE, json={"day": d18["id"]}).status_code == 403 and c.delete(MINE).status_code == 404)
    c.post("/api/me/as/stud")
    v = c.get(Q).json()
    check("as a real student: the student's view, no changes", v["mine"] == sid and all(not TEACHER & t.keys() for t in v["turns"])
          and c.put(MINE, json={"day": d18["id"]}).status_code == 403)
    c.delete("/api/me/as")

    # — dropped —
    k = len(told)
    v = c.delete(f"{TURNS}/{sid}").json()
    check("the teacher drops a turn; the student is told", not row(v, "stud") and len(told) == k + 1 and "прибрано" in told[-1]["rows"][0], told[-1:])
    login(c, "away")
    v = c.delete(MINE).json()
    check("the student drops own turn → 🔴", v["mine"] is None and events()[-1].startswith("🔴") and c.delete(MINE).status_code == 404, events()[-1:])
    login(c, "admin")
    v = c.post(DAYS, json={"date": "2026-12-21"}).json()
    d21 = day(v, "2026-12-21")["id"]
    login(c, "stud")
    turn = c.put(MINE, json={"day": d21}).json()["mine"]
    login(c, "admin")
    sd = c.post(f"{TURNS}/{turn}/start").json()["defense"]
    c.put(f"{D}/{sd}", json={"ended_at": datetime.now(UTC).isoformat()})
    check("a day with only the turns that left is deleted; so is an empty past one",
          c.delete(f"{DAYS}/{d21}").status_code == 200 and c.delete(f"{DAYS}/{d15}").status_code == 200)

    check("the aim never left the teacher: no line, no message to a student", all("SECRET" not in e for e in events())
          and "SECRET" not in json.dumps(told))

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
