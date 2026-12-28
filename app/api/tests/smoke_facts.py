"""Smoke: the facts of a student in the teacher's table (T459) — the defense held (online, at a lesson, a video), when, how
many and how long; the turn in the queue; the way: the fact, else the queue, else the plan; «загубився» and its reasons; the chat in
Telegram — how many lines, the first, the last, the gap before the bot; the async defense moved (T512); a student's own list carries
none of it; the view.
Run from app/api: DB_NAME=python_labs_t459_facts_smoke TG_BOT_TOKEN= uv run python tests/smoke_facts.py"""
import os
import sys
from datetime import UTC, datetime, timedelta

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]

from core.config import settings
from fastapi.testclient import TestClient

import defense_queue
import main

NOW = datetime.now(UTC).replace(tzinfo=None)
DAY = lambda n: (datetime.fromisoformat(defense_queue.today()) + timedelta(days=n)).date().isoformat()
ago = lambda days: NOW - timedelta(days=days)
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def student(nick, seen=1, **more):
    """A student made straight in the base: seen `seen` days ago (None — never), the bot, GitHub, a game by `more`."""
    at = ago(seen) if seen is not None else None
    db.users.insert_one({"email": f"{nick}@nure.ua", "name": nick, "status": "student", "group": "ПЗПІ-25-1", "stream": "ПЗПІ-25",
                         "first_seen_at": at, "last_seen_at": at, "tg_chat_id": more.get("tg"), "tg_linked_at": more.get("linked"),
                         "github": more.get("github", "x"), "test": False, "created_at": ago(90)})
    if more.get("game", True):
        return db.student_games.insert_one({"owner": f"{nick}@nure.ua", "title": f"гра {nick}", "defense": more.get("plan", ""),
                                            "created_at": ago(60)}).inserted_id


def defense(nick, kind, days, ended=True, mins=60, started=True):
    start = ago(days)
    return db.defenses.insert_one({"student": f"{nick}@nure.ua", "kind": kind, "started_at": start if started else None,
                                   "ended_at": start + timedelta(minutes=mins) if ended else None, "labs": [1, 2, 3, 4], "created_at": start}).inserted_id


def video(game, slot, days, links=1):
    db.videos.insert_one({"game": game, "slot": slot, "versions": [{"link": f"https://youtu.be/{slot}{i}", "note": "", "at": ago(days - i), "by": ""}
                                                                    for i in range(links)], "status": "claimed", "need": "", "created_at": ago(days)})


def turn(nick, day, d=None):
    found = db.defense_days.find_one({"date": day}) or {"_id": db.defense_days.insert_one({"date": day, "state": "open", "created_at": NOW}).inserted_id}
    db.defense_turns.insert_one({"student": f"{nick}@nure.ua", "day": found["_id"], "at": 19.5, "defense": d, "order": 0, "created_at": NOW})


def line(nick, days, chat, kind="", user=None, from_id=None):
    db.messages.insert_one({"dir": "in", "chat_id": chat, "chat_type": "business", "from_id": from_id, "user": user if user is not None else f"{nick}@nure.ua",
                            "text": "привіт", "kind": kind, "about": f"{nick}@nure.ua" if kind == "import" else "", "at": ago(days)})


def mark(nick, lab, **said):
    db.lab_marks.insert_one({"user": f"{nick}@nure.ua", "lab": lab, **said})


