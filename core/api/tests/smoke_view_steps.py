"""Smoke: a person's steps on the views (T460 §5) — a step written with its look and its words, the place moved without a new
step, where the person is on each view (what waits unsaved, the latest looks), another person's steps apart, the oldest
dropped beyond the limit, a view deleted with its steps; the new keys of a look (`w`, `stick`) kept; folders inside folders
renamed and dissolved (T460 §6).
Run from a site's api folder:
DB_NAME=<db>_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_view_steps.py"""
import os
import sys

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)
db = MongoClient()[DB]
from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from core.routes import view_steps  # noqa: E402

ADMIN, VASYA = "admin@nure.ua", "vasya@nure.ua"
settings.admin_emails, settings.tg_bot_token, settings.agent_tokens, settings.labs = ADMIN, "", "claude:tok", 5
AGENT = {"Authorization": "Bearer tok"}  # another person who may edit views
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


ns = lambda r: [s["n"] for s in r["steps"]]  # noqa: E731
fold = lambda slug: db.views.find_one({"slug": slug})["folder"]  # noqa: E731
db.users.insert_one({"email": VASYA, "name": "vasya", "status": "student", "last_name": "Vasya", "first_name": "X", "group": "ПЗПІ-25-1", "test": False})

with TestClient(main.app) as c:
    check("guest → 401", {c.get("/api/views/steps/mine").status_code, c.get("/api/views/all/steps").status_code,
                          c.post("/api/views/all/steps", json={}).status_code, c.post("/api/views/all/steps/1/go", json={}).status_code} == {401})
    settings.fake_user_email = ADMIN
    c.get("/api/auth/dev-login", follow_redirects=False)
    c.get("/api/table")  # the site's own views are made
    check("no steps yet", c.get("/api/views/all/steps").json() == {"steps": [], "more": 0} and c.get("/api/views/steps/mine").json() == {"drafts": {}, "recent": []})
    s1 = c.post("/api/views/all/steps", json={"query": {"cols": "fio"}, "kind": "start", "clean": True, "text": "версія 1"}).json()
    s2 = c.post("/api/views/all/steps", json={"query": {"cols": "fio,seen", "w": "any;bot=0;seen=0", "stick": "0", "junk": "x", "f.bot": "1"}, "prev": 1,
                                              "kind": "odd", "text": "  ＋1   колонка "}).json()
    check("a step: numbered, cleaned, the person not told", (s1["n"], s1["kind"], s1["clean"], s1["prev"], s1["view"]) == (1, "start", True, 0, "all")
          and (s2["n"], s2["kind"], s2["clean"], s2["prev"], s2["text"]) == (2, "change", False, 1, "＋1 колонка")
          and s2["query"] == {"cols": "fio,seen", "w": "any;bot=0;seen=0", "stick": "0", "f.bot": "1"} and "by" not in s2 and s2["at"] and s2["on"], s2)
    check("no such view → 404", c.post("/api/views/nope/steps", json={}).status_code == 404 and c.get("/api/views/nope/steps").status_code == 404)
    mine = c.get("/api/views/steps/mine").json()
    check("mine: the last step waits unsaved and is the latest look", list(mine["drafts"]) == ["all"] and mine["drafts"]["all"]["n"] == 2 and [s["n"] for s in mine["recent"]] == [2], mine)
    g = c.post("/api/views/all/steps/1/go", json={"clean": True}).json()
    st = c.get("/api/views/all/steps").json()
    mine = c.get("/api/views/steps/mine").json()
    check("go: the place moves, no new step; a saved look does not wait", g["n"] == 1 and g["clean"] and ns(st) == [1, 2] and st["more"] == 0
          and mine["drafts"] == {} and [s["n"] for s in mine["recent"]] == [1], (st, mine))
    check("go to a step that is not → 404", c.post("/api/views/all/steps/9/go", json={}).status_code == 404)
    c.post("/api/views/all/steps/2/go", json={})
    c.post("/api/views/start/steps", json={"query": {"cols": "reg"}})
    mine = c.get("/api/views/steps/mine").json()
    check("mine: one step a view, the latest first", [(s["view"], s["n"]) for s in mine["recent"]] == [("start", 1), ("all", 2)] and sorted(mine["drafts"]) == ["all", "start"], mine["recent"])
    check("another person: steps of their own", c.get("/api/views/all/steps", headers=AGENT).json()["steps"] == [] and c.get("/api/views/steps/mine", headers=AGENT).json()["recent"] == []
          and c.post("/api/views/all/steps", json={"query": {"cols": "tg"}}, headers=AGENT).json()["n"] == 1 and c.post("/api/views/all/steps/2/go", json={}, headers=AGENT).status_code == 404)

    view_steps.KEEP = 5
    for i in range(6):
        last = c.post("/api/views/all/steps", json={"query": {"cols": f"fio,c{i}"}, "prev": 2}).json()
    st = c.get("/api/views/all/steps?limit=3").json()
    check("beyond the limit the oldest go; the latest asked for", last["n"] == 8 and db.view_steps.count_documents({"by": ADMIN, "view": "all"}) == 5
          and ns(st) == [6, 7, 8] and st["more"] == 2, st)
    c.post("/api/views/all/steps/4/go", json={})
    st = c.get("/api/views/all/steps?limit=2").json()
    check("the step the person is on comes whatever its age", ns(st) == [4, 7, 8] and st["more"] == 2, st)

    r = c.post("/api/views", json={"title": "Свій", "query": {"cols": "fio", "w": "bot=0|seen=0", "stick": "0", "zzz": "1"}, "folder": "Кінець семестру / Лаба 3", "pinned": False}).json()
    check("a look's new keys kept; a folder by its path; off the tabs", r["query"] == {"cols": "fio", "w": "bot=0|seen=0", "stick": "0"}
          and r["folder"] == "Кінець семестру / Лаба 3" and r["pinned"] is False, r)
    c.post(f"/api/views/{r['slug']}/steps", json={"query": {"cols": "tg"}})
    c.post(f"/api/views/{r['slug']}/steps", json={"query": {"cols": "gh"}}, headers=AGENT)
    c.delete(f"/api/views/{r['slug']}")
    check("a view deleted: everyone's steps on it too", db.view_steps.count_documents({"view": r["slug"]}) == 0 and db.view_steps.count_documents({}) > 0)

    a, b, k, n = (c.post("/api/views", json={"title": t, "folder": f}).json()["slug"]
                  for t, f in (("А", "Кінець / Лаба 3"), ("Б", "Кінець / Лаба 3 / Борги"), ("В", "Кінець"), ("Г", "Кінець року")))  # the last begins alike
    r = c.post("/api/views/folders", json={"rename": ["Кінець", "Фінал"]}).json()
    check("a folder renamed: those inside go along, a namesake stays", [fold(x) for x in (a, b, k, n)] == ["Фінал / Лаба 3", "Фінал / Лаба 3 / Борги", "Фінал", "Кінець року"]
          and {"Фінал", "Фінал / Лаба 3", "Фінал / Лаба 3 / Борги", "Кінець року"} <= set(r["folders"]) and "Кінець" not in r["folders"], r["folders"])
    r = c.post("/api/views/folders", json={"rename": ["Фінал / Лаба 3", ""]}).json()
    check("a folder inside dissolved: what it held goes one up", [fold(x) for x in (a, b, k)] == ["Фінал", "Фінал / Борги", "Фінал"] and "Фінал / Лаба 3" not in r["folders"], r["folders"])
    r = c.post("/api/views/folders", json={"rename": ["Фінал", ""]}).json()
    check("a top folder dissolved", [fold(x) for x in (a, b, k, n)] == ["", "Борги", "", "Кінець року"] and "Фінал" not in r["folders"], r["folders"])
    check("a folder's name is its path: up to 120", c.post("/api/views", json={"title": "x", "folder": "f" * 121}).status_code == 422
          and c.post("/api/views", json={"title": "x", "folder": "f" * 120}).status_code == 200)

    settings.fake_user_email = VASYA
    c.get("/api/auth/dev-login", follow_redirects=False)
    check("student → 403", {c.get("/api/views/steps/mine").status_code, c.get("/api/views/all/steps").status_code,
                            c.post("/api/views/all/steps", json={}).status_code, c.post("/api/views/all/steps/1/go", json={}).status_code} == {403})

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
