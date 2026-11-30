"""Smoke: a claim's link is an address or the student's own words, never a script others would click (T428) — on a scratch DB.
Run from app/api: DB_NAME=python_labs_links_smoke TG_BOT_TOKEN= uv run python tests/smoke_links.py"""
import os
import subprocess
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
subprocess.run(["uv", "run", "python", "catalog_io.py", "import"], check=True, capture_output=True)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
settings.game_insides = "students"

results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


with TestClient(main.app) as c:
    settings.fake_user_email = "stud@nure.ua"
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": "stud@nure.ua"}, {"$set": {"status": "student", "group": "ПЗПІ-25-1"}})
    c.post("/api/my/game", json={"title": "Гра", "base_game": "sokoban"})
    card = "lab1-function-params"
    for link in ("javascript:alert(1)", " JavaScript:alert(1)", "java\tscript:alert(1)", "data:text/html,<b>", "vbscript:x"):
        r = c.post("/api/my/claims", json={"task": card, "link": link})
        check(f"claim with {link!r} → 422", r.status_code == 422 and "http" in r.json()["detail"], r.text[:120])
    r = c.post("/api/my/claims", json={"task": card, "link": " https://github.com/x/y/blob/main/a.py#L5 "})
    check("a web address is kept, trimmed", r.status_code == 200 and r.json()["link"] == "https://github.com/x/y/blob/main/a.py#L5", r.text[:120])
    cid = r.json()["id"]
    check("the student's own words stay as they are", c.put(f"/api/my/claims/{cid}", json={"task": card, "link": "game.py:45"}).json().get("link") == "game.py:45")
    r = c.put(f"/api/my/claims/{cid}", json={"task": card, "link": "javascript:1"})
    check("an edit to a script → 422, the old one stays", r.status_code == 422 and mongo[DB].claims.find_one({"task": card})["link"] == "game.py:45", r.text[:120])

print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
