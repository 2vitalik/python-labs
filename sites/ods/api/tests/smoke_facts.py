"""Smoke: a student's facts on /table (T455) — per lab how the last version came, how many days late, the recording, the
defence accepted and its day; per student what was forwarded from Telegram, the way of the defence in one word, why they
look lost; the view «ODS: здачі й відео». Made-up data.
Run from sites/ods/api: DB_NAME=ods_t455_facts_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python tests/smoke_facts.py"""
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]
os.environ["LAB_GATES"] = ""
results = []
KYIV = ZoneInfo("Europe/Kyiv")
# today's noon in Kyiv as Mongo keeps it (naive UTC): lateness counts calendar days, so the made-up moments sit mid-day
NOW = datetime.now(KYIV).replace(hour=12, minute=0, second=0, microsecond=0).astimezone(timezone.utc).replace(tzinfo=None)
VIDEO = "https://drive.google.com/file/d/1VVVVVVVVVVVV/view"


def check(name, cond, extra=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def ago(days):
    return NOW - timedelta(days=days)


def stamp(d):
    return d.replace(tzinfo=timezone.utc).isoformat()


from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
import table_seed  # noqa: E402
from core.config import settings  # noqa: E402


def login(c, email, status, **fields):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "КН-1", "last_name": email[0].upper(), **fields}})


def version(lab, vid, email, at, via=""):
    """A notebook version as lab_store keeps it, and the card's `file` — the last one."""
    db.lab_files.insert_one({"lab": lab, "vid": vid, "student": email, "kind": "ipynb", "name": "lab.ipynb", "size": 2, "sha": "x",
                             "raw": b"", "at": at, "origin": "student", "via": via})
    db.variants.update_one({"lab": lab, "vid": vid}, {"$inc": {"files": 1}, "$set": {"file": {"name": "lab.ipynb", "at": stamp(at), "via": via}}})


def fwd(email, msg, sent, got, **more):
    db.forwards.insert_one({"key": "tg:1", "student": email, "by": "admin@nure.ua", "msg": msg, "sent_at": sent, "got_at": got, "text": "",
                            "file": {}, "version": "", "skip": False, "mine": False} | more)


