"""Smoke: own cards (T443) — a card the catalog lacks, made and claimed in one step, counted as a request with its own line
in the wallet; the student's edits till the teacher's word; the teacher's price, accept, move and «в каталог» on «Запити»;
an idea of /ideas grown into one; kept out of the catalog, its snapshot and the prune — on a scratch DB. Run from app/api:
DB_NAME=python_labs_t443_own_smoke TG_BOT_TOKEN= UPLOADS_DIR=... uv run python tests/smoke_own_cards.py"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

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
settings.game_insides = "students"

OWN, CLAIMS, ASKS = "/api/my/own-cards", "/api/my/claims", "/api/asks"
TEXT = "Слайм ділиться на два менших, коли його бʼють мечем, і кожен тікає в інший бік"
IO = "import asyncio, sys, pathlib, catalog_io; catalog_io.CATALOG = pathlib.Path(sys.argv.pop(1)); asyncio.run(catalog_io.main())"
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status, test=False):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    db.users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1", "test": test}})


def io(folder, *cmd):
    return subprocess.run([sys.executable, "-c", IO, str(folder), *cmd], capture_output=True, text=True)


move = db.tasks.find_one({"zone": "entities", "subzone": "move", "status": "active", "kind": {"$in": ["", None]}, "parent": {"$in": ["", None]}})

with TestClient(main.app) as c:
    login(c, "stud@nure.ua", "student")
    c.post("/api/my/game", json={"title": "Слайми", "base_custom": "своя"})
    slime = c.post("/api/my/game/parts", json={"kind": "entity", "title": "Слайм", "role": "enemy"}).json()
    base = {"title": "Поділ слайма", "text": TEXT, "zone": "entities", "subzone": "combat", "kind": "mechanic", "coin": "silver",
            "part": slime["id"]}
    for bad, why in (({"title": "Ок"}, "short title"), ({"text": "коротко"}, "short text"), ({"subzone": "nope"}, "no such subzone"),
                     ({"coin": "crown"}, "a crown"), ({"coin": ""}, "no coin"), ({"zone": "entities", "subzone": "roles", "kind": ""}, "a word of description"),
                     ({"part": "", "rule": "0" * 24}, "no such rule"), ({"kind": "element"}, "an element on an entity")):
        r = c.post(OWN, json=base | bad)
        check(f"create: {why} → 422", r.status_code == 422, r.text)
    r = c.post(OWN, json=base)
    own = r.json()
    slug, cid = own["task"]["slug"], own["claim"]["id"]
    doc = db.tasks.find_one({"slug": slug})
    check("create → an idea card of the author, its claim at the place, the line why its text",
          r.status_code == 200 and slug.startswith("idea-") and doc["status"] == "idea" and doc["author"] == "stud@nure.ua"
          and doc["kind"] == "" and doc["coin"] == "silver" and own["claim"]["part"] == slime["id"] and own["claim"]["why"] == TEXT, r.text)
    check("create: the card's API has no author", "author" not in own["task"])
    check("catalog: not in /api/tasks for the student", slug not in {t["slug"] for t in c.get("/api/tasks").json()})

    def game(nick="stud"):
        return c.get(f"/api/students/{nick}/game").json()

    w = game()["coins"]
    check("wallet: asked, and its own line — not claimed", w["asked"] == {"silver": 1} and w["idea"] == {"silver": 1} and "silver" not in w["claimed"], w)
    check("passport: the card for the editor, status idea", game()["tasks"][slug]["status"] == "idea")
    check("edit: rename and reprice while no word", c.put(f"{OWN}/{slug}", json={"title": "Поділ слайма надвоє", "coin": "gold"}).status_code == 200
          and db.tasks.find_one({"slug": slug})["coin"] == "gold")
    check("edit: short title → 422", c.put(f"{OWN}/{slug}", json={"title": "x"}).status_code == 422)
    check("edit: crown → 422", c.put(f"{OWN}/{slug}", json={"coin": "crown"}).status_code == 422)
    r = c.put(f"{CLAIMS}/{cid}", json={"why": TEXT + " — а найменші вже не діляться"})
    check("claim's line why → the card's description too", r.status_code == 200 and db.tasks.find_one({"slug": slug})["description"].endswith("не діляться"))

    login(c, "stud2@nure.ua", "student")
    c.post("/api/my/game", json={"title": "Інша", "base_custom": "своя"})
    check("another student: not theirs to edit → 404", c.put(f"{OWN}/{slug}", json={"coin": "wood"}).status_code == 404)
    g = game("stud")
    check("a reader: no coins, the card's title", g.get("reader") and g["coins"]["idea"] == {} and g["tasks"][slug]["title"] == "Поділ слайма надвоє")
    r = c.post("/api/refs", json={"kind": "idea", "title": "Телепорт по клітинках", "note": "стрибок на 3 клітинки вперед"})
    ref2 = r.json()

    login(c, "stud@nure.ua", "student")
    ref = c.post("/api/refs", json={"kind": "idea", "title": "Магніт для монет", "note": "збирає монети поруч"}).json()
    grown = base | {"title": "Магніт для монет", "text": "Магніт притягує монети з сусідніх клітинок до героя щохід", "subzone": "interact",
                    "kind": "", "coin": "bronze", "part": "", "ref": ref["id"]}
    r = c.post(OWN, json=grown)
    check("from an idea: a loose claim, the idea points at the card", r.status_code == 200 and r.json()["claim"]["part"] == ""
          and db.refs.find_one({"title": "Магніт для монет"})["task"] == r.json()["task"]["slug"], r.text)
    magnet = r.json()
    check("…the same idea again → 409", c.post(OWN, json=grown).status_code == 409)
    check("…someone else's idea → 422", c.post(OWN, json=grown | {"ref": ref2["id"]}).status_code == 422)
    check("the teacher in the student's game → 403", c.post(OWN, json=base, headers={"X-Game-Of": "stud"}).status_code in (401, 403))

    login(c, "admin@nure.ua", "admin")
    check("teacher in the student's game → 403", c.post(OWN, json=base, headers={"X-Game-Of": "stud"}).status_code == 403)
    check("catalog: not in /api/tasks for the teacher either", slug not in {t["slug"] for t in c.get("/api/tasks").json()})
    asks = {a["task"]["slug"]: a for a in c.get(ASKS).json()}
    a = asks.get(slug)
    check("«Запити»: the own card with its status, the student's line", a and a["task"]["status"] == "idea" and a["claims"][0]["nick"] == "stud"
          and a["claims"][0]["why"].endswith("не діляться") and a["claims"][0]["where"] == "сутність «Слайм»", a)
    r = c.put(f"{ASKS}/cards/{slug}", json={"coin": "bronze"})
    cl = db.claims.find_one({"task": slug})
    check("teacher's price → the card's coin, the student hears it on the claim", r.status_code == 200 and r.json()["coin"] == "bronze"
          and cl["verdict"] == "ціна — 🥉 бронзова", r.text)
    check("teacher's price: a crown is the teacher's to give", c.put(f"{ASKS}/cards/{slug}", json={"coin": "crown"}).status_code == 200
          and c.put(f"{ASKS}/cards/{slug}", json={"coin": "bronze"}).status_code == 200)
    check("teacher's price: no such own card → 404", c.put(f"{ASKS}/cards/{move['slug']}", json={"coin": "gold"}).status_code == 404)

    login(c, "stud@nure.ua", "student")
    check("student's price after the teacher's word → 409", c.put(f"{OWN}/{slug}", json={"coin": "gold"}).status_code == 409)
    check("…the title still theirs", c.put(f"{OWN}/{slug}", json={"title": "Поділ слайма"}).status_code == 200)

    login(c, "admin@nure.ua", "admin")
    r = c.put(f"{ASKS}/{cid}", json={"status": "accepted"})
    w = game("stud")["coins"]
    check("accepted → claimed and checked, out of the waiting lines", r.status_code == 200 and w["claimed"].get("bronze") == 1 and w["accepted"] == {"bronze": 1}
          and w["asked"] == {"bronze": 1} and w["idea"] == {"bronze": 1}, w)
    asks = {a["task"]["slug"]: a for a in c.get(ASKS).json()}
    check("«Запити»: an own card stays with its accepted claim", slug in asks and asks[slug]["claims"][0]["status"] == "accepted")
    r = c.put(f"{ASKS}/{magnet['claim']['id']}", json={"task": move["slug"]})
    asks = {a["task"]["slug"]: a for a in c.get(ASKS).json()}
    check("move an own card's claim to a catalog card → gone from the own ones", r.status_code == 200 and r.json()["task"] == move["slug"]
          and magnet["task"]["slug"] not in asks, r.text)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        io(tmp, "export")
        text = (tmp / "tasks.yaml").read_text()
        check("export: no own card in the snapshot", slug not in text and "idea-" not in text)
        out = io(tmp, "import", "--prune")
        check("import --prune: an own card is not archived", out.returncode == 0 and db.tasks.find_one({"slug": slug})["status"] == "idea", out.stderr[-300:])
        r = c.put(f"{ASKS}/cards/{slug}", json={"open": True})
        check("«в каталог» → active, outside the core", r.status_code == 200 and r.json()["status"] == "active"
              and not db.tasks.find_one({"slug": slug})["core"], r.text)
        cat = {t["slug"]: t for t in c.get("/api/tasks").json()}
        check("…in the catalog now, with no author", slug in cat and "author" not in cat[slug])
        io(tmp, "export")
        text = (tmp / "tasks.yaml").read_text()
        check("…in the snapshot, with no author", slug in text and "stud@" not in text and "author:" not in text)
        check("…an own card no more: the teacher's price endpoint → 404", c.put(f"{ASKS}/cards/{slug}", json={"coin": "wood"}).status_code == 404)

    login(c, "stud@nure.ua", "student")
    check("…nor the student's to edit → 404", c.put(f"{OWN}/{slug}", json={"title": "Поділ"}).status_code == 404)

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
