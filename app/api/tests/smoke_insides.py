"""Smoke: the lock on a game's insides (T407) — while `game_insides` is `admin`, a student has the game's head alone (base,
title, description), as the site was before; the teacher and a test student have everything; a look as a real student is
locked too; `students` opens it to all — on a scratch DB. Run from app/api:
DB_NAME=python_labs_insides_smoke SESSION_SECRET=x TG_BOT_TOKEN= UPLOADS_DIR=... ~/.venvs/python-labs/bin/python tests/smoke_insides.py"""
import os
import subprocess
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]
subprocess.run(["uv", "run", "python", "catalog_io.py", "import"], check=True, capture_output=True)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402

settings.game_insides, settings.ai_describe, settings.grade_scale, settings.code_claims = "admin", "students", "open", "all"
settings.anthropic_api_key = ""
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 100
GAME, PARTS, RULES, CLAIMS, AI = "/api/my/game", "/api/my/game/parts", "/api/my/game/rules", "/api/my/claims", "/api/my/game/ai"
HERO = {"kind": "entity", "title": "Герой", "role": "player"}
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status, test=False):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1", "test": test}})


def insides():
    return [db[c].count_documents({}) for c in ("game_parts", "rules", "claims", "ai_drafts")]


def shut(r):
    return r.status_code == 403 and "ще відкривається" in r.json().get("detail", "")


def locked_writes(c, task):
    """Every way into a game's insides, as one who has a game: each must answer 403 in words."""
    return {
        "part": c.post(PARTS, json=HERO), "rule": c.post(RULES, json={"text": "КОЛИ герой торкається стіни ТО стоїть"}),
        "claim": c.post(CLAIMS, json={"task": task}), "extras": c.put(GAME + "/extras", json={"extras": ["stats"]}),
        "ai": c.post(AI, json={"text": "Змійка їсть яблука"}), "ai state": c.get(AI), "template": c.post(GAME + "/template", json={}),
        "video": c.put(GAME + "/videos/demo3", json={"link": "https://youtu.be/x"}), "scan": c.get("/api/my/scan"),
        "scan claims": c.post("/api/my/scan/claims", json={"tasks": []}), "sandbox": c.post("/api/games/sokoban/sandbox"),
        "sandbox read": c.get("/api/games/sokoban/sandbox"), "under X-Sandbox": c.get(GAME, headers={"X-Sandbox": "sokoban"}),
        "shot": c.post(PARTS + "/000000000000000000000000/screenshot", files={"file": ("a.png", PNG, "image/png")}),
        "state": c.post(PARTS + "/000000000000000000000000/states/rename", json={"old": "а", "new": "б"}),
        "history": c.get("/api/students/stud/game/history"),
    }