# the defense held
student("on"), defense("on", "online", 7)
student("live"), defense("live", "live", 5)
g = student("rec", plan="async"); video(g, "defense2", 4, links=2)
g = student("rec2", plan="async"); video(g, "defense1", 20), video(g, "defense2", 3)
g = student("tape"); video(g, "defense1", 6); defense("tape", "video", 2)  # the teacher's page of the video: still one defense
student("two"), defense("two", "online", 9), defense("two", "live", 2)
g = student("empty_v"); db.videos.insert_one({"game": g, "slot": "defense1", "versions": [], "status": "claimed", "need": "must", "created_at": NOW})
g = student("back_v"); video(g, "defense1", 3); db.videos.update_one({"game": g, "slot": "defense1"}, {"$set": {"status": "returned"}})
# how long they talked: two online of 88 and 106 minutes; one whose start nobody clicked and a video are not counted
student("talk"), defense("talk", "online", 3, mins=106), defense("talk", "online", 9, mins=88)
defense("talk", "online", 6, started=False), defense("talk", "video", 1, mins=45)
student("nostart"), defense("nostart", "online", 4, started=False)
# the queue and the plan
student("goes", plan="async"); turn("goes", DAY(0), defense("goes", "online", 0, ended=False))
student("waits", plan="demo"); turn("waits", DAY(2))
student("missed"); turn("missed", DAY(-3))
student("again", plan="async"); turn("again", DAY(-3)); turn("again", DAY(1))  # missed a day, signed up anew
student("gone", plan="async"); turn("gone", DAY(-2))  # missed and did not come back: the plan says
student("left"); turn("left", DAY(-5), defense("left", "online", 5))  # the turn whose defense ended has left the queue
student("done"), defense("done", "online", 8); turn("done", DAY(-3))  # defended, yet a turn of a later day still stands
student("more"), defense("more", "online", 8); turn("more", DAY(2))  # defended and signed up for one more
student("pa", plan="async"), student("pd", plan="demo"), student("po", plan="online")
# «загубився»
student("ghost", seen=None, github="", game=False)
student("stale", seen=40)
student("old_hand", seen=None), defense("old_hand", "online", 30)
student("coder", seen=40); db.repos.insert_one({"user": "coder@nure.ua", "url": "u", "commits": [{"sha": "a", "at": ago(50)}, {"sha": "b", "at": ago(3)}]})
student("writer", seen=40, tg=901, linked=ago(60)); line("writer", 2, 901)
# the chat
student("chat", tg=777, linked=ago(10))
line("chat", 15, 777, user="", from_id=777)  # before the bot: no email yet, the Telegram id tells
line("chat", 5, 777), line("chat", 1, 777, kind="import")
line("chat", 4, 777, kind="edit"), line("chat", 3, 777, user="admin@nure.ua", from_id=5)  # an edit; the teacher's own line
student("after", tg=778, linked=ago(10)); line("after", 2, 778)
student("paste", game=False); line("paste", 30, 0, kind="import")
student("nodate", tg=779); line("nodate", 1, 779)
# the async defense moved by the teacher: a mark of lab 0
UNTIL = datetime(2026, 12, 30, 21, 59)
student("moved"); mark("moved", 0, until=UNTIL, asked=True, reason="хворів"); mark("moved", 1, until=ago(1), open=False, asked_for="на тиждень", reason="лаба")
student("lab_only"); mark("lab_only", 1, until=UNTIL, asked=True, reason="лаба")
student("someday"); mark("someday", 0, open=True)

