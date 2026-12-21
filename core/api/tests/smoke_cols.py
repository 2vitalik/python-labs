"""Smoke: the columns of /table (T470 §3, §5) — a field's «Опис», links, a checkmark that watches a date, `spread`; who put a value
and when (`stamps`, `touch`); the test students on request; the standard fields made once; the catalog: the keys a view names,
the unknown ones, a view refused for a new one, /api/table/catalog with the base's polls and fields. Its own catalog in a temporary
folder — not the site's file. Run from a site's api folder:
DB_NAME=<db>_t471_cols_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_cols.py"""
import json
import os
import shutil
import sys
import tempfile
import time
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
from core.table_catalog import ids, static, unknown  # noqa: E402

ADMIN = "admin@example.com"
settings.admin_emails, settings.tg_bot_token, settings.agent_tokens, settings.labs = ADMIN, "", "claude:tok", 5
AGENT = {"Authorization": "Bearer tok"}
ABOUT = "Що означає колонка й звідки береться"
COLS = [{"key": "group", "name": "Група", "short": "👥 Група", "type": "text", "cat": "Профіль", "src": "auto", "about": ABOUT},
        {"key": "seen", "name": "Заходив на сайт", "short": "🔑 Заходив", "type": "bool", "cat": "Профіль", "src": "auto", "about": ABOUT},
        {"key": "msg.last", "name": "Останнє повідомлення", "short": "💬 Останнє", "type": "date", "cat": "Telegram", "src": "auto", "about": ABOUT},
        {"key": "lab", "lab": True, "name": "Стан", "short": "📅 Стан", "type": "enum", "cat": "Лаба", "src": "auto", "about": ABOUT},
        {"key": "lab.answer", "lab": True, "name": "Вклався в строк", "short": "🏁 Вклався", "type": "enum", "cat": "Лаба", "src": "auto", "about": ABOUT},
        {"key": "lab.due", "lab": True, "name": "Строк студента", "short": "⏰ Строк", "type": "date", "cat": "Лаба", "src": "auto", "about": ABOUT}]
TMP = Path(tempfile.mkdtemp())
(TMP / "table_cols.json").write_text(json.dumps({"site": "smoke", "cats": ["Профіль", "Лаба", "Telegram", "Опитування", "Свої"], "cols": COLS}))
table_catalog.FILE, fields_seed.WATCH = TMP / "table_cols.json", "msg.last"
STD = [s["key"] for s in fields_seed.STANDARD]
now = datetime.now(timezone.utc)
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def student(email, test=False):
    nick = email.split("@")[0]
    return {"email": email, "name": nick, "status": "student", "last_name": nick.title(), "first_name": "X", "patronymic": "", "picture": "",
            "group": "КН-1", "test": test, "github": "", "tg_username": "", "aliases": [], "tg_token": "", "tg_chat_id": None, "first_seen_at": None}


