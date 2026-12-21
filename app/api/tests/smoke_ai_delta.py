"""Smoke: «Описати словами» adding to a game already described (T392) — what the model is told the game has, the proposals
about things it has carrying only what they lack, «у грі інакше», «схоже на наявне», «loose», the click adding the new bits
to the parts and nothing twice; the example's changes as operations, left out of «add all» (T400, the rest — smoke_ai_ops.py).
A game built through the API as the second example of examples.json has it; the model replaced by a fake.
Run from app/api: DB_NAME=python_labs_t392_delta_smoke UPLOADS_DIR=... uv run python tests/smoke_ai_delta.py"""
import copy
import json
import os
import subprocess
import sys
from pathlib import Path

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
from ai import context, normalize, prompt  # noqa: E402
from core import ai_client as client  # noqa: E402
from core.config import settings  # noqa: E402
from models.game import Game  # noqa: E402
settings.game_insides = "students"  # the lock is smoke_insides's to check (T407): here a student has the game whole

AI, PARTS = "/api/my/game/ai", "/api/my/game/parts"
EX = json.loads(Path("ai/examples.json").read_text())[1]
fake = {"answer": EX["answer"]}
results = []


async def ask(model, system, user, schema_):
    return copy.deepcopy(fake["answer"]), {"model": model}


client.ask = ask
settings.ai_describe, settings.anthropic_api_key, settings.tg_bot_token = "students", "test", ""
settings.ai_per_day, settings.ai_total = 1000, 1000


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": "student"}})


def new(c, kind, title="", **kw) -> str:
    r = c.post(PARTS, json={"kind": kind, "title": title} | kw)
    assert r.status_code == 200, r.text
    return r.json()["id"]


def ask_cards(c, ans=None, text=EX["text"]) -> dict:
    fake["answer"] = ans or EX["answer"]
    r = c.post(AI, json={"text": text, "mode": "cards"})
    fake["answer"] = EX["answer"]
    assert r.status_code == 200, r.text
    return r.json()


def answer(**sections) -> dict:
    """An answer with only these sections, the rest empty."""
    empty = {"field": {k: [] if k in ("time", "control") else "" for k in EX["answer"]["field"]}, "entities": [], "rules": [],
             "windows": [], "levels": [], "claims": [], "unknown": []}
    return empty | sections


def ent(title, role="object", **kw) -> dict:
    return {"title": title, "role": role, "icon": "", "description": "", "stats": [], "states": [], "claims": [], "same": "",
            "quote": f"про {title}"} | kw


def win(title, task="end-screen", items=(), **kw) -> dict:
    return {"title": title, "task": task, "description": "", "claims": [], "same": "", "quote": f"вікно {title}",
            "items": [{"title": t, "window": w, "task": "", "note": ""} for t, w in items]} | kw


def item(d, group, title=None):
    return next(it for it in d["items"] if it["group"] == group and (title is None or it["data"].get("title") == title))


def apply(c, d, keys) -> dict:
    r = c.post(f"{AI}/{d['id']}/apply", json={"keys": keys})
    assert r.status_code == 200, r.text
    return r.json()


def doc(pid):
    return mongo[DB].game_parts.find_one({"_id": ObjectId(pid)})


def counts(gid):
    return [mongo[DB][k].count_documents({"game": ObjectId(gid)}) for k in ("game_parts", "rules", "claims")]