settings.agent_tokens = "claude:tok"
with TestClient(main.app) as c:
    settings.fake_user_email = "admin@nure.ua"
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": "admin@nure.ua"}, {"$set": {"status": "admin"}})
    t = c.get("/api/table").json()
    rows = {r["nick"]: r for r in t["rows"]}
    k = lambda n: (rows[n]["def"]["kind"], rows[n]["def"]["n"])
    w = lambda n: (rows[n]["way"]["word"], rows[n]["way"]["fact"], rows[n]["way"]["from"])

    check("online held: kind, one, the day it started", k("on") == ("online", 1) and rows["on"]["def"]["at"][:10] == ago(7).date().isoformat(), rows["on"]["def"])
    check("at a lesson — live", k("live") == ("live", 1) and w("live") == ("live", True, "def"))
    check("a video with a link — record; two versions are one defense", k("rec") == ("record", 1) and w("rec") == ("record", True, "def"))
    check("both async videos — two", k("rec2") == ("record", 2), rows["rec2"]["def"])
    check("a video and its page — one defense, the newest kind", k("tape") == ("record", 1), rows["tape"]["def"])
    check("two defenses: the newer one's kind, two", k("two") == ("live", 2) and rows["two"]["def"]["at"][:10] == ago(2).date().isoformat())
    check("a video row without a link — none", k("empty_v") == ("none", 0) and w("empty_v") == ("none", False, ""))
    check("a defense video the teacher returned — none", w("back_v") == ("none", False, ""), w("back_v"))
    d = rows["talk"]["def"]
    check("two talks add up, no start and a video do not", d["time"] == 194 and d["n"] == 4, d)
    check("each talk apart, the oldest first", [t["min"] for t in d["times"]] == [88, 106] and d["times"][0]["at"][:10] == ago(9).date().isoformat()
          and datetime.fromisoformat(d["times"][0]["end"]) - datetime.fromisoformat(d["times"][0]["at"]) == timedelta(minutes=88), d["times"])
    check("online and live together", rows["two"]["def"]["time"] == 120, rows["two"]["def"])
    check("nothing to count — None", [(rows[n]["def"]["time"], rows[n]["def"]["times"]) for n in ("nostart", "tape", "rec", "goes", "stale")] == [(None, [])] * 5)
    check("a defense going on: not held, its turn goes", k("goes") == ("none", 0) and rows["goes"]["queue"]["state"] == "goes"
          and rows["goes"]["queue"]["day"] == DAY(0), rows["goes"]["queue"])
    check("the queue beats the plan: online, not a fact", w("goes") == ("online", False, "queue") and w("waits") == ("online", False, "queue"))
    check("a turn ahead waits, the teacher's hour comes along", rows["waits"]["queue"] == {"day": DAY(2), "state": "waits", "at": 19.5}, rows["waits"]["queue"])
    check("a past day with no defense — missed", rows["missed"]["queue"]["state"] == "missed")
    check("a day ahead wins over a day missed", rows["again"]["queue"]["day"] == DAY(1) and rows["again"]["queue"]["state"] == "waits" and w("again") == ("online", False, "queue"))
    check("a missed day is no plan: the plan says", w("gone") == ("record", False, "plan") and w("missed") == ("none", False, ""))
    check("a turn whose defense ended is gone; the fact stays", rows["left"]["queue"] is None and k("left") == ("online", 1))
    check("a day missed after a defense held is no debt; a day ahead stays", rows["done"]["queue"] is None and k("done") == ("online", 1)
          and rows["more"]["queue"]["state"] == "waits", (rows["done"]["queue"], rows["more"]["queue"]))
    check("plans: async → record, demo → none, online → online", (w("pa"), w("pd"), w("po")) ==
          (("record", False, "plan"), ("none", False, "plan"), ("online", False, "plan")))
    check("no plan, no fact — none from nowhere", w("stale") == ("none", False, ""))

    lost = {n: rows[n]["lost"] for n in rows}
    check("never on the site, no bot, GitHub or game — lost with every reason",
          lost["ghost"] and lost["ghost"]["why"] == ["не заходив на сайт", "нема бота, GitHub і гри", "жодної дії"] and lost["ghost"]["last"] is None, lost["ghost"])
    check("40 days without a visit — lost, the last day along", lost["stale"] and lost["stale"]["why"] == ["нічого нового понад 21 день"]
          and lost["stale"]["last"][:10] == ago(40).date().isoformat(), lost["stale"])
    check("a defense held — never lost", lost["old_hand"] is None and lost["on"] is None)
    check("a fresh commit or a line in Telegram — not lost", lost["coder"] is None and lost["writer"] is None, (lost["coder"], lost["writer"]))
    check("seen yesterday — not lost", lost["pa"] is None)

    m = rows["chat"]["msg"]
    check("the student's lines: caught, before the bot, pasted; no edits, no teacher", m["n"] == 3, m)
    check("first and last", m["first"][:10] == ago(15).date().isoformat() and m["last"][:10] == ago(1).date().isoformat(), m)
    check("a line before the link — the gap is there", m["gap"] == "yes")
    check("linked, nothing earlier — unseen", rows["after"]["msg"]["gap"] == "unseen" and rows["after"]["msg"]["n"] == 1)
    check("no bot, a pasted chat — yes; no bot, nothing — empty", rows["paste"]["msg"]["gap"] == "yes" and rows["stale"]["msg"] == {"n": 0, "first": None, "last": None, "gap": ""})
    check("linked with no date of it — empty", rows["nodate"]["msg"]["gap"] == "")
    check("a line 2 days ago counts for «загубився» and as the last", rows["writer"]["msg"]["last"][:10] == ago(2).date().isoformat())

    due = lambda n: rows[n]["defdue"]
    check("the async defense not moved — None, a mark of lab 1 is not it", due("on") is None and due("lab_only") is None, (due("on"), due("lab_only")))
    check("moved: the date, 🙋, the reason — of the defense, not of lab 1",
          due("moved") == {"until": "2026-12-30T21:59:00+00:00", "open": False, "asked": True, "asked_for": "", "reason": "хворів"}, due("moved"))
    check("moved with no date yet — open", due("someday") == {"until": None, "open": True, "asked": False, "asked_for": "", "reason": ""}, due("someday"))

    view = next((v for v in t["views"] if v["slug"] == "defense-talk"), None)
    check("the view «Захист і звʼязок» in «Кінець семестру», grouped by the defense held, the way inside", view and view["folder"] == "Кінець семестру"
          and (view["query"]["group"], view["query"]["sort"]) == ("def.kind", "way") and view["query"]["cols"].startswith("way,def.kind"), view)
    check("the agent's table carries the facts too", "way" in c.get("/api/table", headers={"Authorization": "Bearer tok"}).json()["rows"][0])

    settings.fake_user_email = "on@nure.ua"
    c.get("/api/auth/dev-login")
    mine = c.get("/api/students").json()
    check("a student's list carries no facts", mine and not any(k in r for r in mine for k in ("def", "way", "lost", "msg", "queue", "defdue")), mine[:1])

print(f"\n{sum(results)}/{len(results)} passed")
mongo.drop_database(DB)
sys.exit(0 if all(results) else 1)
