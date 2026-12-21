"""Smoke: how long the helper thinks and what a request was (T400) — eta_fit.fit() alone: the seeds under 8 calls, a plane
a + b·size + c·things recovered, b, c ≥ 0, a ≥ 1, a feature that does not spread keeps the seed's slope, a singular or wild
solve falls back to the seeds, the band and its clamps; eta.state() on the base: the seeds with no data, the drafts' own
calls fitted by kind (a failed, a sizeless, an old one without `things` left out; the newest 300), the ten minutes' cache;
the API: seconds, size and things on each call's row, a failed one's too, `took`, `eta` and `things` in GET; the alerts' «⏱»
and «❓» lines, the operations counted apart; the game history's row of a request for the student and for the teacher.
On a scratch DB, the model and the clock faked. Run from app/api:
DB_NAME=python_labs_t400_eta_smoke UPLOADS_DIR=... SESSION_SECRET=x uv run python tests/smoke_ai_eta.py"""
import copy
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import fmean
from types import SimpleNamespace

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
from ai import call, eta, outline  # noqa: E402
from ai.eta_fit import fit  # noqa: E402
from bot import ai_alerts  # noqa: E402
from core import ai_client as client  # noqa: E402
from core.config import settings  # noqa: E402
from models.draft import counted  # noqa: E402
settings.game_insides = "students"  # the lock is smoke_insides's to check (T407): here a student has the game whole

AI, H = "/api/my/game/ai", "/api/students/stud/game/history"
CARDS = json.loads(Path("ai/examples.json").read_text())[0]["answer"]
USAGE = {"input_tokens": 1000, "cache_creation_input_tokens": 40000, "cache_read_input_tokens": 0, "output_tokens": 5000}
TEXT = "Гра схожа на Pac-Man. Гравець ходить лабіринтом і збирає монетки. Привид ганяється за гравцем. Є магазин, де купують щит."
RULE = "Коли привид ловить гравця — мінус життя чи програш (?)"
OUTLINE = f"## Гра\nЛабіринт.\n\n## Сутності\n- **Гравець** — ходить лабіринтом\n- **Щит** — що дає — не сказано\n\n## Правила\n- {RULE}"
STEP1 = {"outline": OUTLINE, "skipped": [], "questions": [
    {"kind": "contradiction", "topic": "", "text": "Привид забирає життя чи програш?", "quote": "Привид ганяється за гравцем",
     "options": ["Мінус життя", "Одразу програш"], "line": RULE},
    {"kind": "missing", "topic": "effect", "text": "Що дає щит?", "quote": "купують щит", "options": [], "line": "- **Щит** — що дає — не сказано"}]}
fake = {"now": 1000.0, "took": 18.2, "fail": None}
results = []


async def ask(model, system, user, schema_):
    fake["now"] += fake["took"]
    if fake["fail"]:
        raise client.AskError(fake["fail"], {"model": model} | USAGE)
    return copy.deepcopy(STEP1 if schema_ is outline.SCHEMA else CARDS), {"model": model} | USAGE


client.ask = ask
call.time = eta.time = SimpleNamespace(monotonic=lambda: fake["now"])  # a call lasts fake["took"]; the cache ages by hand
settings.ai_model, settings.ai_describe, settings.anthropic_api_key, settings.tg_bot_token = "claude-sonnet-5-5", "students", "test", ""


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": status}})


def events(text=""):
    return [e["text"] for e in mongo[DB].events.find({"kind": "ai"}) if text in e["text"]]


def doc(d):
    return mongo[DB].game_drafts.find_one({"_id": ObjectId(d["id"])})


def later(seconds=601):
    fake["now"] += seconds


# fit() alone: (size, things, seconds)
SEED = eta.SEED["outline"]
XS = list(range(400, 4000, 300))  # 12 sizes, spread well
TS = [0, 3, 57, 10, 111, 25, 0, 80, 5, 40, 2, 60]  # the games' parts and rules: small ones and big ones, not in step with the sizes
SEEDS = {"a": 5.1, "b": 0.0072, "c": 0.38, "lo": 0.8, "hi": 1.25}