with TestClient(main.app) as c:
    task = "gui-render"  # a card of «Код»: claimed with no part and no parameters

    r = c.get("/api/games/sokoban/etalon")
    check("a guest: nobody, no etalon for them — null, and none poured", c.get("/api/me").json() is None and r.status_code == 200 and r.json() is None
          and not db.student_games.count_documents({}) and c.get("/api/vocab").json()["insides"] is False, r.text[:100])

    login(c, "stud@nure.ua", "student")
    check("a student: /api/me says locked", c.get("/api/me").json()["insides"] is False)
    r = c.post(GAME, json={"title": "Привиди", "base_game": "sokoban", "description": "текст", "phases": ["хід"], "moments": "кадр"})
    g = db.student_games.find_one({"owner": "stud@nure.ua"})
    check("the head is theirs to create", r.status_code == 200 and g["title"] == "Привиди" and g["description"] == "текст", r.text)
    check("…and nothing but the head is written", not g.get("phases") and not g.get("moments"), str({k: g.get(k) for k in ("phases", "moments")}))
    r = c.put(GAME, json={"title": "Привиди 2", "base_game": "", "base_custom": "своя", "description": "новий текст", "phases": ["а", "б"]})
    g = db.student_games.find_one({"owner": "stud@nure.ua"})
    check("the head is theirs to change", r.status_code == 200 and (g["title"], g["base_custom"], g["description"]) == ("Привиди 2", "своя", "новий текст")
          and not g.get("phases"), r.text)
    check("a title is still asked for", c.put(GAME, json={"title": " ", "base_game": "sokoban"}).status_code == 422)
    r = c.put(GAME, json={"title": "Привиди 2", "base_custom": "своя", "description": "новий текст", "icon": "👻"})
    check("the game's own icon is of the head: theirs to pick", r.status_code == 200 and r.json()["icon"] == "👻", r.text)
    r = c.put(GAME, json={"title": "Привиди 2", "base_custom": "своя", "description": "новий текст"})
    check("…a save that does not name it leaves it", r.json()["icon"] == "👻" and r.json()["description"] == "новий текст", r.text)
    check("…and a long text is no icon", c.put(GAME, json={"title": "Привиди 2", "base_custom": "своя", "icon": "x" * 17}).status_code == 422)
    answers = locked_writes(c, task)
    check("every way into the insides → 403 in words", all(shut(r) for r in answers.values()),
          str({k: (r.status_code, r.text[:80]) for k, r in answers.items() if not shut(r)}))
    check("…and nothing came into the base", insides() == [0, 0, 0, 0], str(insides()))
    check("the catalog reads as before", all(c.get(p).status_code == 200 for p in ("/api/tasks", "/api/games", "/api/zones", "/api/templates", "/api/vocab")))
    check("…with no etalon and no grade scale in it", c.get("/api/games/sokoban/etalon").json() is None and c.get("/api/vocab").json()["grade"]["scale"] == [])
    row = next(s for s in c.get("/api/students").json() if s["nick"] == "stud")["game"]
    check("the list of students: a game's head alone, its icon too, no counters", row["title"] == "Привиди 2" and row["icon"] == "👻"
          and set(row) == {"id", "owner", "created_at", "title", "base_game", "base_custom", "icon", "description"}, str(row))
    r = c.get("/api/students/stud/game").json()
    check("their own game page: the head alone", r["game"]["title"] == "Привиди 2" and r["mine"] and (r["parts"], r["claims"], r["rules"], r["videos"]) == ([], [], [], [])
          and "trail" not in r["coins"], str(r)[:200])

    login(c, "tester@nure.ua", "student", test=True)
    check("a test student: /api/me says open", c.get("/api/me").json()["insides"] is True)
    c.post(GAME, json={"title": "Тест", "base_game": "sokoban", "phases": ["хід"]})
    r = c.post(PARTS, json=HERO)
    check("…and writes the insides", r.status_code == 200 and db.student_games.find_one({"owner": "tester@nure.ua"})["phases"] == ["хід"], r.text)
    check("…and reads the etalon and the grade scale", c.get("/api/games/sokoban/etalon").json()["parts"] and c.get("/api/vocab").json()["grade"]["scale"])

    login(c, "admin@nure.ua", "admin")
    check("the teacher: /api/me says open", c.get("/api/me").json()["insides"] is True)
    c.post(GAME, json={"title": "Моя", "base_game": "sokoban"})
    r = c.post(CLAIMS, json={"task": task})
    check("…and writes the insides", c.post(PARTS, json=HERO).status_code == 200 and r.status_code == 200, r.text)
    c.post("/api/games/sokoban/sandbox")
    r = c.get(AI, headers={"X-Sandbox": "sokoban"})
    check("the AI is not for a sample's sandbox: no second set of limits", r.status_code == 403 and "пісочниці" in r.json()["detail"]
          and c.get(AI).status_code == 200, r.text)
    r = c.post(PARTS, headers={"X-Game-Of": "stud"}, json={"kind": "entity", "title": "Привид", "role": "enemy"})
    check("…and a student's game too, under X-Game-Of", r.status_code == 200, r.text)
    r = c.get("/api/students/stud/game").json()
    check("…and sees it whole", len(r["parts"]) == 1)
    c.post("/api/me/as/tester")
    check("looking as the test student: open", c.get("/api/me").json()["insides"] is True and c.post(PARTS, json=HERO | {"title": "Другий"}).status_code == 200)
    c.delete("/api/me/as")
    c.post("/api/me/as/stud")
    r = c.get("/api/students/stud/game").json()
    check("looking as a real student: locked, the head alone", c.get("/api/me").json()["insides"] is False and r["parts"] == [], str(r)[:200])
    c.delete("/api/me/as")

    login(c, "stud@nure.ua", "student")
    r = c.get("/api/students/stud/game").json()
    check("what the teacher wrote into a student's game stays out of the student's sight", r["parts"] == [] and r["game"]["title"] == "Привиди 2")
    r = c.get("/api/students/tester/game")
    check("a test student's game is not on a student's list at all", r.status_code == 404, r.text)

    settings.game_insides = "students"
    check("opened: /api/me says so", c.get("/api/me").json()["insides"] is True)
    r = c.post(PARTS, json=HERO)
    check("…the student writes the insides", r.status_code == 200, r.text)
    r = c.put(GAME, json={"title": "Привиди 2", "base_custom": "своя", "phases": ["хід", "перевірка"]})
    check("…and the rest of the game", r.status_code == 200 and db.student_games.find_one({"owner": "stud@nure.ua"})["phases"] == ["хід", "перевірка"], r.text)
    r = c.get("/api/students/stud/game").json()
    check("…and sees the game whole, with what the teacher added", len(r["parts"]) == 2, str(len(r["parts"])))
    row = next(s for s in c.get("/api/students").json() if s["nick"] == "stud")["game"]
    check("…and the list of students has the counters", row.get("entities") == 2 and "phases" in row, str(row)[:200])
    check("…and the etalon and the grade scale", c.get("/api/games/sokoban/etalon").json()["parts"] and c.get("/api/vocab").json()["grade"]["scale"])
    settings.fake_user_email = ""
    c.get("/api/auth/logout")
    check("…and a guest reads the etalon again, the catalog says it is open", c.get("/api/me").json() is None and c.get("/api/games/sokoban/etalon").json()["parts"]
          and c.get("/api/vocab").json()["insides"] is True)
    login(c, "stud@nure.ua", "student")
    settings.game_insides = "admin"
    check("locked again: the filled insides stay in the base, out of sight", shut(c.post(PARTS, json=HERO))
          and c.get("/api/students/stud/game").json()["parts"] == [] and db.game_parts.count_documents({}) >= 5)

mongo.drop_database(DB)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