with TestClient(main.app) as c:
    cards = [(lab, n) for lab in (1, 2) for n in range(1, 5)]
    db.variants.insert_many([{"lab": lab, "vid": f"КН-1-{n:02d}", "group": "КН-1", "n": n, "card": "", "answers": {}, "student": email}
                             for (lab, n), email in zip(cards, ["a@nure.ua", "b@nure.ua", "c@nure.ua", "d@nure.ua"] * 2, strict=True)])
    login(c, "a@nure.ua", "student", tg_chat_id=1, last_seen_at=ago(1))
    login(c, "b@nure.ua", "student")
    db.users.update_one({"email": "b@nure.ua"}, {"$set": {"first_seen_at": None, "last_seen_at": None}})
    login(c, "c@nure.ua", "student", last_seen_at=ago(2))
    login(c, "d@nure.ua", "student", tg_chat_id=4, tg_linked_at=ago(40), last_seen_at=ago(30))
    db.deadlines.insert_many([{"lab": 1, "at": ago(10) + timedelta(hours=1), "groups": [], "created_at": ago(50)}, {"lab": 2, "at": ago(5), "groups": [], "created_at": ago(50)}])
    version(1, "КН-1-01", "a@nure.ua", ago(12), "telegram")
    version(2, "КН-1-01", "a@nure.ua", ago(3) - timedelta(hours=1))
    version(1, "КН-1-04", "d@nure.ua", ago(25))
    db.variants.update_one({"lab": 1, "vid": "КН-1-01"}, {"$set": {"video": VIDEO}})
    db.variants.update_one({"lab": 1, "vid": "КН-1-03"}, {"$set": {"way": "record"}})
    db.variants.update_one({"lab": 2, "vid": "КН-1-03"}, {"$set": {"way": "none"}})
    fwd("a@nure.ua", 1, ago(13), ago(4), text="ось", file={"name": "colab.ipynb", "link": "https://colab.research.google.com/drive/1AAAAAAAAAA"}, version="v1")
    fwd("a@nure.ua", 1, ago(13), ago(4), file={"name": "тека Drive", "link": "https://drive.google.com/drive/folders/1CCCCCCCCCC"})
    fwd("a@nure.ua", 2, ago(6), ago(2), file={"name": "photo", "uid": "u1"}, skip=True)
    fwd("a@nure.ua", 3, ago(6), ago(2), text="дякую")
    fwd("a@nure.ua", 4, ago(1), ago(1), text="прийняв", mine=True)

    login(c, "admin@nure.ua", "admin")
    put = lambda body: c.put("/api/variants/1/results/КН-1-01", json=body).json()  # noqa: E731
    today = datetime.now(timezone.utc).date().isoformat()
    r1 = put({"defended": "live"})
    check("defence accepted the first time: its day is today", (r1["defended"], (r1["defended_at"] or "")[:10]) == ("live", today), r1)
    r2 = put({"defended_at": "2026-12-15"})
    check("the teacher corrects the day; record → live keeps it", r2["defended_at"].startswith("2026-12-15T12:00")
          and put({"defended": "record"})["defended_at"].startswith("2026-12-15"), r2)
    check("taken back: no day; accepted again: today", put({"defended": ""})["defended_at"] is None
          and put({"defended": "live", "defended_at": None})["defended_at"][:10] == today)
    ahead = (datetime.now(KYIV).date() + timedelta(days=1)).isoformat()
    r3 = c.put("/api/variants/1/results/КН-1-01", json={"defended_at": ahead, "points": 5})
    kept = db.variants.find_one({"lab": 1, "vid": "КН-1-01"})
    check("a day still ahead → 422, nothing of the request is kept; today in Kyiv goes", r3.status_code == 422 and "ще не настала" in r3.json()["detail"]
          and kept.get("points") is None and put({"defended_at": datetime.now(KYIV).date().isoformat()})["defended_at"] is not None, r3.text)
    check("a day without a defence is not kept", c.put("/api/variants/1/results/КН-1-02", json={"defended_at": "2026-12-01"}).json()["defended_at"] is None)

    data = c.get("/api/table").json()
    rows = {r["email"]: r for r in data["rows"]}
    a, b, cc, d = (rows[f"{x}@nure.ua"] for x in "abcd")
    a1, a2 = a["variants"]["1"], a["variants"]["2"]
    check("lab: how the last version came — Telegram, the site; no file — nothing", (a1["via"], a2["via"], b["variants"]["1"]["via"]) == ("telegram", "site", None),
          (a1["via"], a2["via"]))
    check("lab: the recording's link, the defence and its day", a1["video"] == VIDEO and a1["defended"] == "live" and a1["defended_at"][:10] == today, a1)
    check("lab: on time — no days; late — the days till the first hand-in after the deadline", "late_days" not in a1
          and (a2["late_days"], a2["late_open"]) == (2, False), a2)
    c1 = cc["variants"]["1"]
    check("lab: nothing handed in, the deadline passed — the days till now, open", (c1["late_days"], c1["late_open"]) == (10, True), c1)

    fw = a["fw"]
    check("fw: messages, not rows; files and links; the teacher's own line left out", (fw["n"], fw["files"]) == (3, 3), fw)
    check("fw: forwarded last, written last", fw["last"].startswith(stamp(ago(2))[:16]) and fw["sent"].startswith(stamp(ago(6))[:16]), fw)
    check("fw: open — a file not a version nor set aside", fw["open"] == 1, fw)
    check("fw: nothing forwarded — None", b["fw"] is None and cc["fw"] is None)

    check("way: the strongest accepted; none — the strongest meant, quieter; nothing — None",
          a["way"] == {"value": "live", "intent": False} and cc["way"] == {"value": "record", "intent": True} and b["way"] is None, (a["way"], cc["way"]))
    check("lost: A is not", a["lost"] == [], a["lost"])
    check("lost: B never on the site, no bot, nothing", b["lost"][:2] == ["не заходив на сайт", "нема бота й жодної здачі: ні файла, ні рядка, ні пересланого"], b["lost"])
    check("lost: C on the site, no bot, nothing handed in", cc["lost"] == ["нема бота й жодної здачі: ні файла, ні рядка, ні пересланого"], cc["lost"])
    check("lost: D handed in once, nothing for 25 days", len(d["lost"]) == 1 and d["lost"][0].startswith("нічого нового понад 21 день"), d["lost"])

    views = {v["slug"]: v for v in data["views"]}
    h = views.get("ods-handins") or {}
    cols = h.get("query", {}).get("cols", "").split(",")
    check("view «ODS: здачі й відео» in «Кінець семестру»", h.get("title") == "ODS: здачі й відео" and h.get("folder") == table_seed.END, h)
    check("…the student's facts, then every lab's", cols[:6] == ["fio", "lost", "way", "fw.n", "fw.last", "fw.open"]
          and all(f"lab{n}.{k}" in cols for n in range(1, settings.labs + 1) for k in ("via", "late_days", "video", "defended")), cols)

    login(c, "a@nure.ua", "student")
    mine = c.get("/api/students").json()
    check("student: nobody's Telegram, way or «lost» in their list", mine and not any({"fw", "way", "lost"} & set(s) for s in mine), mine[:1])

mongo.drop_database(DB)
print(f"\n{sum(ok for _, ok in results)}/{len(results)} PASS")
sys.exit(not all(ok for _, ok in results))
