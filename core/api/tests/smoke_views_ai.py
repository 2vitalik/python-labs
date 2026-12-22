"""Smoke: «Вид за запитом» (T475) — access; off, no key, the ceiling, empty, too long, a second request at once; the items checked
(each kind good and bad: an unknown column, each type's condition, a set in a filter, a lab out of range, an archived view), `said`
and the base by default, the items' order and doubles; the row of `ai_calls` with its `out`, the alert, `picked`; the stable
system text with the base's columns. The model faked, the catalog its own file — not the site's. Run from a site's api folder:
DB_NAME=<db>_t475_viewsai_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_views_ai.py"""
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
from bson import ObjectId  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from core import ai_client, ai_spend, ai_view, ai_view_tell, table_catalog  # noqa: E402
from core.ai_view_check import items  # noqa: E402
from core.ai_view_rules import RULES  # noqa: E402
from core.config import settings  # noqa: E402

ADMIN = "admin@example.com"
settings.admin_emails, settings.tg_bot_token, settings.agent_tokens, settings.labs = ADMIN, "", "claude:tok", 5
settings.ai_views, settings.anthropic_api_key, settings.ai_budget_usd = "on", "k", 30
ai_client.anthropic = ai_client.anthropic or object()  # ods has no package: the model is faked here, only ready() asks for it
AGENT = {"Authorization": "Bearer tok"}
COLS = [{"key": "name", "name": "Студент", "short": "Студент", "type": "text", "cat": "Профіль"},
        {"key": "group", "name": "Група", "short": "👥 Група", "type": "text", "cat": "Профіль", "about": "Академічна група"},
        {"key": "email", "name": "Пошта", "short": "📧 Пошта", "type": "text", "cat": "Профіль"},
        {"key": "seen", "name": "Заходив на сайт", "short": "🔑 Заходив", "type": "bool", "cat": "Профіль"},
        {"key": "gh", "name": "GitHub", "short": "🐙 GitHub", "type": "link", "cat": "Профіль"},
        {"key": "reg", "name": "Реєстрація", "short": "🎫 Реєстрація", "type": "enum", "cat": "Профіль", "options": {"full": "✅ усе", "part": "🟡 частина"}},
        {"key": "way", "name": "Шлях", "short": "🛡 Шлях", "type": "enum", "cat": "Профіль"},
        {"key": "score", "name": "Бали", "short": "🎯 Бали", "type": "number", "cat": "Профіль"},
        {"key": "msg.last", "name": "Останнє повідомлення", "short": "✉️ Останнє", "type": "date", "cat": "Telegram"},
        {"key": "lab", "lab": True, "name": "Стан", "short": "📅 Стан", "type": "lab", "cat": "Лаба", "options": {"ok": "✅ вчасно", "late": "🕒 пізно"}},
        {"key": "lab.answer", "lab": True, "name": "Вклався в строк", "short": "🏁 Вклався", "type": "enum", "cat": "Лаба", "options": {"yes": "✅ так", "no": "❌ ні"}}]
TMP = Path(tempfile.mkdtemp())
(TMP / "table_cols.json").write_text(json.dumps({"site": "smoke", "cats": ["Профіль", "Лаба", "Telegram", "Опитування", "Свої"], "cols": COLS}))
table_catalog.FILE = TMP / "table_cols.json"
now = datetime.now(timezone.utc)
TEXT = "як дедлайн три, але лише друга група, додай пошту, без поділу на групи, спочатку ті, хто давно не писав, і ще кольоровий рядок"
results, calls, fail = [], [], []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def answer(**over) -> dict:
    none = {"set": False, "keys": [], "quote": "", "sure": True}
    return {"base": {"slug": "due3", "quote": ""}, "lab": {"n": "", "quote": ""}, "cols": [], "filters": [], "group": none, "sort": none,
            "unknown": [], "title": "Друга група", "emoji": "👥"} | over


col = lambda key, op="add", quote="додай пошту", sure=True: {"op": op, "key": key, "quote": quote, "sure": sure}  # noqa: E731
flt = lambda *alts, op="add", quote="лише друга група", sure=True: {"op": op, "alts": [{"key": k, "spec": s, "no": n} for k, s, n in alts],  # noqa: E731
                                                                    "quote": quote, "sure": sure}
ANSWER = answer(cols=[col("email")], filters=[flt(("group", "=ПЗПІ-25-2", False), sure=False)],
                group={"set": True, "keys": [], "quote": "без поділу на групи", "sure": True},
                sort={"set": True, "keys": [{"key": "msg.last", "desc": False}], "quote": "спочатку ті, хто давно не писав", "sure": True},
                unknown=[{"quote": "кольоровий рядок", "why": "кольору рядків нема"}], base={"slug": "due3", "quote": "як дедлайн три"})


