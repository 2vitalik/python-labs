"""Smoke: the bricks of views (T474) — none at first, the site's own made once and left as the teacher left them; one of each kind
with its part cleaned to that kind's keys, the slug from the title and `-2`, each refusal of the form; a new part keeps the old one
in `past` with who made it, the latest 20; the kind fixed; archive refused while a live view names the brick wherever it may stand,
order, access; a view naming a brick passes the catalog. Its own sample catalog in a temporary folder. Run from a site's api folder:
DB_NAME=<db>_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_bricks.py"""
import json
import os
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
from core import bricks_seed, table_catalog  # noqa: E402
from core.bricks import named  # noqa: E402
from core.config import settings  # noqa: E402

ADMIN, VASYA = "admin@nure.ua", "vasya@nure.ua"
settings.admin_emails, settings.tg_bot_token, settings.agent_tokens, settings.labs = ADMIN, "", "claude:tok", 5
AGENT = {"Authorization": "Bearer tok"}  # another person who may edit
TMP = Path(tempfile.mkdtemp())
COLS = [{"key": k} for k in ("reg", "fio", "seen", "group", "grade")] + [{"key": k, "lab": True} for k in ("lab", "lab.case")]
(TMP / "table_cols.json").write_text(json.dumps({"site": "smoke", "cats": [], "cols": COLS}))
CATALOG = table_catalog.FILE = TMP / "table_cols.json"  # a sample, not either site's
bricks_seed.SEEDS[:] = []  # the site's own (its table_bricks.py) aside: the smoke brings its own below
SEEDS = [{"slug": "start", "title": "Старт", "about": "Хто зареєструвався", "section": "Курс", "kind": "cols", "part": {"cols": "reg,seen,ghost"}},
         {"slug": "by-group", "title": "За групою", "about": "", "section": "Курс", "kind": "group", "part": {"group": "group"}},
         {"slug": "best", "title": "Найкращі", "about": "", "section": "", "kind": "sort", "part": {"sort": "-grade"}}]
B = "/api/views/bricks"
now = datetime.now(timezone.utc)
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


hist = lambda: db.history.count_documents({"coll": "view_bricks"})  # noqa: E731
raw = lambda slug: db.view_bricks.find_one({"slug": slug})  # noqa: E731
db.users.insert_one({"email": VASYA, "name": "vasya", "status": "student", "last_name": "Vasya", "first_name": "X", "group": "ПЗПІ-25-1", "test": False})