def plane(a, b, c, ratios=(1,), ts=TS):
    return [(x, t, (a + b * x + c * t) * ratios[i % len(ratios)]) for i, (x, t) in enumerate(zip(XS, ts))]


ZERO = [0] * 12  # empty games
check("fit: under 8 calls — the seeds, n as it is", fit(plane(3, 0.01, 0.4)[:7], SEED) == SEEDS | {"n": 7})
check("fit: calls on a plane — its a, b and c, the band shut to 1", fit(plane(3, 0.01, 0.4), SEED) == {"a": 3.0, "b": 0.01, "c": 0.4, "lo": 1.0, "hi": 1.0, "n": 12},
      fit(plane(3, 0.01, 0.4), SEED))
check("fit: every game empty — the seed's c kept, a and b fitted", fit(plane(3, 0.01, 0, ts=ZERO), SEED) == {"a": 3.0, "b": 0.01, "c": 0.38, "lo": 1.0, "hi": 1.0, "n": 12})
f = fit(plane(3, 0.01, 0.4, ts=[20] * 12), SEED)
check("fit: one game's size all along — the seed's c taken off first, a takes the rest", (f["a"], f["b"], f["c"]) == (3.4, 0.01, 0.38), f)
f = fit([(1000, t, 20 + 0.3 * t) for t in TS], SEED)
check("fit: one text's size all along — the seed's b, c fitted", (f["a"], f["b"], f["c"]) == (12.8, 0.0072, 0.3), f)
f = fit(plane(3, 0.01, -0.05), SEED)
check("fit: seconds falling with the things — c 0, b fitted alone", f["c"] == 0 and 0.005 < f["b"] < 0.015, f)
f = fit(plane(3, 0.01, 0.4, ts=[x // 100 for x in XS]), SEED)
check("fit: things in step with the sizes — the seeds' b and c, a fitted", (f["b"], f["c"]) == (0.0072, 0.38) and f["a"] >= 1, f)
f = fit(plane(3, 0.01, 9), SEED)
check("fit: a wild slope (over 10× its seed) — the seeds' b and c", (f["b"], f["c"]) == (0.0072, 0.38), f)
fall = plane(40, -0.005, 0, ts=ZERO)
check("fit: seconds falling with size — b 0, a their mean", (fit(fall, SEED)["b"], fit(fall, SEED)["a"]) == (0, round(fmean(y for *_, y in fall), 2)))
check("fit: a plane under 1 s at zero — a held at 1", fit(plane(-5, 0.01, 0.4), SEED)["a"] == 1.0)
flat = [(1000, 0, 5.0)] * 8 + [(1000, 0, 60.0)] * 4
f = fit(flat, SEED)
check("fit: nothing spreads — the seeds' b and c, a fitted to them", (f["b"], f["c"], f["a"]) == (0.0072, 0.38, round(fmean(y for *_, y in flat) - 7.2, 2)), f)
check("…and the band clamped: lo not under 0.5, hi not over 2.5", (f["lo"], f["hi"]) == (0.5, 2.5), f)
f = fit(plane(3, 0.01, 0.4, (0.9, 1.1)), SEED)
check("fit: the band — the calls' own 15th and 85th percentile of actual ÷ expected", 0.85 <= f["lo"] <= 0.95 and 1.05 <= f["hi"] <= 1.15, f)
f = fit(plane(3, 0.01, 0.4, (0.98, 1.02)), SEED)
check("fit: a narrow band stays around 1 — lo ≤ 1 ≤ hi", f["lo"] <= 1 <= f["hi"] and f["hi"] - f["lo"] < 0.1, f)

# counted(): the operations and what became no proposal apart
ITEMS = ([{"group": "entity", "state": "open", "data": {"title": f"E{i}"}} for i in range(7)]
         + [{"group": "op", "state": "open", "data": {"act": a}} for a in ("set", "rename", "remove")]
         + [{"group": "unknown", "state": "open", "data": {"kind": ""}}])
check("counted: «змін 2 · видалень 1 · не розпізнано 1»", counted(ITEMS) == (7, " · змін 2 · видалень 1 · не розпізнано 1"), counted(ITEMS))
check("the alert's line of proposals", ai_alerts.result(SimpleNamespace(items=ITEMS, mode="cards", questions=[]), {"step": "cards", "error": ""})
      == ["🧩 пропозицій 7 · змін 2 · видалень 1 · не розпізнано 1"])

GHOST, NOW = ObjectId(), datetime.now(timezone.utc)  # a game nobody has: its drafts are rows of calls only


def drafts(mode, calls, ago):
    mongo[DB].game_drafts.insert_one({"game": GHOST, "owner": "ghost@nure.ua", "text": "x", "mode": mode, "stage": "done",
                                      "calls": calls, "created_at": NOW - timedelta(minutes=ago)})


def row(step, size, things, seconds, error=""):
    return {"step": step, "model": "m", "usage": {}, "cost": 0, "error": error, "seconds": seconds, "size": size, "things": things}


def rows(step, pts):
    return [row(step, *p) for p in pts]


def old(step, pts):
    """Rows written before `things` was kept."""
    return [{k: v for k, v in row(step, *p).items() if k != "things"} for p in pts]


with TestClient(main.app) as c:
    state = lambda: c.portal.call(eta.state)  # noqa: E731
    nodata = state()
    check("state: no calls — the seeds with c, n 0", nodata == {"outline": SEEDS | {"n": 0},
                                                               "cards": {"a": 7.9, "b": 0.0265, "c": 0.35, "lo": 0.8, "hi": 1.25, "n": 0},
                                                               "direct": {"a": 7.9, "b": 0.0265, "c": 0.35, "lo": 0.8, "hi": 1.25, "n": 0}}, nodata)
    drafts("outline", rows("outline", plane(3, 0.01, 0.4)[:7]), 60)
    drafts("outline", old("outline", plane(90, 0.1, 0)), 55)  # a draft of old rows only
    later()
    check("state: 7 own calls — still the seeds, n 7", state()["outline"] == SEEDS | {"n": 7}, state())
    drafts("outline", rows("outline", plane(3, 0.01, 0.4)[7:]) + [row("outline", 900, 5, 99, "впало"), row("outline", 0, 5, 99)]
           + old("outline", [(900, 0, 99)]) + rows("cards", plane(10, 0.02, 0.3)), 50)
    drafts("cards", rows("cards", plane(4, 0.03, 0.2)[:3]), 40)
    check("state: the cache holds for ten minutes", state()["outline"]["n"] == 7)
    later()
    s = state()
    check("state: 12 outline calls fitted; a failed, a sizeless and the old ones (no `things`) left out",
          s["outline"] == {"a": 3.0, "b": 0.01, "c": 0.4, "lo": 1.0, "hi": 1.0, "n": 12}, s)
    check("state: step 2's calls are the cards' kind, the direct path apart", s["cards"] == {"a": 10.0, "b": 0.02, "c": 0.3, "lo": 1.0, "hi": 1.0, "n": 12}
          and s["direct"] == {"a": 7.9, "b": 0.0265, "c": 0.35, "lo": 0.8, "hi": 1.25, "n": 3}, s)
    fitted = s
    drafts("outline", rows("outline", plane(50, 0.05, 1)) * 5, 600)  # older: past the newest 300
    drafts("outline", rows("outline", plane(3, 0.01, 0.4)) * 25, 0)
    later()
    check("state: the newest 300 calls only", state()["outline"] == {"a": 3.0, "b": 0.01, "c": 0.4, "lo": 1.0, "hi": 1.0, "n": 300}, state())
    mongo[DB].game_drafts.delete_many({"game": GHOST})
    later()

    login(c, "stud@nure.ua", "student")
    c.post("/api/my/game", json={"title": "Лабіринт", "base_custom": "своя"})
    g = c.get(AI).json()
    check("GET: eta of the three kinds, the seeds; busy_step, busy_for as they were", set(g["eta"]) == {"outline", "cards", "direct"}
          and g["eta"]["cards"] == {"a": 7.9, "b": 0.0265, "c": 0.35, "lo": 0.8, "hi": 1.25, "n": 0} and (g["busy_step"], g["busy_for"]) == ("", None), g)
    gid = ObjectId(c.get("/api/my/game").json()["id"])
    things = lambda: mongo[DB].game_parts.count_documents({"game": gid}) + mongo[DB].rules.count_documents({"game": gid})  # noqa: E731
    check("GET: things — the game's parts and rules", g["things"] == things(), (g["things"], things()))

    d1 = c.post(AI, json={"text": TEXT, "mode": "outline"}).json()
    x1 = doc(d1)
    check("step 1: the call's seconds, size — the text's length, things — the game's", (x1["calls"][0]["seconds"], x1["calls"][0]["size"],
                                                                                          x1["calls"][0]["things"]) == (18.2, len(TEXT), things()), x1["calls"])
    check("…took: the outline's", d1["took"] == {"outline": 18.2}, d1["took"])
    check("…the alert's money line with the seconds", events("⏱ 18 с · 💵 $0.15 · за місяць $0.15 з $30"), events())
    check("…a question as the draft keeps it", d1["questions"][1] == {
        "key": "q2", "kind": "missing", "topic": "effect", "text": "Що дає щит?", "quote": "купують щит", "options": [],
        "line": "**Щит** — що дає — не сказано", "answer": "", "skip": ""}, d1["questions"])

    fake["fail"], fake["took"] = "Модель відмовилась розбирати цей текст — спробуй сформулювати інакше", 30.0
    r = c.post(f"{AI}/{d1['id']}/cards", json={})
    fake["fail"] = None
    x1 = doc(d1)
    check("a failed step 2 keeps its seconds; took still the outline's", r.status_code == 502 and x1["calls"][-1]["seconds"] == 30.0
          and x1["calls"][-1]["error"] and c.get(AI).json()["drafts"][0]["took"] == {"outline": 18.2}, x1["calls"][-1])
    check("…its alert says the seconds too", events("⏱ 30 с · 💵"), events("⚠️"))

    fake["took"] = 42.0
    d = c.post(f"{AI}/{d1['id']}/cards", json={"answers": {"q1": "Одразу програш"}, "skips": {"q2": "odd"}}).json()
    x1 = doc(d1)
    check("step 2: its size — the approved outline with the answers, its things", (x1["calls"][-1]["seconds"], x1["calls"][-1]["size"],
          x1["calls"][-1]["things"]) == (42.0, len(d["approved"]), things()) and len(d["approved"]) > len(OUTLINE), (x1["calls"][-1], len(d["approved"])))
    check("…took: both steps", d["took"] == {"outline": 18.2, "cards": 42.0}, d["took"])
    step2 = events("· крок 2, з конспекту")
    check("…its alert: the questions and the seconds", step2 and "❓ відповів 1 · «питання дивне» 1" in step2[0] and "⏱ 42 с · 💵" in step2[0], step2)

    before = things()
    c.post("/api/my/game/parts", json={"kind": "entity", "title": "Герой", "role": "player"})
    c.post("/api/my/game/parts", json={"kind": "entity", "title": "Скриня", "role": "object"})
    c.post("/api/my/game/rules", json={"when": {"kind": "timer", "every": 5}, "then": [{"kind": "win"}]})
    check("GET: things grow with the game", things() == before + 3 and c.get(AI).json()["things"] == before + 3, (before, things()))
    fake["took"] = 25.0
    d3 = c.post(AI, json={"text": TEXT, "mode": "cards"}).json()
    x3 = doc(d3)
    check("the direct path: its size — the text, things — the game as it is now, took — the cards'",
          (x3["calls"][0]["size"], x3["calls"][0]["things"], d3["took"]) == (len(TEXT), before + 3, {"cards": 25.0}), (x3["calls"], d3["took"]))
    later()
    e = c.get(AI).json()["eta"]
    check("GET: eta counts the site's own successful calls by kind", [e[k]["n"] for k in ("outline", "cards", "direct")] == [1, 1, 1], e)

    # the student reads the proposals: adds, rejects; another agent's operations land among them
    items = [it for it in doc(d1)["items"] if it["group"] != "op"]  # the operations are ours alone, whatever the example brings
    for it in items:
        it["state"] = {"e1": "added", "e3": "added", "r1": "added", "e2": "rejected", "w2": "exists"}.get(it["key"], it["state"])
    items += [{"key": "x1", "group": "op", "state": "added", "data": {"act": "set", "title": "Гравець"}},
              {"key": "x2", "group": "op", "state": "added", "data": {"act": "remove", "title": "Двері"}},
              {"key": "x3", "group": "op", "state": "open", "data": {"act": "rename", "title": "Стіна"}}]
    mongo[DB].game_drafts.update_one({"_id": x1["_id"]}, {"$set": {"items": items}})
    waiting = lambda items: sum(1 for it in items if it["state"] == "open" and it["group"] != "unknown")  # noqa: E731
    direct, two = [x for x in c.get(H).json() if x["coll"] == "game_drafts"]  # newest first
    f2 = {f["key"]: f["new"] for f in two["fields"]}
    check("history: the title counts the operations apart", two["title"] == "15 пропозицій · змін 2 · видалень 1 · у планах 1", two["title"])
    check("history, the student: текст, конспект, уточнення, пропозиції, час — no price", list(f2) == ["text", "outline", "questions", "items", "took"]
          and [f["label"] for f in two["fields"]] == ["текст", "конспект", "уточнення", "пропозиції", "час"], two["fields"])
    check("…конспект — the approved one without its answers' block, уточнення — the answer and the skipped",
          f2["outline"] == OUTLINE and d["approved"] == OUTLINE + "\n\n## Уточнення\n- Привид забирає життя чи програш? — Одразу програш"
          and f2["questions"] == "Привид забирає життя чи програш? — Одразу програш\nЩо дає щит? — питання дивне", f2)
    check("…пропозиції by state, named where they have a title", f2["items"] == f"додано: Гравець, Ключ і ще 1 · відхилено: Стіна · чекають: {waiting(items)} "
          "· змінено: 1 · видалено: 1 · уже в грі: 1", f2["items"])
    check("…час: the last successful call of each step", f2["took"] == "конспект 18 с · картки 42 с", f2["took"])
    check("history: the direct path — the text, the proposals, the time", [(f["key"], f["new"]) for f in direct["fields"][1:]]
          == [("items", f"чекають: {waiting(x3['items'])}"), ("took", "картки 25 с")], direct["fields"])

    login(c, "admin@nure.ua", "admin")
    teacher = {x["id"]: x for x in c.get(H).json()}
    check("history, the teacher: the price too", teacher[two["id"]]["fields"][-1] == {"key": "cost", "label": "ціна", "old": None, "new": "$0.456"}
          and teacher[direct["id"]]["fields"][-1]["new"] == "$0.152", teacher[two["id"]]["fields"][-1])
    check("history: a draft gone — just its text, as before", mongo[DB].game_drafts.delete_one({"_id": x3["_id"]}).deleted_count == 1
          and [f["key"] for f in {x["id"]: x for x in c.get(H).json()}[direct["id"]]["fields"]] == ["text"])
    print("\nexamples:", json.dumps({"call": doc(d1)["calls"][-1], "took": d["took"], "eta": e, "nodata": nodata, "fitted": fitted, "question": d["questions"][1],
                                     "alerts": [events("📝")[0], step2[0]], "teacher": teacher[two["id"]]["fields"]}, ensure_ascii=False, indent=1))

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