async def fake(model, system, user, schema=None, effort=""):
    calls.append({"model": model, "system": system, "user": user, "schema": schema, "effort": effort})
    if fail:
        raise ai_client.AskError("Модель відмовилась розбирати цей текст — спробуй сформулювати інакше", {"model": model, "input_tokens": 500}, "відмова")
    return ANSWER, {"model": model, "input_tokens": 3000, "cache_read_input_tokens": 9000, "output_tokens": 400}

ai_client.ask = fake
db.users.insert_many([{"email": e, "name": e.split("@")[0], "status": "student", "last_name": "X", "first_name": "Y", "group": g, "test": t}
                      for e, g, t in (("s1@example.com", "ПЗПІ-25-2", False), ("s2@example.com", "ПЗПІ-25-1", False), ("s3@example.com", "", False),
                                      ("t1@example.com", "ТЕСТ-1", True))])
db.views.insert_many([{"slug": "due3", "title": "Дедлайн 3", "emoji": "🏁", "folder": "Дедлайни", "about": "Хто вклався в строк третьої",
                       "query": {"lab": "3", "cols": "lab.answer,email", "group": "lab.answer"}, "order": 50, "by": ADMIN, "created_at": now},
                      {"slug": "old", "title": "Старий", "emoji": "🗂", "query": {"cols": "seen"}, "order": 51, "by": ADMIN, "created_at": now, "archived_at": now}])
pid = db.polls.insert_one({"template": None, "title": "Старт", "question": "Що зробили?", "options": [{"emoji": "🐙", "text": "github"}, {"emoji": "", "text": "нічого"}],
                           "multiple": True, "tags": ["start"], "status": "open", "by": ADMIN, "created_at": now, "sent_at": now, "closed_at": None}).inserted_id
post = lambda c, body, **kw: c.post("/api/views/ai", json=body, **kw)  # noqa: E731
BODY = {"text": TEXT, "view": "due3", "query": {"lab": "3", "cols": "lab.answer,email", "group": "lab.answer", "w": "seen=1|gh=0", "evil": "x"}}
ai = lambda: list(db.events.find({"kind": "ai"}).sort("at", 1))  # noqa: E731

