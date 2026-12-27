"""A session's own copy of the server's base, read once into plain dicts: the students, the deadlines and the teacher's words
with their history, the games with their days, the videos, the defenses, the repositories. Nothing is written here."""
import re
from collections import defaultdict
from types import SimpleNamespace as NS

from pymongo import MongoClient

OWN = re.compile(r"python_labs_t\d+_\w+")  # a copy restored for one ticket: never the dev base
LABEL = "duecard_source"  # restore.py: the file the copy came from
DAY = {"game": 1, "day": 1, "page.coins": 1, "page.game.defense": 1}  # of a page — the wallet and the plan; claims — by the day
MARK = ("until", "open", "asked", "asked_for", "met", "grace")


def connect(name: str):
    if not OWN.fullmatch(name):
        raise SystemExit(f"«{name}» — не копія сесії: чекаю python_labs_t<тікет>_<назва> (bin/duecard restore)")
    return MongoClient("mongodb://localhost:27017", tz_aware=True)[name]


def read(name: str, nicks: list[str] | None = None) -> NS:
    db = connect(name)
    users = sorted((u for u in db.users.find({"status": "student"}) if not u.get("test")), key=lambda u: u["email"])
    for u in users:
        u["nick"] = u["email"].split("@")[0]
    users = [u for u in users if not nicks or u["nick"] in nicks]
    emails = [u["email"] for u in users]
    games = {g["owner"]: g for g in db.student_games.find({"owner": {"$in": emails}})}
    owner = {g["_id"]: e for e, g in games.items()}
    days, videos, defenses, moved = defaultdict(list), defaultdict(dict), defaultdict(list), defaultdict(list)
    for d in db.game_days.find({"game": {"$in": list(owner)}}, DAY).sort("day", 1):
        days[owner[d["game"]]].append(d)
    for v in db.videos.find({"game": {"$in": list(owner)}}):
        videos[owner[v["game"]]][v["slot"]] = v
    for d in db.defenses.find({"student": {"$in": emails}, "ended_at": {"$ne": None}}):
        defenses[d["student"]].append(d)
    for h in db.history.find({"coll": "lab_marks", "changes.until": {"$exists": True}}).sort("at", 1):
        moved[str(h["doc_id"])].append(h)
    marks = {(m["user"], m["lab"]): NS(id=str(m["_id"]), **{k: m.get(k) for k in MARK}) for m in db.lab_marks.find({"user": {"$in": emails}})}
    ends = [x["at"] for x in (db.history.find_one(sort=[("at", -1)]), db.game_day_runs.find_one(sort=[("at", -1)])) if x]
    return NS(db=db, name=name, users=users, games=games, days=days, videos=videos, defenses=defenses, marks=marks, moved=moved,
              deadlines=[NS(lab=d["lab"], at=d["at"], groups=d.get("groups") or []) for d in db.deadlines.find()],
              repos={r["user"]: r for r in db.repos.find({"user": {"$in": emails}})},
              label=db[LABEL].find_one({}, {"_id": 0}) or {}, at=max(ends))  # `at` — the last moment the copy knows of
