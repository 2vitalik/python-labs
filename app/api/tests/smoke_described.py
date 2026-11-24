"""Smoke: what a description is worth by itself (T417) — a rule claims its own card, a complex one the dearer card instead;
an entity's state, a parameter of the student's own (once a game), a window of no type; the falling price of repeats; a
card-task on the rule counts beside the rule's own; none of them is claimed by hand — on a scratch DB.
Run from app/api: DB_NAME=python_labs_described_smoke TG_BOT_TOKEN= UPLOADS_DIR=... uv run python tests/smoke_described.py"""
import os
import subprocess
import sys

sys.path.insert(0, os.getcwd())
from bson import ObjectId  # noqa: E402
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
subprocess.run(["uv", "run", "python", "catalog_io.py", "import"], check=True, capture_output=True)

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core.config import settings  # noqa: E402
from described import COMPLEX, OWN_STAT, RULE, SELF, STATE  # noqa: E402
settings.game_insides = "students"

PARTS, RULES, CLAIMS = "/api/my/game/parts", "/api/my/game/rules", "/api/my/claims"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


check("the four cards are in the catalog's core, each with price steps",
      mongo[DB].tasks.count_documents({"slug": {"$in": list(SELF)}, "status": "active", "core": True, "tiers.0": {"$exists": True}}) == 4)
check("a window of no type has a coin now", mongo[DB].tasks.find_one({"slug": "custom-window"})["coin"] == "wood")