with TestClient(main.app) as c:
    new = lambda body, h=None: c.post(B, json=body, headers=h or {})  # noqa: E731
    put = lambda slug, body, h=None: c.put(f"{B}/{slug}", json=body, headers=h or {})  # noqa: E731
    arch = lambda slug, on=True: c.post(f"{B}/{slug}/archive", json={"on": on})  # noqa: E731
    bad = lambda r: (r.status_code, r.json().get("detail"))  # noqa: E731
    check("guest → 401", {c.get(B).status_code, new({}).status_code, put("x", {}).status_code, arch("x").status_code,
                          c.post(f"{B}/order", json={}).status_code} == {401})
    settings.fake_user_email = ADMIN
    c.get("/api/auth/dev-login", follow_redirects=False)

    check("no bricks at first", c.get(B).json() == {"bricks": []})
    db.view_bricks.insert_one({"slug": "best", "title": "Мої найкращі", "kind": "sort", "part": {"sort": "-grade,fio"}, "order": 7, "by": ADMIN,
                               "created_at": now, "archived_at": now, "past": []})
    bricks_seed.SEEDS[:] = SEEDS
    bs = {b["slug"]: b for b in c.get(B).json()["bricks"]}
    check("the site's own made first, as given (not checked), by the site", list(bs) == ["start", "by-group", "best"] and bs["start"]["by"] == ""
          and bs["start"]["order"] == -100 and bs["start"]["part"] == {"cols": "reg,seen,ghost"} and bs["by-group"]["section"] == "Курс", bs)
    check("one that was there, archived, stays as the teacher left it", bs["best"]["title"] == "Мої найкращі" and bs["best"]["archived_at"]
          and bs["best"]["part"] == {"sort": "-grade,fio"} and bs["best"]["by"] == "admin", bs["best"])
    c.get(B)
    check("read again: nothing doubled", db.view_bricks.count_documents({}) == 3)

    h0 = hist()
    r = new({"title": "  Реєстрація   студента ", "kind": "cols", "about": " для старту ", "section": "  Перший   тиждень ",
             "part": {"cols": "-name,reg,,fio,name", "group": "group", "junk": "x"}}).json()
    S = r.get("slug")
    check("cols: the slug from the title, the part only its key, «Студент» dropped, after the rest", S == "reiestratsiia-studenta"
          and r["title"] == "Реєстрація студента" and r["part"] == {"cols": "reg,fio"} and r["about"] == "для старту" and r["section"] == "Перший тиждень"
          and r["by"] == "admin" and r["order"] == 8 and r["past"] == [] and r["archived_at"] is None and r["created_at"] and "id" not in r, r)
    check("…in history", hist() == h0 + 1)
    r = new({"title": "Не бачили", "kind": "filter", "part": {"w": "!seen=1|fio=a\\|b", "f.group": "КН-1", "f.reg": "", "cols": "fio", "sort": "fio"}}).json()
    check("filter: `w` and a plain f.<column>; empty ones and other kinds' keys dropped", r.get("part") == {"w": "!seen=1|fio=a\\|b", "f.group": "КН-1"}
          and r["kind"] == "filter", r)
    r = new({"title": "Здали", "kind": "filter", "part": {"f.lab": "done"}}).json()
    check("filter: a plain f.<column> alone", r.get("slug") == "zdaly" and r["part"] == {"f.lab": "done"}, r)
    r1, r2 = new({"title": "Без груп", "kind": "group", "part": {"group": "-"}}).json(), new({"title": "За випадком", "kind": "group", "part": {"group": "group,lab.case"}}).json()
    check("group: «-» — no groups; a lab's column", r1.get("part") == {"group": "-"} and r2.get("part") == {"group": "group,lab.case"}, (r1, r2))
    r = new({"title": "За оцінкою", "kind": "sort", "part": {"sort": "-grade,fio", "cols": "fio"}}).json()
    check("sort", r.get("slug") == "za-otsinkoiu" and r["part"] == {"sort": "-grade,fio"}, r)
    check("a taken slug → -2, the site's own too", new({"title": "Реєстрація студента", "kind": "cols", "part": {"cols": "fio"}}).json().get("slug") == f"{S}-2"
          and new({"title": "start", "kind": "sort", "part": {"sort": "fio"}}).json().get("slug") == "start-2")

    C = {"kind": "cols", "part": {"cols": "fio"}}
    check("no title → 422 «Назви цеглинку»", bad(new({"title": "  ", **C})) == (422, "Назви цеглинку"))
    check("a long title, «для чого», section → 422", {new({"title": "x" * 81, **C}).status_code, new({"title": "x", "about": "a" * 201, **C}).status_code,
                                                     new({"title": "x", "section": "s" * 41, **C}).status_code} == {422})
    check("…the limits themselves pass", new({"title": "x" * 80, "about": "a" * 200, "section": "s" * 40, **C}).status_code == 200)
    check("an unknown or no kind → 422", {new({"title": "x", "kind": "look", "part": {"cols": "fio"}}).status_code, new({"title": "x", "part": {"cols": "fio"}}).status_code} == {422})
    EMPTY = [("cols", {}), ("cols", {"cols": ""}), ("cols", {"cols": "name,-name"}), ("cols", {"sort": "fio"}), ("filter", {"f.fio": "", "w": " "}),
             ("filter", {"w": "any"}), ("sort", {"sort": "-"}), ("group", {"group": ""}), ("group", {"cols": "fio"})]
    got = [bad(new({"title": "x", "kind": k, "part": p})) for k, p in EMPTY]
    check("empty after cleaning → 422 «Цеглинка порожня»", all(g == (422, "Цеглинка порожня") for g in got), got)
    NESTED = [("cols", {"cols": "fio,b:start"}), ("filter", {"f.b:start": "1"}), ("filter", {"w": "seen=1;!b:start=1"}), ("group", {"group": "b:by-group"}),
              ("sort", {"sort": "-b:best"})]
    got = [bad(new({"title": "x", "kind": k, "part": p})) for k, p in NESTED]
    check("a brick inside a brick → 422", all(g == (422, "У цеглинці не може бути іншої цеглинки") for g in got), got)
    got = bad(new({"title": "x", "kind": "cols", "part": {"cols": "fio,zzz,nope", "w": "ghost=1"}}))
    check("columns the catalog does not know → 422 with them", got == (422, "Колонок нема в каталозі: nope, zzz"), got)
    table_catalog.FILE = None
    F = new({"title": "Вільні", "kind": "cols", "part": {"cols": "fio,zzz"}}).json().get("slug")
    check("no catalog → any column passes", F == "vilni")

    h0 = hist()
    r = put(S, {"title": "Реєстрація", "about": "інше"}).json()
    check("title and «для чого» only: part, section, past and slug untouched; updated_at; history", r["title"] == "Реєстрація" and r["about"] == "інше"
          and r["section"] == "Перший тиждень" and r["part"] == {"cols": "reg,fio"} and r["past"] == [] and r["updated_at"] and r["slug"] == S and hist() == h0 + 1, r)
    r = put(S, {"part": {"cols": "reg,fio,name"}}).json()
    check("the same part again (after cleaning) → nothing: no past, no history", r["past"] == [] and hist() == h0 + 1, r)
    u1 = r["updated_at"]
    r = put(S, {"part": {"cols": "reg,fio,seen"}}, AGENT).json()
    check("a new part: the old one in past, its time and author", r["part"] == {"cols": "reg,fio,seen"} and len(r["past"]) == 1
          and r["past"][0]["part"] == {"cols": "reg,fio"} and r["past"][0]["at"] == u1 and r["past"][0]["by"] == "admin" and hist() == h0 + 2, r)
    put(S, {"part": {"cols": "reg"}})
    r = put(S, {"part": {"cols": "fio"}}).json()
    check("each old part with who made it, the newest last", [(p["part"]["cols"], p["by"]) for p in r["past"]] == [("reg,fio", "admin"), ("reg,fio,seen", "claude"),
                                                                                                                    ("reg", "admin")], r["past"])
    for i in range(25):
        put(F, {"part": {"cols": f"c{i}"}})
    p = raw(F)["past"]
    check("past: the latest 20, the newest last", len(p) == 20 and p[0]["part"] == {"cols": "c4"} and p[-1]["part"] == {"cols": "c23"}
          and raw(F)["part"] == {"cols": "c24"}, [x["part"] for x in p])
    table_catalog.FILE = CATALOG
    check("the kind is not changed → 422; the same kind sent passes", put(S, {"kind": "sort"}).status_code == 422 and put(S, {"kind": "cols", "about": "x"}).status_code == 200)
    check("a part of another kind → 422 «порожня»; an unknown column → 422", bad(put(S, {"part": {"sort": "fio"}})) == (422, "Цеглинка порожня")
          and put(S, {"part": {"cols": "nope"}}).status_code == 422 and put(S, {"title": " "}).status_code == 422)
    check("an unknown brick → 404", bad(put("nope", {"title": "x"})) == (404, "Цеглинки «nope» нема") and arch("nope").status_code == 404)

    view = lambda title, q: c.post("/api/views", json={"title": title, "query": q})  # noqa: E731
    vs = [view("Вид колонок", {"cols": f"fio,b:{S}"}), view("Ще вид колонок", {"cols": f"b:{S},seen", "sort": "fio"}), view("Вид груп", {"group": "b:bez-hrup"}),
          view("Вид порядку", {"sort": "b:za-otsinkoiu"}), view("Вид фільтра", {"f.b:ne-bachyly": "1"}), view("Вид умови", {"w": "seen=1;!b:zdaly=1"})]
    check("views naming bricks save with the catalog on", [v.status_code for v in vs] == [200] * 6, [v.json() for v in vs])
    check("named(): columns, grouping, sort, a plain filter, a condition with «не»", named({"cols": "fio,b:a", "group": "b:b", "sort": "-b:c", "f.b:d": "1",
                                                                                            "w": "any;!b:e=1|seen=1"}) == {"a", "b", "c", "d", "e"})
    got = bad(arch(S))
    check("a brick in live views' columns → 409 with their titles", got == (409, "Цеглинку вживають види: «Вид колонок», «Ще вид колонок»"), got)
    got = [bad(arch(s)) for s in ("bez-hrup", "za-otsinkoiu", "ne-bachyly", "zdaly")]
    check("…as the grouping, the sort, a plain filter, a condition with «не» → 409", got == [(409, f"Цеглинку вживають види: «{t}»") for t in
                                                                                     ("Вид груп", "Вид порядку", "Вид фільтра", "Вид умови")], got)
    for v in vs[:2]:
        c.post(f"/api/views/{v.json()['slug']}/archive", json={"on": True})
    r = arch(S).json()
    a1 = raw(S)["archived_at"]
    check("its views archived → the brick archived", r["archived_at"] and a1, r)
    c.post(f"/api/views/{vs[0].json()['slug']}/archive", json={"on": False})
    check("archived again, a view naming it live again: no 409, the stamp kept", arch(S).status_code == 200 and raw(S)["archived_at"] == a1)
    check("unarchived", arch(S, False).json()["archived_at"] is None and raw(S)["archived_at"] is None)

    before = [b["slug"] for b in c.get(B).json()["bricks"]]
    r = c.post(f"{B}/order", json={"slugs": ["za-otsinkoiu", "nope", "start", "za-otsinkoiu"]}).json()
    got = [b["slug"] for b in r["bricks"]]
    check("order: the named first, unknown and repeated left out, the rest as they were", got == ["za-otsinkoiu", "start",
          *(s for s in before if s not in ("za-otsinkoiu", "start"))] and [b["order"] for b in r["bricks"]] == list(range(len(got))), got)

    settings.fake_user_email = VASYA
    c.get("/api/auth/dev-login", follow_redirects=False)
    check("a student → 403", {c.get(B).status_code, new({}).status_code, put(S, {}).status_code, arch(S).status_code,
                              c.post(f"{B}/order", json={}).status_code} == {403})

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
