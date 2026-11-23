"""Smoke: claims from code (T401) — an agent sends a scan, CODE_CLAIMS decides who sees the panel and who claims in one click,
rows with links, claims from the click, the pace by the commit, no «⏳», one alert per batch — on a scratch DB.
Findings come by hand: the rules are not what this checks.
Run from app/api: DB_NAME=python_labs_t401_scan_smoke TG_BOT_TOKEN= UPLOADS_DIR=... uv run python tests/smoke_scan.py"""
import os
import subprocess
import sys
from datetime import UTC, datetime, timedelta

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
subprocess.run([sys.executable, "catalog_io.py", "import"], check=True, capture_output=True)

from core.config import settings
from fastapi.testclient import TestClient
settings.game_insides = "students"  # the lock is smoke_insides's to check (T407): here a student has the game whole

import main
import scan
from scan import rules

settings.agent_tokens = "claude:tok-claude"
AGENT, REPO, SHA, HEAD = {"Authorization": "Bearer tok-claude"}, "https://github.com/stud/tanks", "c0ffee1", "beef999"
now = datetime.now(UTC)
EARLY, LATE = (now - timedelta(days=10)).isoformat(), (now - timedelta(days=1)).isoformat()
db, results = mongo[DB], []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1"}})


def finding(task, state="full", file="game/field.py", line=41, end=0, since=EARLY, sha=SHA):
    refs = [{"file": file, "line": line, "end": end or line, "text": "for y in range(self.height):", "sha": ""}]
    return {"task": task, "how": "ast", "state": state, "note": "" if state == "full" else "бракує: else у циклу", "sha": sha,
            "since": since if state == "full" else "", "parts": [{"label": "for з range", "ok": True, "got": "", "refs": refs},
                                                                  {"label": "else у циклу", "ok": state == "full", "got": "", "refs": []}]}


def panel(c, **headers):
    return c.get("/api/my/scan", headers=headers).json()