with TestClient(main.app) as c:
    check("guest → 401", post(c, BODY).status_code == 401 and c.get("/api/views/ai").status_code == 401)
    settings.fake_user_email = "s1@example.com"
    c.get("/api/auth/dev-login", follow_redirects=False)
    check("a student → 403", post(c, BODY).status_code == 403)
    settings.fake_user_email = ADMIN
    c.get("/api/auth/dev-login", follow_redirects=False)
    c.post("/api/fields", json={"title": "Звіт", "emoji": "🔗", "type": "link"})
    c.post("/api/fields", json={"title": "Якість", "emoji": "✨", "type": "select", "scope": "lab", "options": [{"text": "добре", "emoji": "🟢"}]})

    settings.ai_views = "off"
    r = post(c, BODY)
    check("off → 403, the state says off", r.status_code == 403 and c.get("/api/views/ai").json()["mode"] == "off", r.json())
    settings.ai_views, settings.anthropic_api_key = "on", ""
    r = post(c, BODY)
    check("no key → 503 «не підключено»", r.status_code == 503 and "не підключено" in r.json()["detail"], r.json())
    settings.anthropic_api_key, settings.ai_budget_usd = "k", 0
    r = post(c, BODY)
    check("the ceiling reached → 503 «бюджет»", r.status_code == 503 and "бюджет" in r.json()["detail"], r.json())
    settings.ai_budget_usd = 30
    codes = [post(c, BODY | {"text": t}).status_code for t in ("  ", "а" * (settings.ai_views_chars + 1))]
    check("empty, too long → 422", codes == [422, 422], codes)
    ai_view_tell.busy.add(ADMIN)
    check("a request of the same person on its way → 409", post(c, BODY).status_code == 409)
    ai_view_tell.busy.discard(ADMIN)
    check("…none of them reached the model: no rows, no calls", db.ai_calls.count_documents({}) == 0 and not calls)
    check("the state: on, the length", c.get("/api/views/ai").json() == {"mode": "on", "why": "", "max_chars": settings.ai_views_chars})

    r = post(c, BODY)
    out = r.json()
    check("asked: 200, the row's id, title, emoji, price, seconds", r.status_code == 200 and ObjectId.is_valid(out["id"]) and out["title"] == "Друга група"
          and out["emoji"] == "👥" and out["cost"] > 0 and "seconds" in out, out)
    check("…items in order: base, column, filter, groups, sort, not understood", [x["kind"] for x in out["items"]] == ["base", "col", "filter", "group", "sort", "unknown"]
          and [x["id"] for x in out["items"]] == [f"i{i}" for i in range(1, 7)], [x["kind"] for x in out["items"]])
    b, e, f, g, s, u = out["items"]
    check("…base named by words: said, its name", b["slug"] == "due3" and b["said"] and b["ok"] and b["name"] == "🏁 Дедлайн 3", b)
    check("…a column with its name; a filter unsure, its alt", e["key"] == "email" and e["name"] == "📧 Пошта" and e["ok"] and f["sure"] is False and f["ok"]
          and f["alts"] == [{"key": "group", "spec": "=ПЗПІ-25-2", "not": False, "name": "👥 Група"}], (e, f))
    check("…no groups; sort the view's way", g["keys"] == [] and g["ok"] and s["keys"] == ["msg.last"] and s["names"] == ["✉️ Останнє"], (g, s))
    check("…not understood: no tick, why", u["ok"] is False and u["sure"] is False and u["said"] and u["why"] == "кольору рядків нема", u)
    row = db.ai_calls.find_one({"_id": ObjectId(out["id"])})
    check("a row of ai_calls: view, who, the words, the raw answer and the items", row["kind"] == "view" and row["by"] == ADMIN and row["text"] == TEXT
          and row["out"]["answer"] == ANSWER and row["out"]["items"] == out["items"] and row["cost"] == out["cost"], row.get("out"))
    k = calls[-1]
    check("the model: the site's model and effort, the schema", k["model"] == settings.ai_views_model and k["effort"] == settings.ai_views_effort
          and k["schema"] == ai_view.SCHEMA)
    sy, msg = k["system"], k["user"]
    check("system: the rules, the catalog with the base's poll and own fields", sy.startswith(RULES) and "## Каталог колонок" in sy and f"- poll.{pid} · poll" in sy
          and "- f.zvit · link · Звіт (🔗 Звіт)" in sy and "- f.iakist.lab · enum" in sy and "dobre=🟢 добре" in sy and "„labN.…“" in sy, sy[len(RULES):][:600])
    check("…sections in the order of cats", sy.index("### Профіль") < sy.index("### Лаба") < sy.index("### Telegram") < sy.index("### Опитування") < sy.index("### Свої"))
    check("…the reg's answers", "- reg · enum · Реєстрація (🎫 Реєстрація) · значення: full=✅ усе; part=🟡 частина" in sy)
    today = datetime.now(ai_spend.TZ).date().isoformat()
    check("message: live views with folder and look, not the archived", "- due3 · 🏁 Дедлайн 3 · папка «Дедлайни» · Хто вклався в строк третьої · вигляд: {lab=3} "
          "{cols=lab.answer,email} {group=lab.answer}" in msg and "- all · " in msg and "- old ·" not in msg, msg[:800])
    check("…the one open and the screen, cleaned", "## Відкритий зараз\ndue3; на екрані: {lab=3} {cols=lab.answer,email} {group=lab.answer} {w=seen=1|gh=0}" in msg
          and "evil" not in msg, msg)
    check("…the real students' groups, labs, today, the words last", "## Групи\nПЗПІ-25-1, ПЗПІ-25-2\n" in msg and "## Лаб у курсі: 5" in msg
          and f"## Сьогодні: {today}" in msg and msg.endswith(f"## Запит викладача\n«{TEXT}»"), msg[-400:])
    al = ai()
    check("an alert: who, the words, the items, time and price", len(al) == 1 and "✨ Вид за запитом · " in al[0]["text"] and "/students/admin" in al[0]["text"]
          and f"<blockquote>{TEXT}</blockquote>" in al[0]["text"] and "🧩 пунктів 6 · без галочки 1 · не зрозумів 1" in al[0]["text"]
          and "за місяць" in al[0]["text"] and al[0]["user"] == ADMIN, al[-1]["text"] if al else "")
    post(c, BODY)
    check("system: the same bytes the second time", calls[-1]["system"] == sy)

    r = c.post(f"/api/views/ai/{out['id']}/picked", json={"ids": ["i1", "i2"], "title": " Друга  група "})
    check("picked: kept, nothing else changed", r.status_code == 200 and db.ai_calls.find_one({"_id": ObjectId(out["id"])})["out"]["picked"]
          == {"ids": ["i1", "i2"], "title": "Друга група"} and db.ai_calls.find_one({"_id": ObjectId(out["id"])})["out"]["items"] == out["items"])
    mine = post(c, BODY, headers=AGENT).json()
    check("an agent asks: its email in the alert", "✨ Вид за запитом · claude@agent" in ai()[-1]["text"], ai()[-1]["text"])
    other = db.ai_calls.insert_one({"kind": "remark", "by": ADMIN, "out": {}, "at": now}).inserted_id
    codes = [c.post(f"/api/views/ai/{i}/picked", json={"ids": []}).status_code for i in (mine["id"], str(ObjectId()), "zzz", str(other))]
    check("picked: another's, none, not an id, not a view → 404", codes == [404] * 4, codes)

    fail.append(1)
    n = db.ai_calls.count_documents({})
    r = post(c, BODY)
    check("the model failed → 502 with its line", r.status_code == 502 and "відмовилась" in r.json()["detail"], r.json())
    check("…its row with the error and the alert with it", db.ai_calls.count_documents({}) == n + 1 and db.ai_calls.find_one(sort=[("_id", -1)])["error"]
          and "⚠️ Модель відмовилась" in ai()[-1]["text"] and "🔧 відмова" in ai()[-1]["text"], ai()[-1]["text"])
    fail.clear()