with TestClient(main.app) as c:
    settings.fake_user_email = "stud@nure.ua"
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": "stud@nure.ua"}, {"$set": {"status": "student", "group": "ПЗПІ-25-1"}})
    c.post("/api/my/game", json={"title": "Привиди", "base_custom": "своя"})

    def game():
        return c.get("/api/students/stud/game").json()

    def autos(task):
        return [x for x in game()["claims"] if x["task"] == task and x["auto"]]

    def coins():
        got = game()["coins"]["claimed"]
        return got.get("wood", 0), got.get("tin", 0)

    def entity(title, role, **more):
        return c.post(PARTS, json={"kind": "entity", "title": title, "role": role} | more).json()

    hero, ghost = entity("Герой", "player")["id"], entity("Привид", "enemy")["id"]
    wood0, tin0 = coins()

    # a rule
    touch = {"when": {"kind": "contact", "a": hero, "b": ghost}, "cond": [], "then": [{"kind": "lives", "n": -1}]}
    rid = c.post(RULES, json=touch).json()["id"]
    own = autos(RULE)
    check("a rule claims its own card, on itself", len(own) == 1 and own[0]["rule"] == rid and own[0]["part"] == "", own)
    check("…worth a leaf", coins() == (wood0 + 1, tin0), coins())
    scared = {"kind": "state", "a": "@b", "s": "зляканий"}
    r = c.put(f"{RULES}/{rid}", json=touch | {"cond": [scared]})
    check("a condition and one effect: still a plain rule", r.status_code == 200 and len(autos(RULE)) == 1 and not autos(COMPLEX), r.text)
    c.put(f"{RULES}/{rid}", json=touch | {"cond": [scared], "then": [{"kind": "disappear", "a": "@b"}, {"kind": "score", "n": 200}]})
    check("three conditions and effects together: the complex card instead", not autos(RULE) and [x["rule"] for x in autos(COMPLEX)] == [rid])
    check("…worth a tree, the leaf gone", coins() == (wood0, tin0 + 1), coins())
    r = c.post(CLAIMS, json={"task": "touch-death", "rule": rid})
    check("a card-task on the rule counts beside the rule's own", r.status_code == 200 and coins() == (wood0 + 1, tin0 + 1), f"{r.text} {coins()}")
    c.put(f"{RULES}/{rid}", json=touch)
    check("back to one effect: a plain rule again, the card-task stays", len(autos(RULE)) == 1 and not autos(COMPLEX) and coins() == (wood0 + 2, tin0), coins())
    # the teacher's word on the rule's own coin
    own = autos(RULE)[0]["id"]
    mongo[DB].claims.update_one({"_id": ObjectId(own)}, {"$set": {"status": "accepted", "verdict": "є, працює"}})
    c.put(f"{RULES}/{rid}", json=touch | {"note": "при дотику"})
    check("a note alone keeps the teacher's word", autos(RULE)[0]["status"] == "accepted", autos(RULE))
    c.put(f"{RULES}/{rid}", json=touch | {"cond": [scared], "then": [{"kind": "disappear", "a": "@b"}, {"kind": "score", "n": 200}]})
    now = autos(COMPLEX)
    check("the sentence grew complex: the same claim on the other card, waiting for a new word — «зараховано» gone with its line",
          [x["id"] for x in now] == [own] and (now[0]["status"], now[0]["verdict"]) == ("claimed", ""), now)
    c.put(f"{RULES}/{rid}", json=touch)
    check("…plain again: still the same claim", [x["id"] for x in autos(RULE)] == [own] and not autos(COMPLEX), autos(RULE))
    mongo[DB].claims.update_one({"_id": ObjectId(own)}, {"$set": {"status": "returned", "verdict": "а де мінус життя?"}})
    c.put(f"{RULES}/{rid}", json=touch | {"then": [{"kind": "lives", "n": -2}]})
    now = autos(RULE)[0]
    check("a returned rule reworded: asked again, what was asked stays to read", (now["status"], now["verdict"]) == ("claimed", "а де мінус життя?"), now)
    c.put(f"{RULES}/{rid}", json=touch)

    for slug in SELF:
        r = c.post(CLAIMS, json={"task": slug, "rule": rid} if slug in (RULE, COMPLEX) else {"task": slug, "part": hero})
        check(f"{slug} is not claimed by hand → 422", r.status_code == 422, r.text)
    check("the rule's own claim is not deleted by hand → 422", c.delete(f"{CLAIMS}/{autos(RULE)[0]['id']}").status_code == 422)

    # price steps: ten rules in full, the next ones half
    wood1 = coins()[0]
    for n in range(10):
        c.post(RULES, json=touch | {"then": [{"kind": "score", "n": n}]})
    check("eleven plain rules: ten in full and one half", len(autos(RULE)) == 11 and coins()[0] == wood1 + 9.5, coins())
    c.delete(f"{RULES}/{rid}")
    check("a rule deleted takes its claims along", len(autos(RULE)) == 10 and not any(x["rule"] == rid for x in game()["claims"]))

    # states
    wood2 = coins()[0]
    c.put(f"{PARTS}/{ghost}", json={"title": "Привид", "role": "enemy", "states": ["злий", "зляканий", "зʼїдений"]})
    st = {x["params"]["name"]: x["id"] for x in autos(STATE)}
    check("every state claims the state card, named", list(st) == ["злий", "зляканий", "зʼїдений"] and coins()[0] == wood2 + 3, autos(STATE))
    c.put(f"{PARTS}/{ghost}", json={"title": "Привид", "role": "enemy", "states": ["зляканий", "зʼїдений"]})
    left = {x["params"]["name"]: x["id"] for x in autos(STATE)}
    check("a state taken from the middle takes its own claim, the others keep theirs", left == {k: st[k] for k in ("зляканий", "зʼїдений")}, left)
    c.post(f"{PARTS}/{ghost}/states/rename", json={"old": "зʼїдений", "new": "очі"})
    now = {x["params"]["name"]: x["id"] for x in autos(STATE)}
    check("a state renamed: its claim follows", now == {"зляканий": st["зляканий"], "очі": st["зʼїдений"]}, now)

    # a parameter of the student's own
    wood3 = coins()[0]
    mana = {"key": "мана", "label": "мана", "value": "10"}
    c.put(f"{PARTS}/{hero}", json={"title": "Герой", "role": "player", "stats": [{"key": "lives", "value": "3"}, mana]})
    c.put(f"{PARTS}/{ghost}", json={"title": "Привид", "role": "enemy", "states": ["зляканий", "очі"], "stats": [mana | {"value": "4"}]})
    check("an own parameter on two entities — one claim; a catalog one is not it",
          [x["params"] for x in autos(OWN_STAT)] == [{"name": "мана"}] and coins()[0] == wood3 + 2, f"{autos(OWN_STAT)} {coins()}")
    c.put(f"{PARTS}/{hero}", json={"title": "Герой", "role": "player", "stats": [{"key": "lives", "value": "3"}]})
    check("gone from the first entity: the claim moves to the one that still has it", [x["part"] for x in autos(OWN_STAT)] == [ghost], autos(OWN_STAT))

    # a window of no type
    wood4 = coins()[0]
    for title in ("Дивне", "Ще дивніше", "Третє"):
        c.post(PARTS, json={"kind": "window", "title": title, "task": "custom-window"})
    check("windows of no type: two leaves in full, the third half", coins()[0] == wood4 + 2.5, coins())

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
