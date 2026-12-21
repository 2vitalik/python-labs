"""Smoke: a composite cell of the teacher's own (T473) — a field of type `look` keeps no values, its cell is made of the catalog's
columns: what it may name, a PUT that keeps or swaps it, no value written, /api/table and /api/table/catalog. Its own catalog in
a temporary folder — not the site's file. Run from a site's api folder:
DB_NAME=<db>_t473_look_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_look.py"""
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)
db = MongoClient()[DB]
from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core import fields_seed, table_catalog  # noqa: E402
from core.config import settings  # noqa: E402

ADMIN = "admin@example.com"
settings.admin_emails, settings.tg_bot_token, settings.labs, settings.fake_user_email = ADMIN, "", 5, ADMIN
REG, STATE, ANSWER = {"full": "✅ усе", "none": "❌ нічого"}, {"ok": "✅ вчасно", "miss": "❌ не вклався"}, {"yes": "✅ так", "no": "❌ ні"}
COLS = [{"key": "reg", "name": "Реєстрація", "type": "enum", "options": REG}, {"key": "last", "name": "Останній візит", "type": "date"},
        {"key": "gh", "name": "GitHub", "type": "link"}, {"key": "lab", "lab": True, "name": "Стан", "type": "lab", "options": STATE},
        {"key": "lab.answer", "lab": True, "name": "Вклався в строк", "type": "enum", "options": ANSWER},
        {"key": "lab.last", "lab": True, "name": "Останній коміт", "type": "date"},
        {"key": "lab.look", "lab": True, "name": "Огляд", "type": "enum", "options": ANSWER, "cell": {"main": ["lab.answer"]}}]  # the site's own composite
TMP = Path(tempfile.mkdtemp())
(TMP / "table_cols.json").write_text(json.dumps({"site": "x", "cats": ["Профіль", "Лаба", "Свої"], "cols": [
    c | {"short": c["name"], "cat": "Лаба" if c.get("lab") else "Профіль", "src": "auto", "about": "—"} for c in COLS]}))
table_catalog.FILE, fields_seed.WATCH = None, ""  # first with no catalog: any key passes
EMPTY = {"main": [], "sub": "", "late": "", "tone": "", "mark": "", "link": ""}
now = datetime.now(timezone.utc)
db.users.insert_one({"email": "s1@example.com", "name": "s1", "status": "student", "last_name": "S1", "first_name": "X", "patronymic": "", "picture": "",
                     "group": "КН-1", "test": False, "github": "", "tg_username": "", "aliases": [], "tg_token": "", "tg_chat_id": None, "first_seen_at": None})
pid = db.polls.insert_one({"template": None, "title": "Старт", "question": "?", "options": [{"emoji": "🐙", "text": "github"}], "multiple": False, "tags": [],
                           "status": "open", "by": ADMIN, "created_at": now, "sent_at": now, "closed_at": None}).inserted_id
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


new = lambda c, body: c.post("/api/fields", json=body)  # noqa: E731
look = lambda title, cell, scope="lab", **more: {"title": title, "type": "look", "scope": scope, "cell": cell} | more  # noqa: E731
code = lambda c, cell, scope="lab": new(c, look("L", cell, scope)).status_code  # noqa: E731 — a title taken twice gets a key of its own

