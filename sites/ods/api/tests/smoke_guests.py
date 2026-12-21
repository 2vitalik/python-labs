"""Smoke: the labs for a guest — the course's reviewer (T464, GUIDE_GUESTS=lab): a lab's texts, its pages, pictures and files
open without signing in, the lectures, the old labs and a hidden lab do not; a draft in the text stays the teacher's;
«Моя лаба» and the switches stay behind sign-in; without GUIDE_GUESTS a guest gets 401 as before. All data made up.
Run from sites/ods/api: DB_NAME=ods_t464_guests_smoke SESSION_SECRET=x PYTHONPATH=../../../core/api ~/.venvs/python-labs/bin/python tests/smoke_guests.py"""
import os
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]
os.environ |= {"LAB_GATES": "telegram, site, hidden", "GUIDE_READERS": "active", "GUIDE_GUESTS": "lab"}

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402

results = []
BODY = "Умова лаби.\n\n<!-- викладачеві: ключ — 42 -->\n\n![Схема](/api/media/lab1/x.png)"
LABS = ["lab1", "lab1-case1", "lab2", "labs-grading"]


def check(name, cond, extra=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def codes(c, *paths):
    return [c.get(p).status_code for p in paths]


with TestClient(main.app) as c:
    db.guide.insert_many([{"slug": s, "title": s, "body": BODY, "rev": 0, "updated_by": "import"}
                          for s in [*LABS, "lab3", "lab3-case1", "lec01", "old-lab1", "changes-draft"]])
    db.lab_pages.insert_many([{"slug": s, "kind": "common" if s.startswith("labs-") else "lab", "lab": int(s[3]) if s[3].isdigit() else None,
                               "part": "", "nav": s, "order": i, "files": []} for i, s in enumerate([*LABS, "lab3"])])
    db.media.insert_many([{"path": p, "type": "image/png", "data": b"\x89PNG"}
                          for p in ("lab1/x.png", "files/lab1/lab1.ipynb", "lab3/x.png", "lec01/y.png", "old-lab1/z.png")])
    db.variants.insert_one({"lab": 1, "group": "КН-1", "n": 1, "vid": "КН-1-01", "card": "", "ask": [], "answers": {}, "student": "a@nure.ua"})

    slugs = sorted(p["slug"] for p in c.get("/api/guide").json())
    check("guest: the guide's list — the open labs and the common pages only", slugs == LABS, slugs)
    page = c.get("/api/guide/lab1").json()
    check("guest: a lab's page, without the teacher's draft", page.get("slug") == "lab1" and "ключ" not in page.get("body", "x")
          and "Умова лаби" in page["body"], page)
    check("guest: a part of a lab and a common page", codes(c, "/api/guide/lab1-case1", "/api/guide/labs-grading") == [200, 200])
    check("guest: a lab's picture and file", codes(c, "/api/media/lab1/x.png", "/api/media/files/lab1/lab1.ipynb") == [200, 200])
    check("guest: the labs' pages — no row of the hidden lab", sorted(p["slug"] for p in c.get("/api/labpages").json()) == LABS)
    check("guest: how open the labs are — without the hidden one", c.get("/api/labgates").json() == {"1": "telegram", "2": "site", "4": "site", "5": "site"})
    check("guest: a hidden lab — 404, its page and picture", codes(c, "/api/guide/lab3", "/api/guide/lab3-case1", "/api/media/lab3/x.png") == [404] * 3)
    check("guest: a lecture, an old lab, the draft page — 401: sign in",
          codes(c, "/api/guide/lec01", "/api/media/lec01/y.png", "/api/guide/old-lab1", "/api/media/old-lab1/z.png", "/api/guide/changes-draft") == [401] * 5)
    check("guest: «Моя лаба», the cards, the history — 401", codes(c, "/api/variants", "/api/variants/1/my", "/api/guide/history") == [401] * 3)
    check("guest: no edits — a page, a gate", c.put("/api/guide/lab1", json={"title": "x", "body": "y", "rev": 0}).status_code == 401
          and c.put("/api/labgates/1", json={"state": "site"}).status_code == 401)

    settings.fake_user_email = "new@nure.ua"
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": "new@nure.ua"}, {"$set": {"status": "pending"}})
    check("pending: reads the labs as a guest does", sorted(p["slug"] for p in c.get("/api/guide").json()) == LABS
          and codes(c, "/api/guide/lab1", "/api/guide/lec01") == [200, 401])

    settings.fake_user_email = "a@nure.ua"
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": "a@nure.ua"}, {"$set": {"status": "student"}})
    slugs = sorted(p["slug"] for p in c.get("/api/guide").json())
    check("student: the lectures too, as before", slugs == [*LABS, "lec01"] and codes(c, "/api/guide/lec01", "/api/variants") == [200, 200], slugs)

    c.cookies.clear()
    settings.guide_guests = ""
    check("without GUIDE_GUESTS: a guest gets 401 everywhere, as before",
          codes(c, "/api/guide", "/api/guide/lab1", "/api/media/lab1/x.png", "/api/labpages", "/api/labgates") == [401] * 5)

print(f"\n{sum(ok for _, ok in results)}/{len(results)} PASS")
sys.exit(not all(ok for _, ok in results))