# items() alone: no base
CAT = {"cols": [*COLS, {"key": "poll.p1", "type": "poll", "short": "Старт", "options": {"0": "🐙 github", "1": "нічого"}},
                {"key": "f.iakist.lab", "lab": True, "type": "enum", "short": "✨ Якість", "options": {"dobre": "🟢 добре"}}]}
VIEWS = [{"slug": "due3", "title": "Дедлайн 3", "emoji": "🏁", "archived_at": None}, {"slug": "all", "title": "Усе", "emoji": "📋", "archived_at": None},
         {"slug": "old", "title": "Старий", "emoji": "🗂", "archived_at": "2026-12-01T00:00:00Z"}]
it = lambda a, text=TEXT, view="due3": items(a, text, view, CAT, VIEWS, 5)  # noqa: E731
first = lambda a, **kw: it(a, **kw)[0]  # noqa: E731
last = lambda a, **kw: it(a, **kw)[-1]  # noqa: E731

x = first(answer())
check("base unnamed — the open one: said with no words, its name", x["slug"] == "due3" and x["said"] and x["sure"] and x["ok"] and x["name"] == "🏁 Дедлайн 3", x)
x = first(answer(base={"slug": "all", "quote": "як дедлайн три"}))
check("another live view named by words — ok, said", x["ok"] and x["said"] and x["name"] == "📋 Усе", x)
x = first(answer(base={"slug": "all", "quote": "як у загальному"}))
check("…words not in the request — not said", x["ok"] and not x["said"], x)
x = first(answer(base={"slug": "", "quote": "з нуля"}), text="з нуля, лише пошта")
check("from nothing — ok", x["ok"] and x["slug"] == "" and x["said"] and x["name"] == "з нуля", x)
x, y = first(answer(base={"slug": "old", "quote": ""})), first(answer(base={"slug": "nope", "quote": ""}))
check("an archived view, an unknown one — not ok", not x["ok"] and "в архіві" in x["why"] and not y["ok"] and y["why"] == "виду „nope“ нема", (x, y))
labs = [it(answer(lab={"n": n, "quote": "по третій"}), text="по третій лабі") for n in ("3", "7", "три", "")]
check("lab: 3 ok, 7 out of five, «три», none — no item", labs[0][1]["ok"] and labs[0][1]["n"] == 3 and labs[0][1]["said"] and not labs[1][1]["ok"]
      and labs[1][1]["why"] == "лаби 7 нема: у курсі 5" and not labs[2][1]["ok"] and len(labs[3]) == 1, [x[1:] for x in labs])
both = [it(answer(lab={"n": "4", "quote": "по четвертій"}, cols=[col(k, quote="по четвертій")]), text="звіт по четвертій лабі")[1] for k in ("lab4.answer", "lab3.answer", "f.iakist.4")]
check("lab: its number in another item's key — that column's lab, not ticked; another number — ticked", [x["sure"] for x in both] == [False, True, False], both)
cs = it(answer(cols=[col("email"), col("xyz"), col("lab3.answer"), col("lab9.answer"), col("f.iakist.2"), col("polls:start", "drop"), col("b:mine"),
                     col("fields:", "drop"), col("email"), col("email", "drop")]))[1:]