with TestClient(main.app) as c:
    c.get("/api/auth/dev-login", follow_redirects=False)
    f = new(c, look("Вигляд", {"main": [" lab.answer ", "lab.answer", "lab"], "sub": "lab.last", "tone": "lab.answer", "mark": "lab.review", "link": "gh"})).json()
    K, CELL = f["key"], EMPTY | {"main": ["lab.answer", "lab"], "sub": "lab.last", "tone": "lab.answer", "mark": "lab.review", "link": "gh"}
    check("no catalog: a look made, its cell trimmed, a big value said twice — once; only where added", f["type"] == "look" and f["cell"] == CELL
          and f["spread"] is False, f)
    codes = [new(c, {"title": "Без клітинки", "type": "look"}).status_code, code(c, {"main": [" ", ""]}), code(c, {"main": ["a", "b", "c"]}),
             new(c, look("Сам", {"main": ["f.sam"]})).status_code, code(c, {"main": ["lab"], "mark": "polls:lab"}), code(c, {"main": ["lab"], "sub": "b:x"})]
    check("no cell, an empty big value, three of them, itself at birth, a family, a brick → 422", codes == [422] * 6, codes)
    t = new(c, {"title": "Текст", "type": "text", "cell": {"main": ["gh"]}}).json()
    check("a plain type sent with a cell — saved without", t["type"] == "text" and t["cell"] is None, t)

    edit = lambda body: c.put(f"/api/fields/{K}", json={"title": "Вигляд", "type": "look", "scope": "lab"} | body)  # noqa: E731
    r = edit({"title": "Вигляд 2"})
    check("PUT with no cell (an older form): the cell stays", r.status_code == 200 and r.json()["cell"] == CELL and r.json()["title"] == "Вигляд 2", r.json())
    r = edit({"cell": {"main": ["lab"], "sub": "lab.answer"}}).json()
    check("PUT with a cell — swapped, the change in history", r["cell"] == EMPTY | {"main": ["lab"], "sub": "lab.answer"}
          and db.history.find_one({"coll": "fields", "changes.cell.old.main": CELL["main"], "changes.cell.new.main": ["lab"]}), r)
    codes = [edit({"cell": {"main": ["lab"], "sub": f"f.{K}.lab"}}).status_code, edit({"cell": {"main": [f"f.{K}"]}}).status_code]
    check("a part that is the field itself → 422", codes == [422, 422], codes)
    B = new(c, look("Інша", {"main": ["lab"]})).json()["key"]

    def nested():  # another composite as a part: PUT of one, POST of a new one
        r = edit({"cell": {"main": ["lab"], "mark": f"f.{B}"}})
        return [r.status_code, f"f.{B}" in r.json().get("detail", ""), code(c, {"main": ["lab"], "mark": f"f.{K}.lab"})]
    check("no catalog: a composite is no part of another — PUT and POST → 422, named", nested() == [422, True, 422])
    P = new(c, {"title": "Частина", "type": "text"}).json()["key"]
    new(c, look("З частиною", {"main": [f"f.{P}.lab"]}))
    r = c.put(f"/api/fields/{P}", json=look("Частина", {"main": ["lab"]}))
    check("a part of a composite does not turn into one → 422, the composite named", r.status_code == 422 and "З частиною" in r.json()["detail"], r.json())
    r = [edit({"type": "text"}).json(), edit({}).status_code, edit({"cell": {"main": ["gh"]}}).json()]
    check("type → text: no cell; back to look without one → 422, with one — made", r[0]["cell"] is None and r[1] == 422 and r[2]["cell"]["main"] == ["gh"], r)

    r = c.put(f"/api/students/s1/fields/{K}", json={"value": "x", "lab": 1})
    check("a value in a look → 422, nothing written", r.status_code == 422 and "складена" in r.json()["detail"] and not db.field_values.count_documents({}), r.json())
    t = c.get("/api/table").json()
    fs, s1 = {x["key"]: x for x in t["fields"]}, t["rows"][0]
    check("/api/table: the look in `fields` with its cell, the row has none of it", fs.get(K, {}).get("cell", {}).get("main") == ["gh"]
          and K not in s1["fields"] and K not in s1["stamps"], (fs.get(K), s1["fields"]))

    table_catalog.FILE = TMP / "table_cols.json"
    r = new(c, look("Невідома", {"main": ["reg"], "sub": "nope"}))
    check("catalog: an unknown key → 422, named", r.status_code == 422 and "nope" in r.json()["detail"], r.json())
    codes = [code(c, {"main": ["lab.answer"]}, "student"), code(c, {"main": ["reg"], "sub": "f.x.lab"}, "student"), code(c, {"main": ["reg"]}, "student"),
             code(c, {"main": ["lab3.answer"]}, "student"), code(c, {"main": ["fields:"]}), code(c, {"main": ["reg"], "mark": "polls:lab"}),
             code(c, {"main": ["reg"], "sub": "b:whatever"}), code(c, {"main": ["lab.look"]}), code(c, {"main": ["reg"], "sub": "lab3.look"}, "student")]
    check("on a student: «this lab» → 422, reg and lab3.answer — ok; a family, a brick, the site's composite (lab3 too) → 422",
          codes == [422, 422, 200, 200] + [422] * 5, codes)
    check("catalog: a composite is no part of another — PUT and POST → 422", nested() == [422, True, 422])
    q = new(c, {"title": "Якість", "emoji": "✨", "type": "select", "options": [{"text": "добре", "emoji": "🟢"}, {"text": "погано"}]}).json()
    shape = new(c, look("Форма", {"main": ["poll.abc", f"f.{q['key']}"]}, "student"))
    check("f.<a field> and poll.<id> pass by their shape", shape.status_code == 200, shape.json())

    ks = [new(c, look(title, cell, scope, **more)).json()["key"] for title, cell, scope, more in [
        ("Лаба", {"main": ["lab.answer", "lab"], "sub": "lab.last", "tone": "lab.answer", "link": "gh"}, "lab", {}), ("Стан", {"main": ["lab"]}, "lab", {}),
        ("Своя", {"main": [f"f.{q['key']}"], "sub": "reg"}, "student", {"about": "Мій  опис"}), ("Третя", {"main": ["lab3.answer"]}, "student", {}),
        ("Голос", {"main": [f"poll.{pid}"]}, "student", {}), ("Ніщо", {"main": ["poll.zzz"]}, "student", {})]]
    cols = {x["key"]: x for x in c.get("/api/table/catalog").json()["cols"]}
    a, b, o, l3, p, z, s = (cols.get(f"f.{k}.lab", cols.get(f"f.{k}", {})) for k in [*ks, shape.json()["key"]])
    check("catalog: a lab look — «this lab», as its lead lab.answer, not edited, only its filled parts, named by them",
          a.get("key") == f"f.{ks[0]}.lab" and a.get("lab") is True and a.get("type") == "enum" and a.get("options") == ANSWER and a.get("src") == "auto"
          and "edit" not in a and a.get("cell") == {"main": ["lab.answer", "lab"], "sub": "lab.last", "tone": "lab.answer", "link": "gh"}
          and a.get("about") == "Складена клітинка: Вклався в строк · Стан · Останній коміт · GitHub", a)
    check("catalog: a lab's state as a lead reads as a choice of its answers", b.get("type") == "enum" and b.get("options") == STATE, b)
    check("catalog: an own select as a lead — its answers; its own «Опис» kept", o.get("type") == "enum" and o.get("about") == "Мій опис"
          and o.get("options") == {x["id"]: f"{x['emoji']} {x['text']}".strip() for x in q["options"]}, o)
    check("catalog: lab3.answer as a lead — as lab.answer; a poll — a poll", l3.get("type") == "enum" and l3.get("options") == ANSWER
          and p.get("type") == "poll" and p.get("options") == {"0": "🐙 github"}, (l3, p))
    check("catalog: no part the catalog knows — text, no answers, «частин нема»", z.get("type") == "text" and "options" not in z
          and z.get("about") == "Складена клітинка: частин нема", z)
    check("catalog: a first big value nobody knows — the next one leads; only the known part named", s.get("type") == "enum"
          and s.get("options") == o.get("options") and s.get("about") == "Складена клітинка: Якість", s)
    mv = lambda scope: c.put(f"/api/fields/{ks[0]}", json={"title": "Лаба", "type": "look", "scope": scope})  # noqa: E731 — no cell: an older form
    r = [mv("student").status_code, mv("lab").json()]
    check("lab → student with «this lab» inside → 422; staying on labs — the cell kept", r[0] == 422 and r[1].get("cell", {}).get("main") == ["lab.answer", "lab"], r)

    check("a look deleted", c.delete(f"/api/fields/{K}").json().get("ok") is True and K not in [x["key"] for x in c.get("/api/fields").json()["fields"]])

MongoClient().drop_database(DB)
shutil.rmtree(TMP)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