with TestClient(main.app) as c:
    login(c, "delta@nure.ua")
    c.post("/api/my/game", json={"title": "Лабіринт", "base_custom": "своя"})
    gid = c.get("/api/my/game").json()["id"]
    game = c.portal.call(Game.get, ObjectId(gid))

    def look():
        return c.portal.call(context.have, game, c.portal.call(context.of_game, game, False))

    # the game of the second example, through the forms' routes
    new(c, "field", props={"control": ["direct"]})
    player, wall, coin = new(c, "entity", "Гравець", role="player", stats=[{"key": "speed", "value": "1"}]), new(c, "entity", "Стіна", role="static"), new(c, "entity", "Монета", role="pickup", description="Лежить на полі")
    door = new(c, "entity", "Двері", role="gate", states=["зачинені", "відчинені"])
    menu_win, game_win = new(c, "window", "Головне меню", task="main-menu"), new(c, "window", "Гра", task="game-screen")
    main_menu = new(c, "menu", "Меню «Головне меню»", window=menu_win, items=[{"title": "Грати", "window": game_win}, {"title": "Вийти"}])
    rules = [c.post("/api/my/game/rules", json=r).json()["id"] for r in (
        {"when": {"kind": "contact", "a": player, "b": wall}, "then": [{"kind": "block"}]},
        {"when": {"kind": "enter", "a": player, "b": coin}, "then": [{"kind": "disappear", "a": "@b"}, {"kind": "score", "n": 1}]})]

    h, want = look(), EX["have"]
    roles = {t["opt"]: t["title"].lower() for t in mongo[DB].tasks.find({"opt": {"$in": ["player", "static", "pickup", "gate"]}})}
    check("have: the example's entities, in their order, with states", [(e["title"], e["states"], e["stats"]) for e in h["entities"]]
          == [(e["title"], e["states"], e["stats"]) for e in want["entities"]], h["entities"])
    check("have: a role is its card's title", [e["role"] for e in h["entities"]] == [roles[r] for r in ("player", "static", "pickup", "gate")])
    check("have: rules П1, П2 as the site says them", h["rules"] == [{"n": "П1", "text": "КОЛИ Гравець × Стіна → ТО не пускає"},
                                                                    {"n": "П2", "text": "КОЛИ Гравець стає на Монета → ТО зникає Монета · очки +1"}], h["rules"])
    check("have: windows, their types, the menu «Грати → Гра»", [(w["title"], w["items"]) for w in h["windows"]] == [(w["title"], w["items"]) for w in want["windows"]]
          and h["windows"][0]["type"] == "головне меню", h["windows"])
    check("have: the field, base, levels, has, empty", (h["field"], h["base"], h["levels"], h["has"], h["empty"])
          == (want["field"], want["base"], want["levels"], want["has"], False), h)
    diff = {k: (h[k], want[k]) for k in want if h[k] != want[k]}
    print("NOTE have vs examples.json:", json.dumps(diff, ensure_ascii=False))
    text = prompt.have_text(h)
    print(text)
    check("have_text reads: the field, a role, states, a rule, a menu", "- поле: керування: клавіші = рух аватара" in text
          and "  - Двері (двері / барʼєр) · стани: зачинені, відчинені" in text and "  - П1. КОЛИ Гравець × Стіна → ТО не пускає" in text
          and "  - Головне меню (головне меню): Грати → Гра · Вийти" in text and "- рівні: —" in text, text)

    # the second example's answer
    d = ask_cards(c)
    keys = [it["key"] for it in d["items"]]
    check("every item: on, differs, like, loose, made", all({"on", "differs", "like", "loose", "made"} <= set(it) for it in d["items"]))
    unknown = [it for it in d["items"] if it["group"] == "unknown"]
    check("only the example's own «не розпізнано»: every change is an operation", [(u["quote"], u["data"]["kind"]) for u in unknown]
          == [(x["quote"], x["kind"]) for x in EX["answer"]["unknown"]], [u["data"] for u in unknown])
    ops = {f"{it['data']['act']}:{it['data']['part']}": it for it in d["items"] if it["group"] == "op"}
    check("T400: four operations — П2 replaced, a removal, a stat's value, a menu item renamed", sorted(ops) == ["remove:", "rename:item", "replace:", "set:stat"]
          and all(it["state"] == "open" and it["needs"] == [] for it in ops.values()), list(ops))
    rp, rm, st, mi = ops["replace:"]["data"], ops["remove:"]["data"], ops["set:stat"]["data"], ops["rename:item"]["data"]
    check("…П2: was → now in the site's words, the new sentence by titles", (rp["ref"], rp["title"], rp["was"], rp["now"]) == (
        rules[1], "П2", "КОЛИ Гравець стає на Монета → ТО зникає Монета · очки +1", "КОЛИ Гравець стає на Монета → ТО зникає Монета · очки +5")
          and rp["rule"]["then"][1] == {"kind": "score", "n": 5} and ops["replace:"]["made"] == f"r-{rules[1]}", rp)
    check("…Двері: nothing goes with them but their role", (rm["what"], rm["ref"], rm["title"], rm["gone"], rm["lost"]) == ("entity", door, "Двері", [], {})
          and ops["remove:"]["made"] == f"p-{door}", rm)
    check("…Гравець's speed 1 → 2 with its unit", (st["key"], st["label"], st["was"], st["now"]) == ("speed", "Швидкість", "1 кл/тік", "2 кл/тік"), st)
    check("…«Вийти» → «Вихід» on «Головне меню»", (mi["ref"], mi["key"], mi["label"], mi["was"], mi["now"]) == (menu_win, "Вийти", "пункт меню", "Вийти", "Вихід")
          and ops["rename:item"]["made"] == f"p-{menu_win}", mi)
    ghost, gold, pl = item(d, "entity", "Привид"), item(d, "entity", "Золото"), item(d, "entity", "Гравець")
    check("Привид: open, new", ghost["state"] == "open" and ghost["on"] == "" and ghost["like"] is None and ghost["made"] == "", ghost)
    check("Золото: open, like → Монета", gold["state"] == "open" and gold["like"] == {"ref": f"p-{coin}", "title": "Монета"}, gold)
    check("Гравець: open onto the player, only lives 3, the hint", pl["state"] == "open" and pl["on"] == player and pl["made"] == f"p-{player}"
          and pl["data"] == {"title": "Гравець", "role": "player", "stats": [{"key": "lives", "value": "3"}]}
          and pl["hint"] == "уже є в грі — додасться лише нове" and pl["differs"] == [] and pl["like"] is None, pl)
    rs = [it for it in d["items"] if it["group"] == "rule"]
    check("three rules, open, names resolved, new — the fourth replaces П2", [r["state"] for r in rs] == ["open"] * 3 and all(r["on"] == "" for r in rs)
          and rs[0]["data"]["then"][0]["a"] == "Привид" and rs[1]["data"]["when"] == {"kind": "contact", "a": "Привид", "b": "Гравець"}
          and rs[2]["data"]["then"][1] == {"kind": "window", "window": "Поразка"}, [r["data"] for r in rs])
    lose = item(d, "window", "Поразка")
    check("Поразка: new, its item leads to the game's «Головне меню»", lose["state"] == "open" and lose["on"] == ""
          and lose["data"]["items"] == [{"title": "В головне меню", "window": "Головне меню"}], lose)
    check("a rule needs the proposals it names", rs[0]["needs"] == [ghost["key"]] and lose["key"] in rs[2]["needs"], [r["needs"] for r in rs])

    before = counts(gid)
    a = apply(c, d, keys)
    states = {it["key"]: it["state"] for it in a["draft"]["items"]}
    check("apply all → added, the operations left open, extended 1, nothing skipped", all(s == "added" for k, s in states.items() if k[0] not in "ux")
          and all(s == "open" for k, s in states.items() if k[0] == "x") and a["added"]["extended"] == 1 and a["skipped"] == [], (states, a["added"], a["skipped"]))
    check("the player has lives 3 and nothing else changed", doc(player)["stats"] == [{"key": "speed", "label": "Швидкість", "value": "1", "unit": "кл/тік"}, {"key": "lives", "label": "Життя", "value": "3", "unit": ""}]
          and doc(player)["role"] == "player", doc(player))
    titles = [(p["kind"], p["title"]) for p in mongo[DB].game_parts.find({"game": ObjectId(gid)})]
    check("nothing doubled: one of each, the new ones and a menu for «Поразка»", len(titles) == len(set(titles)) == 12
          and ("menu", "Меню «Поразка»") in titles, titles)
    rows = list(mongo[DB].history.find({"coll": "game_parts", "doc_id": ObjectId(player)}))
    check("history: the player's stats as a change", any("stats" in r["changes"] and r["changes"]["stats"]["old"] == [{"key": "speed", "label": "Швидкість", "value": "1", "unit": "кл/тік"}] for r in rows), rows)
    check("the lives' auto-card on the player", mongo[DB].claims.find_one({"game": ObjectId(gid), "part": player, "task": "stat-lives", "auto": True}))
    after = counts(gid)
    a = apply(c, d, keys)
    check("apply again → nothing changes", counts(gid) == after and sum(a["added"].values()) == 0 and after != before, (after, counts(gid)))
    check("…and the proposals still say where they went", all(it["state"] == "added" and it["made"] for it in a["draft"]["items"] if it["group"] not in ("unknown", "op")))

    d = ask_cards(c)
    pl = item(d, "entity", "Гравець")
    check("the same again: Гравець «exists» with made, no on", pl["state"] == "exists" and pl["made"] == f"p-{player}" and pl["on"] == "" and pl["needs"] == [], pl)

    # a stat in conflict, new states, a description only where there is none
    d = ask_cards(c, answer(entities=[
        ent("гравець", "enemy", stats=[{"key": "lives", "value": "5", "unit": ""}], states=["невразливий"]),
        ent("Двері", "gate", states=["Відчинені", "замкнені"]),
        ent("Стіна", "static", description="Через неї не пройти"),
        ent("Монета", "pickup", description="Блищить", states=["зникла"])]))
    pl, dr, wl, cn = (item(d, "entity", t) for t in ("Гравець", "Двері", "Стіна", "Монета"))
    check("a stat with another value → «у грі інакше», the role stays the game's", pl["differs"] == ["Життя: у грі 3, тут 5"]
          and pl["data"] == {"title": "Гравець", "role": "player", "states": ["невразливий"]}, pl)
    check("states: only the new one, whatever its case", dr["data"] == {"title": "Двері", "role": "gate", "states": ["замкнені"]}, dr)
    check("a description where there is none", wl["state"] == "open" and wl["data"].get("description") == "Через неї не пройти", wl)
    check("…not over one there is", "description" not in cn["data"] and cn["data"]["states"] == ["зникла"], cn)
    a = apply(c, d, [pl["key"], dr["key"], wl["key"], cn["key"]])
    check("applied: lives untouched, states merged, descriptions", doc(player)["stats"][1]["value"] == "3" and doc(player)["states"] == ["невразливий"]
          and doc(door)["states"] == ["зачинені", "відчинені", "замкнені"] and doc(wall)["description"] == "Через неї не пройти"
          and doc(coin)["description"] == "Лежить на полі" and a["added"]["extended"] == 4, (a["added"], doc(door)["states"]))
    d = ask_cards(c, answer(entities=[ent("Гравець", "player", stats=[{"key": "lives", "value": "5", "unit": ""}])]))
    pl = item(d, "entity", "Гравець")
    check("only a conflict → «exists» with its line", pl["state"] == "exists" and pl["differs"] == ["Життя: у грі 3, тут 5"] and pl["made"] == f"p-{player}", pl)

    # the field: an unset property is added, a list gains a value, one set otherwise is a line
    field = mongo[DB].game_parts.find_one({"game": ObjectId(gid), "kind": "field"})
    fld = EX["answer"]["field"] | {"topology": "square", "control": ["direct", "click-cell"], "quote": "квадратні клітинки, ще й клік"}
    d = ask_cards(c, answer(field=fld))
    f = item(d, "field")
    check("field: «додасться до поля» — topology and the new control", f["state"] == "open" and f["on"] == str(field["_id"])
          and f["data"] == {"topology": "square", "control": ["click-cell"]} and f["differs"] == [], f)
    apply(c, d, [f["key"]])
    check("…applied, nothing set is touched", doc(str(field["_id"]))["props"] == {"control": ["direct", "click-cell"], "topology": "square"}, doc(str(field["_id"])))
    d = ask_cards(c, answer(field=EX["answer"]["field"] | {"topology": "hex", "time": ["turn"], "quote": "шестикутники"}))
    f = item(d, "field")
    opt = {t["opt"]: t["title"].lower() for t in mongo[DB].tasks.find({"opt": {"$in": ["topology:square", "topology:hex"]}})}
    check("field: another topology → a line by the cards' titles, time added", f["state"] == "open" and f["data"] == {"time": ["turn"]}
          and f["differs"] == [f"Сітка: у грі {opt['topology:square']}, тут {opt['topology:hex']}"], f)

    # menus: an item appended, one leading elsewhere, a window with no menu, one with a menu titled otherwise
    other = new(c, "window", "Налаштування", task="main-menu")
    new(c, "menu", "Інше меню", window=other, items=[{"title": "Звук"}])
    d = ask_cards(c, answer(windows=[
        win("Головне меню", "main-menu", [("Грати", "Поразка"), ("Рекорди", ""), ("вийти", "")]),
        win("Гра", "game-screen", [("Пауза", "Налаштування")]),
        win("Налаштування", "game-screen", [("Звук", ""), ("Гучність", "")])]))
    mm, gw, st = (item(d, "window", t) for t in ("Головне меню", "Гра", "Налаштування"))
    check("menu: a new item; one with the same title leading elsewhere → a line", mm["data"] == {"title": "Головне меню", "task": "main-menu", "items": [{"title": "Рекорди"}]}
          and mm["differs"] == ["пункт «Грати»: у грі веде на «Гра», тут — на «Поразка»"], mm)
    check("a window's type stays the game's", st["data"]["task"] == "main-menu" and st["data"]["items"] == [{"title": "Гучність"}], st)
    a = apply(c, d, [mm["key"], gw["key"], st["key"]])
    menus = {m["window"]: m for m in mongo[DB].game_parts.find({"game": ObjectId(gid), "kind": "menu"})}
    check("applied: «Рекорди» at the end, «Грати» still → «Гра»", [(i["title"], i["window"]) for i in menus[menu_win]["items"]]
          == [("Грати", game_win), ("Вийти", ""), ("Рекорди", "")], menus[menu_win]["items"])
    check("a window with no menu gets one, its item → «Налаштування»", menus[game_win]["title"] == "Меню «Гра»"
          and menus[game_win]["items"] == [{"title": "Пауза", "window": other, "task": "", "note": ""}], menus.get(game_win))
    check("a menu titled otherwise grows, no second one", mongo[DB].game_parts.count_documents({"game": ObjectId(gid), "kind": "menu", "window": other}) == 1
          and [i["title"] for i in menus[other]["items"]] == ["Звук", "Гучність"] and a["added"]["menus"] == 0 and a["added"]["extended"] == 3, (menus[other], a["added"]))
    before = counts(gid)
    check("apply again → nothing", sum(apply(c, d, [mm["key"], gw["key"], st["key"]])["added"].values()) == 0 and counts(gid) == before)

    # «схоже на наявне»
    rule = {"when": {"kind": "enter", "args": [{"name": "a", "value": "Гравець"}, {"name": "b", "value": "Золото"}]}, "cond": [],
            "then": [{"kind": "score", "args": [{"name": "n", "value": "10"}]}], "note": "", "claims": [], "same": "п2.", "quote": "золото дає 10 очок"}
    d = ask_cards(c, answer(entities=[ent("Скриня", same="Шафа"), ent("Привид", same="Привид"), ent("Сундук", same="монета")], rules=[rule]))
    check("same naming nothing in the game → like None", item(d, "entity", "Скриня")["like"] is None)
    check("same naming a rule's label → r-…, its sentence", item(d, "rule")["like"] == {"ref": f"r-{rules[1]}", "title": "КОЛИ Гравець стає на Монета → ТО зникає Монета · очки +1"}, item(d, "rule"))
    check("a thing of the game ignores its same; a part found by title, any case", item(d, "entity", "Привид")["like"] is None
          and item(d, "entity", "Сундук")["like"] == {"ref": f"p-{coin}", "title": "Монета"})

    # a rule the game has: only the cards it lacks
    p1 = {"when": {"kind": "contact", "args": [{"name": "a", "value": "Гравець"}, {"name": "b", "value": "Стіна"}]}, "cond": [],
          "then": [{"kind": "block", "args": []}], "note": "", "claims": [{"slug": "impassable-cells", "params": []}], "same": "П1", "quote": "крізь стіни не пройти"}
    r = item(ask_cards(c, answer(rules=[p1])), "rule")
    check("П1 again with a card: open onto the rule, made r-…, like ignored", r["state"] == "open" and r["on"] == rules[0] and r["made"] == f"r-{rules[0]}"
          and r["data"]["claims"] == [{"slug": "impassable-cells"}] and r["like"] is None and r["hint"] == "уже є в грі — додасться лише нове", r)
    d = ask_cards(c, answer(rules=[p1]))
    apply(c, d, [item(d, "rule")["key"]])
    r = item(ask_cards(c, answer(rules=[p1])), "rule")
    check("…applied: the card on the rule, then «exists»", mongo[DB].claims.find_one({"task": "impassable-cells", "rule": rules[0]})
          and r["state"] == "exists" and r["made"] == f"r-{rules[0]}" and "claims" not in r["data"], r)

    # «loose»: the quote is looked for in the student's words
    ctx = c.portal.call(context.of_game, game, False)
    ans = answer(entities=[ent("Скриня", quote="у кутку стоїть скриня"), ent("Шафа", quote="шафа з одягом"), ent("Стілець", quote="")],
                 unknown=[{"quote": "щось інше", "why": "не про гру", "kind": "", "candidates": []}])
    items = normalize.items(ans, ctx, "У кутку кімнати стоїть скриня, поруч — стіл.")
    loose = {it["data"].get("title", "u"): it["loose"] for it in items}
    check("loose: a quote not in the words, an empty one; not one that is, never an unknown", loose == {"Скриня": False, "Шафа": True, "Стілець": True, "u": False}, loose)
    check("…not checked without the words", not any(it["loose"] for it in normalize.items(ans, ctx)))
    check("unknown: kind passed through, anything else → «»", [it["data"]["kind"] for it in normalize.items(answer(unknown=[
        {"quote": "а", "why": "план", "kind": "plan", "candidates": []}, {"quote": "б", "why": "?", "kind": "wish", "candidates": []}]), ctx)] == ["plan", ""])

    # an empty game
    login(c, "empty@nure.ua")
    c.post("/api/my/game", json={"title": "Порожня", "base_custom": "своя"})
    game = c.portal.call(Game.get, ObjectId(c.get("/api/my/game").json()["id"]))
    h = look()
    check("an empty game: empty, nothing has", h["empty"] and h["has"] == {"win": False, "lose": False, "controls": False} and h["entities"] == h["rules"] == [], h)
    check("…its block reads", prompt.have_text(h).startswith("Уже є в грі:\n- основа: своя\n- поле: нема"), prompt.have_text(h))
    d = ask_cards(c)
    check("…the example's answer: everything new, no on, Золото's same names nothing", all(it["on"] == "" and it["state"] == "open" for it in d["items"] if it["group"] != "unknown")
          and item(d, "entity", "Золото")["like"] is None, [(it["key"], it["state"], it["on"]) for it in d["items"]])

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