check("columns: known, unknown, labN of the catalog's lab.…, a lab out of range, a lab field, sets; a double dropped",
      [(x["key"], x["op"], x["ok"]) for x in cs] == [("email", "add", True), ("xyz", "add", False), ("lab3.answer", "add", True), ("lab9.answer", "add", False),
                                                    ("f.iakist.2", "add", True), ("polls:start", "drop", True), ("b:mine", "add", True), ("fields:", "drop", True),
                                                    ("email", "drop", True)], [(x["key"], x["op"], x["ok"], x["why"]) for x in cs])
check("…the reasons and names", cs[1]["why"] == "колонки „xyz“ нема в каталозі" and cs[3]["why"] == "лаби 9 нема: у курсі 5" and cs[2]["name"] == "🏁 Вклався (лаба 3)", cs[:4])
SPECS = {"group": {"ПЗПІ": 1, "=ПЗПІ-25-1,ПЗПІ-25-2": 1, "= a , b": 1, "=a,,b": 0, "=": 0, "+": 1},
         "seen": {"1": 1, "0": 1, "-": 1, "yes": 0, "": 0}, "gh": {"0": 1, "2": 0},
         "msg.last": {"~7": 1, "^30": 1, ">2026-12-01": 1, "<2026-02-30": 0, "1": 1, "7": 0, "~x": 0, ">01.12.2026": 0},
         "score": {"3": 1, ">3": 1, "<3.5": 1, "3-5": 1, "3-": 1, "-5": 1, ">abc": 0, "3..5": 0, "a-b": 0, "-": 1},
         "reg": {"full,part": 1, "full,-": 1, " full , part ": 1, "maybe": 0}, "way": {"anything": 1}, "poll.p1": {"0": 1, "5": 0},
         "lab3": {"ok,late": 1, "done": 0}, "lab.answer": {"yes": 1, "maybe": 0}, "f.iakist.lab": {"dobre": 1}}
got = {(k, s): it(answer(filters=[flt((k, s, False))]))[1] for k, ss in SPECS.items() for s in ss}
bad = {ks: (x["ok"], x["why"]) for ks, x in got.items() if x["ok"] != bool(SPECS[ks[0]][ks[1]])}
check("conditions by type: text, bool, link, date, number, answers, a poll, a lab, a column without answers", not bad, bad)
check("…the reasons in words; spaces of a list dropped", got[("score", ">abc")]["why"] == "умова „>abc“ не підходить до числа"
      and got[("reg", "maybe")]["why"] == "значення „maybe“ нема серед відповідей колонки" and got[("seen", "")]["why"] == "умова порожня"
      and got[("reg", " full , part ")]["alts"][0]["spec"] == "full,part" and got[("group", "= a , b")]["alts"][0]["spec"] == "=a,b", got[("score", ">abc")])
fs = it(answer(filters=[flt(("polls:start", "0", False)), flt(("nope", "1", False)), flt(("seen", "1", True), ("score", "x", False)), flt(),
                        flt(("seen", "", False), op="drop"), flt(("nope", "", False), op="drop"), flt(("seen", "1", True), ("score", "x", False))]))[1:]
check("filters: a set, unknown, one bad alt of two, no alts; drop by a known key, an unknown; a double dropped",
      [x["ok"] for x in fs] == [False, False, False, False, True, False] and "набір" in fs[0]["why"] and fs[3]["why"] == "нема жодної умови"
      and fs[2]["alts"][0]["not"] is True, [(x["ok"], x["why"]) for x in fs])
gs = [last(answer(group={"set": True, "keys": k, "quote": "", "sure": True})) for k in (["lab.answer", "way"], ["polls:lab"], ["zzz"])]
check("groups: known ok with names, a set or unknown not", gs[0]["ok"] and gs[0]["names"] == ["🏁 Вклався", "🛡 Шлях"] and not gs[1]["ok"] and not gs[2]["ok"], gs)
check("groups and sort not set — no item", len(it(answer(group={"set": False, "keys": ["way"], "quote": "", "sure": True}))) == 1)
x = last(answer(sort={"set": True, "keys": [{"key": "msg.last", "desc": True}, {"key": "score", "desc": False}], "quote": "свіжі", "sure": False}))
y = last(answer(sort={"set": True, "keys": [{"key": "b:x", "desc": False}], "quote": "", "sure": True}))
check("sort: -key from the greater, its sure; a set not", x["keys"] == ["-msg.last", "score"] and x["ok"] and x["sure"] is False and not y["ok"], (x, y))
check("said: the words found in the request, tidied", last(answer(cols=[col("email", quote="Додай, пошту")]))["said"]
      and not last(answer(cols=[col("email", quote="покажи телефон")]))["said"])

MongoClient().drop_database(DB)
shutil.rmtree(TMP)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
