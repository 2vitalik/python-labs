"""Smoke: a fellow student's game and the plan of defense (T423) — a reader gets the description and the cards claimed, not
the teacher's word, the proofs, the wallet, the videos or the plan; the owner and the teacher get it all; a row of the
students' list drops the coins and the videos for another student; the plan is saved and checked — on a scratch DB.
Run from app/api: DB_NAME=python_labs_reader_smoke SESSION_SECRET=x TG_BOT_TOKEN= ~/.venvs/python-labs/bin/python tests/smoke_reader.py"""
import os
import subprocess
import sys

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

settings.game_insides, settings.grade_scale = "students", "open"
results = []
PRIVATE = ("coins", "coins_asked", "coins_accepted", "wood_claimed", "wood_accepted", "waiting", "asked", "videos", "accepted", "defense")


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status, test=False):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1", "test": test}})


with TestClient(main.app) as c:
    login(c, "owner@nure.ua", "student")
    c.post("/api/my/game", json={"title": "Чужа", "base_custom": "своя"})
    ids = [c.post("/api/my/claims", json={"task": s}).json().get("id") for s in ("lab1-field-output", "lab1-loops")]
    c.put(f"/api/my/claims/{ids[0]}", json={"task": "lab1-field-output", "link": "https://github.com/x/y/blob/main/a.py#L1"})
    c.put("/api/my/game/videos/demo3", json={"link": "https://youtu.be/demo"})
    check("the plan: saved", c.put("/api/my/game/defense", json={"defense": "online"}).json().get("defense") == "online")
    check("the plan: an unknown word is refused", c.put("/api/my/game/defense", json={"defense": "exam"}).status_code == 422)
    check("the plan: back to none", c.put("/api/my/game/defense", json={"defense": ""}).json().get("defense") == "")
    c.put("/api/my/game/defense", json={"defense": "async"})
    plan = [f for r in c.get("/api/students/owner/game/history").json() for f in r["fields"] if f["key"] == "defense"]
    check("the history words the plan", plan and plan[0] == {"key": "defense", "label": "план захисту", "old": None, "new": "асинхронний"}, plan[:2])
    login(c, "admin@nure.ua", "admin")
    c.put(f"/api/students/owner/claims/{ids[1]}", json={"status": "returned", "verdict": "нема циклу"})
    full = c.get("/api/students/owner/game").json()
    check("the teacher: the plan, the wallet, the verdicts, the videos, the trail", full["game"]["defense"] == "async" and full["coins"]["claimed"]
          and any(x["status"] == "returned" for x in full["claims"]) and full["videos"] and "trail" in full["coins"], full.get("game"))

    for who, test in (("fellow@nure.ua", False), ("tester@nure.ua", True)):
        login(c, who, "student", test)
        p = c.get("/api/students/owner/game").json()
        claims = p["claims"]
        check(f"{who}: the description and the cards are there", len(claims) == 2 and p["game"]["title"] == "Чужа", len(claims))
        check(f"{who}: no verdicts, no proofs", all(x["status"] == "claimed" and not x["verdict"] and not x["link"] and not x["shots"] and not x["code"]
                                                   for x in claims), claims)
        check(f"{who}: no wallet, no videos, no plan", not any(p["coins"].values()) and "videos" not in p and "defense" not in p["game"], p["coins"])
        rows = {r["nick"]: r for r in c.get("/api/students").json()}
        g = rows["owner"]["game"]
        check(f"{who}: the list keeps the counts, drops the coins and the videos", g.get("claims") == 2 and not any(k in g for k in PRIVATE), g)

    login(c, "owner@nure.ua", "student")
    own = c.get("/api/students/owner/game").json()
    check("the owner: the whole of it", own["game"]["defense"] == "async" and own["videos"] and own["claims"][1]["status"] == "returned"
          and "trail" in own["coins"], own["game"])
    look = c.get("/api/students/owner/game", params={"as": "reader"}).json()
    check("the owner's «як це бачать інші» — a reader's view, still theirs", look.get("reader") and look["mine"] and "videos" not in look
          and all(x["status"] == "claimed" for x in look["claims"]) and not any(look["coins"].values()), look.get("coins"))
    row = {r["nick"]: r for r in c.get("/api/students").json()}["owner"]["game"]
    check("the owner's own row stays whole", "coins" in row and "coins_asked" in row and "videos" in row, row)
    check("vocab: the bands of defense", c.get("/api/vocab").json()["grade"]["defense"] == {"demo": [60, 69], "async": [70, 79], "online": [80, 100]})

print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