with TestClient(main.app) as c:
    login(c, "admin@nure.ua", "admin")
    asked, asked2 = [t["slug"] for t in c.get("/api/tasks").json() if (t["zone"], t["subzone"], t["core"], t["status"]) == ("code", "python", False, "active")
                     and not t["parent"] and not any(x.startswith("lab") for x in t["tags"])][:2]  # cards outside the core, of no lab
    for nick in ("stud", "def", "oral"):
        login(c, f"{nick}@nure.ua", "student")
        c.post("/api/my/game", json={"title": f"Гра {nick}", "base_game": "sokoban"})
    db.users.update_one({"email": "stud@nure.ua"}, {"$set": {"github": REPO}})
    login(c, "def@nure.ua", "student")
    c.put("/api/my/game/videos/defense1", json={"link": "https://youtu.be/defense"})

    c.cookies.clear()
    check("PUT with no token, no session → 401", c.put("/api/students/stud/scan", json={}).status_code == 401)
    login(c, "stud@nure.ua", "student")
    body = {"repo": REPO, "head": {"sha": HEAD, "at": LATE}, "engine": scan.ENGINE, "stats": {"files": 4, "lines": 812, "broken": []},
            "findings": [finding("commit-history", sha=""), finding("unit-tests", line=7, end=9), finding("no-such-card"),
                         finding("custom-exceptions", state="part"), finding("lab1-loops"), finding(asked, file="game/rules.py", line=3)]}
    check("PUT by a student → 403", c.put("/api/students/stud/scan", json=body).status_code == 403)
    r = c.put("/api/students/stud/scan", json=body, headers=AGENT)
    check("PUT by the agent: unknown cards dropped", r.status_code == 200 and r.json() == {"kept": 5, "dropped": ["no-such-card"]}, r.text)
    check("the scan stored whole, by the agent", db.scans.find_one({"user": "stud@nure.ua"})["by"] == "claude@agent")
    r = c.put("/api/students/stud/scan", json=body, headers=AGENT)
    check("PUT again replaces: one scan per student", db.scans.count_documents({}) == 1 and r.json()["kept"] == 5)
    check("PUT for an unknown student → 404", c.put("/api/students/nobody/scan", json=body, headers=AGENT).status_code == 404)
    c.put("/api/students/def/scan", json=body | {"findings": [finding("lab1-loops")]}, headers=AGENT)

    seen = {}
    for mode in ("off", "admin", "map", "defense", "all"):
        settings.code_claims = mode
        login(c, "stud@nure.ua", "student")
        stud = panel(c)
        login(c, "def@nure.ua", "student")
        defd = panel(c)
        login(c, "admin@nure.ua", "admin")
        teach = panel(c, **{"X-Game-Of": "stud"})
        seen[mode] = [(p["see"], p["quick"], p["why"]) for p in (stud, defd, teach)]
        check(f"{mode}: everyone gets the mode", {stud["mode"], defd["mode"], teach["mode"]} == {mode})
        check(f"{mode}: who does not see gets no scan, rows, blind", all(not {"scan", "rows", "blind"} & set(p) for p in (stud, defd, teach) if not p["see"])
              and all({"scan", "rows", "blind"} <= set(p) for p in (stud, defd, teach) if p["see"]))
    want = {"off": [(False, False, "")] * 3,
            "admin": [(False, False, ""), (False, False, ""), (True, True, "")],
            "map": [(True, False, "map"), (True, False, "map"), (True, True, "")],
            "defense": [(True, False, "defense"), (True, True, ""), (True, True, "")],
            "all": [(True, True, "")] * 3}
    for mode, rows in want.items():
        check(f"{mode}: (see, quick, why) of a student · one with a defense video · the teacher", seen[mode] == rows, seen[mode])

    settings.code_claims = "defense"
    login(c, "oral@nure.ua", "student")
    p = panel(c)
    check("no scan: scan null, no rows; no GitHub link", (p["scan"], p["rows"], p["github"]) == (None, [], False), p)
    d = db.defenses.insert_one({"student": "oral@nure.ua", "labs": [1], "result": "passed", "kind": "online"}).inserted_id
    check("a passed defense not sent yet: no click", panel(c)["quick"] is False)
    db.defenses.update_one({"_id": d}, {"$set": {"sent_at": now}})
    check("…sent: one click", panel(c)["quick"] is True)
    db.videos.update_one({"slot": "defense1"}, {"$set": {"status": "returned"}})
    login(c, "def@nure.ua", "student")
    check("a defense video returned: no click", panel(c)["quick"] is False)

    settings.code_claims = "all"
    login(c, "admin@nure.ua", "admin")
    p = c.get("/api/students/stud/scan").json()
    check("the teacher's route answers the same", p == panel(c, **{"X-Game-Of": "stud"}), p)
    check("the agent reads the scan too", c.get("/api/students/stud/scan", headers=AGENT).json()["rows"] == p["rows"])
    order = [r["task"] for r in p["rows"]]
    check("rows: lab, then the catalog's order; no lab — last", order == ["lab1-loops", "custom-exceptions", "unit-tests", asked, "commit-history"], order)
    rows = {r["task"]: r for r in p["rows"]}
    check("a row's lab: by family, by tag, none", (rows["lab1-loops"]["lab"], rows["unit-tests"]["lab"], rows["commit-history"]["lab"]) == (1, 4, 0))
    url = rows["lab1-loops"]["parts"][0]["refs"][0]["url"]
    check("a ref's url — the line on the finding's commit", url == f"{REPO}/blob/{SHA}/game/field.py#L41", url)
    check("a ref over lines — a range", rows["unit-tests"]["parts"][0]["refs"][0]["url"].endswith("#L7-L9"))
    check("a finding with no sha stands on the head", rows["commit-history"]["sha"] == HEAD and HEAD in rows["commit-history"]["parts"][0]["refs"][0]["url"])
    check("scan: repo, head, stats, not stale", p["scan"]["repo"] == REPO and p["scan"]["head"]["sha"] == HEAD and p["scan"]["stats"]["lines"] == 812
          and p["scan"]["stale"] is False)
    was = dict(rules.MANUAL), dict(rules.LLM)  # the rules' authors fill these right now: whatever is there, plus ours
    rules.MANUAL["project-readme"] = "Сайт не бачить README як сторінку."
    rules.LLM |= {"gitignore-clean": "Чи .gitignore прибирає зайве.", "lab1-loops": "Чи цикли справжні."}
    blind = {b["task"]: b for b in c.get("/api/students/stud/scan").json()["blind"]}
    check("blind: the cards no rule reads, by kind, with the line why", (blind["project-readme"]["kind"], blind["gitignore-clean"]["kind"],
          blind["project-readme"]["why"]) == ("manual", "llm", "Сайт не бачить README як сторінку."), blind)
    check("blind: a card the scan has found is a row, not blind", "lab1-loops" not in blind)
    for d, old in zip((rules.MANUAL, rules.LLM), was):
        d.clear()
        d.update(old)
    db.scans.update_one({"user": "stud@nure.ua"}, {"$set": {"engine": "0"}})
    check("a scan by older rules is stale", c.get("/api/students/stud/scan").json()["scan"]["stale"] is True)
    check("nothing claimed yet", all(r["claim"] is None and r["claim_status"] == "" for r in p["rows"]))

    login(c, "stud@nure.ua", "student")
    events = lambda: db.events.count_documents({"kind": "claim"})
    before = events()
    r = c.post("/api/my/scan/claims", json={"tasks": ["lab1-loops", asked]})
    made = {m["task"]: m for m in r.json().get("made", [])}
    check("one click: two claims", r.status_code == 200 and set(made) == {"lab1-loops", asked} and r.json()["skipped"] == [], r.text)
    loops = made.get("lab1-loops", {})
    check("a claim's link — the first proof's line", loops.get("link") == url, loops)
    check("a claim's code: sha, since, refs", loops.get("code") == {"sha": SHA, "since": EARLY, "refs": [
        {"label": "for з range", "file": "game/field.py", "line": 41, "end": 41}]}, loops.get("code"))
    check("a core card: no line why, no note", (loops.get("why"), loops.get("note"), loops.get("status")) == ("", "", "claimed"))
    check("a card outside the core: why says where the site found it",
          made.get(asked, {}).get("why") == "Сайт знайшов у коді: game/rules.py:3 — for з range" and made.get(asked, {}).get("note") == "", made.get(asked))
    check("one alert for the batch", events() - before == 1, events() - before)
    check("history: every claim recorded", db.history.count_documents({"coll": "claims", "actor": "stud@nure.ua"}) == 2)
    r = c.post("/api/my/scan/claims", json={"tasks": ["lab1-loops"]})
    check("a card claimed already → skipped", r.status_code == 200 and r.json() == {"made": [], "skipped": ["lab1-loops"]}, r.text)
    check("…and no alert for nothing", events() - before == 1)
    r = c.post("/api/my/scan/claims", json={"tasks": ["custom-exceptions", "no-such-card"]})
    check("not full / not in the catalog → 422 with the list", r.status_code == 422 and r.json()["detail"] == {"not_full": ["custom-exceptions", "no-such-card"]}, r.text)
    rows = {x["task"]: x for x in panel(c)["rows"]}
    check("the row knows its claim", rows["lab1-loops"]["claim"] == loops.get("id") and rows["lab1-loops"]["claim_status"] == "claimed")
    check("github: the student has a link", panel(c)["github"] is True)

    ask = {"doubt": True, "ask": "Чи global справді змінює стан гри."}
    db.scans.update_one({"user": "stud@nure.ua"}, {"$push": {"findings": {"$each": [finding("lab1-scope") | ask, finding("lab1-data-types") | ask,
                                                                                   finding(asked2)]}}})
    rows = {x["task"]: x for x in panel(c)["rows"]}
    check("doubt goes to the row", rows["lab1-scope"]["doubt"] is True and rows["lab1-loops"]["doubt"] is False)
    r = c.post("/api/my/scan/claims", json={"tasks": ["lab1-scope"]})
    check("doubt: no one click even in «all» → 422 need_note", r.status_code == 422 and r.json()["detail"] == {"need_note": ["lab1-scope"]}, r.text)
    r = c.post("/api/my/scan/claims", json={"tasks": ["lab1-scope"], "notes": {"lab1-scope": "global рахує ходи гравця між рівнями"}})
    check("doubt: with the student's line — the claim, the line in note", r.status_code == 200
          and r.json()["made"][0]["note"] == "global рахує ходи гравця між рівнями", r.text)
    line = "Генератор віддає ворогів по черзі на кожен хід"
    r = c.post("/api/my/scan/claims", json={"tasks": [asked2], "notes": {asked2: line}})
    check("outside the core: the student's line only in why", r.status_code == 200 and (r.json()["made"][0]["why"], r.json()["made"][0]["note"]) == (line, ""), r.text)
    login(c, "admin@nure.ua", "admin")
    r = c.post("/api/my/scan/claims", json={"tasks": ["lab1-data-types"]}, headers={"X-Game-Of": "stud"})
    check("doubt: the teacher claims with no line", r.status_code == 200 and len(r.json()["made"]) == 1, r.text)
    login(c, "stud@nure.ua", "student")

    settings.code_claims = "map"
    r = c.post("/api/my/scan/claims", json={"tasks": ["unit-tests"]})
    check("map: no line → 422 need_note", r.status_code == 422 and r.json()["detail"] == {"need_note": ["unit-tests"]}, r.text)
    r = c.post("/api/my/scan/claims", json={"tasks": ["unit-tests"], "notes": {"unit-tests": "коротко"}})
    check("map: a line under 20 → 422", r.status_code == 422)
    r = c.post("/api/my/scan/claims", json={"tasks": ["unit-tests"], "notes": {"unit-tests": "  три тести   на рух і зіткнення "}})
    check("map: with a line — the claim, the note is it", r.status_code == 200 and r.json()["made"][0]["note"] == "три тести на рух і зіткнення", r.text)
    settings.code_claims = "admin"
    check("admin: a student's click → 403", c.post("/api/my/scan/claims", json={"tasks": ["commit-history"]}).status_code == 403)
    login(c, "admin@nure.ua", "admin")
    before = events()
    r = c.post("/api/my/scan/claims", json={"tasks": ["commit-history"]}, headers={"X-Game-Of": "stud"})
    check("admin: the teacher claims in the student's game in one click", r.status_code == 200 and len(r.json()["made"]) == 1, r.text)
    check("…no alert: the teacher's edit is no news", events() == before)

    login(c, "stud@nure.ua", "student")
    c.post("/api/my/claims", json={"task": "player-death"})
    login(c, "admin@nure.ua", "admin")
    row = next(s for s in c.get("/api/students").json() if s["nick"] == "stud")["game"]
    check("⏳: claims from code wait for nobody, a plain one does", row["waiting"] == 1, row["waiting"])

    db.deadlines.insert_one({"lab": 3, "at": now - timedelta(days=5), "groups": []})
    wood = lambda: c.get("/api/students/stud/game").json()["coins"]["trail"][0].get("wood", 0)
    counted = wood()
    check("pace: claims from code count by code.since — before the deadline, though clicked after", counted > 0, counted)
    db.claims.update_many({"code.since": EARLY}, {"$set": {"code.since": LATE}})
    check("…since after the deadline: not counted", wood() < counted, (wood(), counted))

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
mongo.drop_database(DB)
sys.exit(0 if ok == len(results) else 1)