put = lambda c, key, body, nick="s1": c.put(f"/api/students/{nick}/fields/{key}", json=body)  # noqa: E731
new = lambda c, body: c.post("/api/fields", json=body)  # noqa: E731
hist = lambda: db.history.count_documents({"coll": "field_values"})  # noqa: E731
pref = lambda key: (db.prefs.find_one({"key": key}) or {}).get("value")  # noqa: E731
gap = lambda a, b: abs((datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds())  # noqa: E731 — Mongo keeps milliseconds

db.users.insert_many([student("s1@example.com"), student("s2@example.com"), student("t1@example.com", test=True)])
db.fields.insert_one({"key": "mail-done", "title": "Моя пошта", "type": "text", "options": [], "scope": "student", "order": 0, "by": ADMIN, "created_at": now})
pid = db.polls.insert_one({"template": None, "title": "Старт", "question": "Що зробили?", "options": [{"emoji": "🐙", "text": "github"}, {"emoji": "", "text": "нічого"}],
                           "multiple": True, "tags": ["start"], "status": "open", "by": ADMIN, "created_at": now, "sent_at": now, "closed_at": None}).inserted_id

with TestClient(main.app) as c:
    check("guest: no catalog → 401", c.get("/api/table/catalog").status_code == 401)
    t = c.get("/api/table", headers=AGENT).json()
    fields = {f["key"]: f for f in t["fields"]}
    check("standard fields made, after the teacher's own, only where added", list(fields) == ["mail-done", "tg-done", "video-where", "note"]
          and not any(fields[k]["spread"] for k in ("tg-done", "video-where", "note")), list(fields))
    check("a taken key left as the teacher made it", fields["mail-done"]["type"] == "text" and fields["mail-done"]["title"] == "Моя пошта", fields["mail-done"])
    check("«Telegram оброблено» watches the site's date; «Де відео» — five places", fields["tg-done"]["watch"] == "msg.last" and fields["tg-done"]["type"] == "bool"
          and [o["id"] for o in fields["video-where"]["options"]] == ["site", "tg", "zoom", "drive", "none"] and fields["note"]["about"], fields["tg-done"])
    check("an old field with no `spread` stands in every view", fields["mail-done"]["spread"] is True)
    check("…remembered all four, taken one too", pref("table.fields_seeded") == STD, pref("table.fields_seeded"))
    c.get("/api/table", headers=AGENT)
    check("read again: nothing doubled", db.fields.count_documents({}) == 4)
    check("rows: the real students only", [r["nick"] for r in t["rows"]] == ["s1", "s2"], [r["nick"] for r in t["rows"]])
    rows = {r["nick"]: r for r in c.get("/api/table?test=1", headers=AGENT).json()["rows"]}
    check("?test=1: the made-up one too, marked", set(rows) == {"s1", "s2", "t1"} and rows["t1"]["test"] is True and rows["s1"]["test"] is False, list(rows))

    settings.fake_user_email = ADMIN
    c.get("/api/auth/dev-login", follow_redirects=False)
    check("a standard field deleted…", c.delete("/api/fields/note").status_code == 200)
    check("…does not come back", "note" not in [f["key"] for f in c.get("/api/table").json()["fields"]])

    f = new(c, {"title": "Звіт", "emoji": "🔗", "type": "link", "about": "  Посилання   на звіт "}).json()
    check("a link field: its «Опис» in one line, only where added, no watch", f["type"] == "link" and f["about"] == "Посилання на звіт" and f["spread"] is False
          and f["watch"] == "", f)
    check("«Опис» over 300 → 422", new(c, {"title": "X", "about": "a" * 301}).status_code == 422)
    check("spread said → kept", new(c, {"title": "Всюди", "type": "number", "spread": True}).json()["spread"] is True)
    w = new(c, {"title": "Оброблено", "type": "bool", "watch": "msg.last"}).json()
    check("a checkmark watching a date of the catalog", w["watch"] == "msg.last", w)
    bad = {"a lab's date": {"type": "bool", "watch": "lab.due"}, "not a date": {"type": "bool", "watch": "seen"}, "unknown": {"type": "bool", "watch": "nope"},
           "a text": {"type": "text", "watch": "msg.last"}, "on labs": {"type": "bool", "scope": "lab", "watch": "msg.last"}}
    codes = {k: new(c, {"title": f"W {k}"} | b).status_code for k, b in bad.items()}
    check("watch: a lab's date, not a date, unknown, on a text, on labs → 422", set(codes.values()) == {422}, codes)
    r = c.put("/api/fields/vsiudy", json={"title": "Всюди 2", "type": "number"}).json()
    check("an old form's PUT: spread, about and watch stay", r["title"] == "Всюди 2" and r["spread"] is True, r)
    r = c.put("/api/fields/obrobleno", json={"title": "Оброблено", "type": "bool", "spread": None}).json()
    check("…spread: null — stays too; watch stays", r["spread"] is False and r["watch"] == "msg.last", r)
    r = c.put("/api/fields/vsiudy", json={"title": "Всюди 2", "type": "number", "spread": False, "about": "Число"}).json()
    check("PUT with them — changed", r["spread"] is False and r["about"] == "Число", r)
    check("PUT: watch on a text → 422", c.put("/api/fields/zvit", json={"title": "Звіт", "type": "link", "watch": "msg.last"}).status_code == 422)

    r = put(c, "zvit", {"value": " https://example.com/r1 "}).json()
    check("link: kept, trimmed, with who and when", r["value"] == "https://example.com/r1" and r["by"] == "admin" and r["at"] and r["column"] == "zvit", r)
    codes = [put(c, "zvit", {"value": v}).status_code for v in ("example.com", "ftp://x.org", "https://" + "a" * 500)]
    check("link: no scheme, not http, over 500 → 422", codes == [422, 422, 422], codes)
    a1 = put(c, "obrobleno", {"value": True}).json()["at"]
    n = hist()
    time.sleep(0.02)
    a2 = put(c, "obrobleno", {"value": True}).json()["at"]
    check("the same value again: the date stays, no history", gap(a1, a2) < 0.001 and hist() == n, (a1, a2))
    time.sleep(0.02)
    r = put(c, "obrobleno", {"value": True, "touch": True}).json()
    check("touch: the date moves, with history", gap(a1, r["at"]) > 0.01 and r["value"] is True and hist() == n + 1, (a1, r))
    r = put(c, "zvit", {"value": None}).json()
    check("cleared: no who and when", r == {"column": "zvit", "value": None, "at": None, "by": None}, r)
    s1 = next(x for x in c.get("/api/table").json()["rows"] if x["nick"] == "s1")
    st = s1["stamps"].get("obrobleno", {})
    check("the row's stamps by column, the touched date", list(s1["stamps"]) == ["obrobleno"] and st.get("by") == "admin" and gap(a1, st["at"]) > 0.01
          and s1["fields"] == {"obrobleno": True}, s1)

    q = {"cols": "-name,group,lab.answer,fields:", "group": "lab.answer,lab.case", "sort": "-lab.late,seen", "f.gh": "0", "f.empty": "", "stick": "0", "lab": "3",
         "w": "any;!seen=1|lab.case=a\\;b\\|c;x.y=a\\\\;msg.last=>2026-01-01;=nobody|bot="}
    check("ids: cols, group, sort, f.*, w — escapes and «не»", ids(q) == {"group", "lab.answer", "fields:", "lab.case", "lab.late", "seen", "gh", "x.y", "msg.last"},
          sorted(ids(q)))
    check("ids: grouped by nothing, nothing filtered", ids({"cols": "seen", "group": "-", "w": "any"}) == {"seen"})
    q = {"cols": "name,group,lab,lab3,lab3.answer,lab9.answer,lab.answer,nope,polls:,polls:lab,polls:start,fields:,fields:lab,fields:lab2",
         "group": f"poll.{pid},poll.{pid}.doubt", "sort": "-ghost,f.x,f.x.lab,f.x.2,f.x.new", "w": "lab1.due=>1|!zzz=1"}
    check("unknown: only what the catalog does not know, lab 9 of five too", unknown(q) == ["ghost", "lab9.answer", "nope", "zzz"], unknown(q))
    table_catalog.FILE = TMP / "missing.json"
    check("no file: an empty catalog, nothing unknown", static() == {"cols": [], "cats": []} and unknown(q) == [])
    old = c.post("/api/views", json={"title": "Старий", "query": {"cols": "group,gone"}}).json()
    table_catalog.FILE = TMP / "table_cols.json"

    r = c.post("/api/views", json={"title": "Новий", "query": {"cols": "group,nope", "w": "seen=1|zzz=1"}})
    check("a view naming new unknown columns → 422, the script named", r.status_code == 422 and "nope, zzz" in r.json()["detail"]
          and "catalog.mjs" in r.json()["detail"], r.json())
    check("a view of known ones — made", c.post("/api/views", json={"title": "Новий", "query": {"cols": "group,lab.answer,f.zvit", "lab": "2"}}).status_code == 200)
    r = c.put(f"/api/views/{old['slug']}", json={"query": {"cols": "group,gone,seen"}})
    check("a view with a column long gone saves as it did", r.status_code == 200 and r.json()["query"]["cols"] == "group,gone,seen", r.json())
    r = c.put(f"/api/views/{old['slug']}", json={"query": {"cols": "group,gone,nope2"}})
    check("…but not with a new one; the old one not named", r.status_code == 422 and "nope2" in r.json()["detail"] and "gone" not in r.json()["detail"], r.json())
    check("…a copy of it keeps it too", c.post("/api/views", json={"title": "Копія", "parent": old["slug"], "query": {"cols": "group,gone"}}).status_code == 200)
    check("…the title alone — no check", c.put(f"/api/views/{old['slug']}", json={"title": "Старий 2"}).status_code == 200)

    new(c, {"title": "Якість", "emoji": "✨", "type": "select", "scope": "lab", "options": [{"text": "добре", "emoji": "🟢"}]})
    cat = c.get("/api/table/catalog", headers=AGENT).json()
    cols = {x["key"]: x for x in cat["cols"]}
    check("catalog: the file first, its sections", [x["key"] for x in cat["cols"][:len(COLS)]] == [x["key"] for x in COLS] and cat["cats"][0] == "Профіль")
    p, d = cols.get(f"poll.{pid}", {}), cols.get(f"poll.{pid}.doubt", {})
    check("catalog: a poll and its doubt", p.get("type") == "poll" and p.get("options") == {"0": "🐙 github", "1": "2 нічого"} and "Старт" in p.get("about", "")
          and d.get("short") == "⚖️ Розбіжність" and d.get("type") == "bool", (p, d))
    z, o, q2 = cols.get("f.zvit", {}), cols.get("f.obrobleno.new", {}), cols.get("f.iakist.lab", {})
    check("catalog: an own field — its «Опис», by hand", z.get("type") == "link" and z.get("about") == "Посилання на звіт" and z.get("src") == "hand"
          and z.get("short") == "🔗 Звіт" and z.get("edit") is True, z)
    check("catalog: a watching checkmark has its «є нове», naming the date", o.get("short") == "🆕 Нове: Оброблено" and "Останнє повідомлення" in o.get("about", "")
          and cols.get("f.obrobleno", {}).get("about") == "Своя колонка: галочка з датою", o)
    check("catalog: a field on labs once, as «this lab», its answers", q2.get("lab") is True and q2.get("type") == "enum" and q2.get("options") == {"dobre": "🟢 добре"}, q2)
    check("catalog: the standard ones too, «Telegram оброблено» with its «є нове»", "f.tg-done.new" in cols and "f.video-where" in cols and "f.note" not in cols)
    check("catalog: every column with key, name, short, type, cat, src, about",
          all({"key", "name", "short", "type", "cat", "src", "about"} <= set(x) for x in cat["cols"]), [x["key"] for x in cat["cols"] if "about" not in x])

    settings.fake_user_email = "s1@example.com"
    c.get("/api/auth/dev-login", follow_redirects=False)
    check("a student: no catalog → 403", c.get("/api/table/catalog").status_code == 403)

MongoClient().drop_database(DB)
shutil.rmtree(TMP)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
