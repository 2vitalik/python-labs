"""Smoke: what the student says to change or remove of the game (T400) — `changes` and a rule's `replaces` → operations: every
combination of the white list with its words, «зроби сам» with the reason, «уже так» / «уже нема», what a removal takes with
it; the click alone and never in a batch, the game changed since the card, the target gone, undo and its 409, the history,
auto-claims, a state renamed in the rules too, a rule replaced keeping its id and claims, a proposal deleted by hand going
back to open. A game built through the forms' routes; the model replaced by a fake.
Run from app/api: DB_NAME=python_labs_t400_ops_smoke UPLOADS_DIR=... SESSION_SECRET=x uv run python tests/smoke_ai_ops.py"""
import copy
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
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
from ai import context, normalize  # noqa: E402
from core import ai_client as client  # noqa: E402
from core.config import settings  # noqa: E402
settings.game_insides = "students"  # the lock is smoke_insides's to check (T407): here a student has the game whole

AI, PARTS, RULES = "/api/my/game/ai", "/api/my/game/parts", "/api/my/game/rules"
FIELD = json.loads(Path("ai/examples.json").read_text())[1]["answer"]["field"]
fake = {"answer": {}}
results = []


async def ask(model, system, user, schema_):
    return copy.deepcopy(fake["answer"]), {"model": model}


client.ask = ask
settings.ai_describe, settings.anthropic_api_key, settings.tg_bot_token = "students", "test", ""
settings.ai_per_day, settings.ai_total = 1000, 1000
SO, GONE, DRIFT, LATE = "у грі вже так", "у грі цього вже нема", "у грі вже інакше — перевір картку ще раз", "Гру після цього змінено — поверни вручну"


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def answer(**sections) -> dict:
    empty = {"field": {k: [] if k in ("time", "control") else "" for k in FIELD}, "entities": [], "rules": [], "windows": [],
             "levels": [], "claims": [], "changes": [], "unknown": []}
    return empty | sections


def ch(quote, what, name, act, part="", key="", value="") -> dict:
    return {"what": what, "name": name, "act": act, "part": part, "key": key, "value": value, "quote": quote}


def rl(quote, when, then, replaces="") -> dict:
    def args(d):
        return [{"name": k, "value": str(v)} for k, v in d.items() if k != "kind"]
    return {"when": {"kind": when["kind"], "args": args(when)}, "cond": [], "then": [{"kind": e["kind"], "args": args(e)} for e in then],
            "note": "", "claims": [], "same": "", "replaces": replaces, "quote": quote}


def doc(pid, coll="game_parts"):
    return mongo[DB][coll].find_one({"_id": ObjectId(pid)})


def claim(task, part="", rule="", status="claimed", shots=()) -> str:
    return str(mongo[DB].claims.insert_one({"game": ObjectId(gid), "task": task, "part": part, "rule": rule, "auto": False, "params": {},
                                            "shots": list(shots), "status": status, "created_at": datetime.now(timezone.utc)}).inserted_id)


def changed(pid, coll="game_parts") -> list[dict]:
    return [r["changes"] for r in mongo[DB].history.find({"coll": coll, "doc_id": ObjectId(pid)}).sort("at", 1)]


with TestClient(main.app) as c:
    def login(email):
        settings.fake_user_email = email
        c.get("/api/auth/dev-login")
        mongo[DB].users.update_one({"email": email}, {"$set": {"status": "student"}})

    def new(kind, title="", **kw) -> str:
        r = c.post(PARTS, json={"kind": kind, "title": title} | kw)
        assert r.status_code == 200, r.text
        return r.json()["id"]

    def put(pid, **kw):
        d = doc(pid)
        r = c.put(f"{PARTS}/{pid}", json={k: d.get(k) for k in ("title", "task", "role", "icon", "description", "window", "items",
                                                                 "props", "stats", "states", "order")} | kw)
        assert r.status_code == 200, r.text

    def rule(r) -> str:
        r = c.post(RULES, json=r)
        assert r.status_code == 200, r.text
        return r.json()["id"]

    def cards(ans, text="Гравцю тепер швидкість 2") -> dict:
        fake["answer"] = ans
        r = c.post(AI, json={"text": text, "mode": "cards"})
        assert r.status_code == 200, r.text
        return r.json()

    def apply(keys) -> dict:
        r = c.post(f"{AI}/{d['id']}/apply", json={"keys": keys})
        assert r.status_code == 200, r.text
        return r.json()

    def undo(key):
        return c.post(f"{AI}/{d['id']}/undo", json={"keys": [key]})

    def state(keys, s) -> dict:
        return c.post(f"{AI}/{d['id']}/state", json={"keys": keys, "state": s}).json()

    def it(tag, draft=None, group=None):
        return next(x for x in (draft or d)["items"] if x["quote"] == tag and group in (None, x["group"]))

    def load(did) -> dict:
        return next(x for x in c.get(AI).json()["drafts"] if x["id"] == did)

    def kept(did, key) -> dict:  # the item as the base keeps it, what the panel does not show too
        return next(x for x in mongo[DB].game_drafts.find_one({"_id": ObjectId(did)})["items"] if x["key"] == key)

    login("ops@nure.ua")
    c.post("/api/my/game", json={"title": "Лабіринт", "base_custom": "своя"})
    gid = c.get("/api/my/game").json()["id"]
    field = new("field", props={"control": ["direct"], "topology": "square", "size": "20×15"})
    player = new("entity", "Гравець", role="player", stats=[{"key": "speed", "value": "1"}, {"key": "lives", "value": "3"}], states=["звичайний", "оглушений"])
    wall, ghost = new("entity", "Стіна", role="static", description="Через неї не пройти"), new("entity", "Привид", role="enemy", states=["злий", "наляканий"])
    door = new("entity", "Двері", role="gate")
    menu_w, game_w, pause_w = new("window", "Головне меню", task="main-menu"), new("window", "Гра", task="game-screen", description="Тут грають"), new("window", "Пауза", task="main-menu")
    main_menu = new("menu", "Меню «Головне меню»", window=menu_w, items=[{"title": "Грати", "window": game_w}, {"title": "Вийти"}, {"title": "Пауза", "window": pause_w}])
    game_menu = new("menu", "Меню «Гра»", window=game_w, items=[{"title": "На паузу", "window": pause_w}])
    lvl = new("level", "Рівень 1", description="Перший")
    p1, p2, p3, p4 = (rule(r) for r in (
        {"when": {"kind": "contact", "a": player, "b": wall}, "then": [{"kind": "block"}]},
        {"when": {"kind": "contact", "a": ghost, "b": player}, "then": [{"kind": "lives", "n": -1}]},
        {"when": {"kind": "state_on", "a": ghost, "s": "наляканий"}, "then": [{"kind": "message", "text": "Ура"}]},
        {"when": {"kind": "input", "action": "Esc"}, "then": [{"kind": "window", "window": pause_w}]}))
    mongo[DB].claims.update_one({"part": ghost, "task": "role-enemy"}, {"$set": {"status": "accepted"}})
    mongo[DB].game_parts.update_one({"_id": ObjectId(ghost)}, {"$set": {"screenshots": ["s1.png", "s2.png"]}})
    chase, death = claim("chase-player", part=ghost, shots=["p1.png"]), claim("player-death", rule=p2, status="accepted")
    walls = claim("impassable-cells", rule=p1, shots=["a.png", "b.png"])
    roles = mongo[DB].claims.find_one({"part": ghost, "task": "role-enemy"})["_id"]

    # every combination of the white list, the fallbacks, «уже так» / «уже нема» — one answer
    d = cards(answer(entities=[{"title": "Кажан", "role": "enemy", "icon": "", "description": "", "stats": [], "states": [], "claims": [],
                                "same": "", "quote": "Кажан"}],
                     rules=[rl("RP", {"kind": "contact", "a": "Привид", "b": "Гравець"}, [{"kind": "lives", "n": -2}], "П2"),
                            rl("U17", {"kind": "contact", "a": "Гравець", "b": "Стіна"}, [{"kind": "block"}], "П3"),
                            rl("X9", {"kind": "input", "action": "Esc"}, [{"kind": "window", "window": "Пауза"}], "п4")],
                     changes=[ch("Гравцю тепер швидкість 2", "entity", "Гравець", "set", "stat", "Швидкість", "2"),
                              ch("E1dup", "entity", "Гравець", "set", "stat", "speed", "3"),
                              ch("E2", "entity", "Гравець", "remove", "stat", "lives"),
                              ch("E3", "entity", "Гравець", "rename", "state", "Оглушений", "приголомшений"),
                              ch("E4", "entity", "Привид", "rename", "state", "наляканий", "тікає"),
                              ch("E5", "entity", "Гравець", "remove", "state", "звичайний"),
                              ch("E6", "entity", "Стіна", "set", "description", "", "Непрохідна"),
                              ch("E7", "entity", "Двері", "rename", "", "", "Ворота"),
                              ch("E8", "entity", "Привид", "remove"),
                              ch("W1", "window", "Пауза", "remove"),
                              ch("W2", "window", "Гра", "rename", "", "", "Ігровий екран"),
                              ch("W3", "window", "Головне меню", "remove", "item", "вийти"),
                              ch("W4", "window", "Головне меню", "rename", "item", "грати", "Почати"),
                              ch("W5", "window", "Гра", "set", "item", "На паузу", "головне меню"),
                              ch("W6", "window", "Головне меню", "set", "description", "", "Перший екран"),
                              ch("L1", "level", "Рівень 1", "remove"),
                              ch("L2", "level", "рівень 1", "rename", "", "", "Лабіринт"),
                              ch("L3", "level", "Рівень 1", "set", "description", "", "Один-єдиний"),
                              ch("R1", "rule", "п1.", "remove"),
                              ch("F1", "field", "", "set", "prop", "topology", "ГЕКСАГОНАЛЬНА"),
                              ch("F2", "field", "", "set", "prop", "Керування", "direct, Клік по клітині"),
                              ch("U1", "entity", "Гравець", "set", "", "", "Герой"),
                              ch("U2", "level", "Рівень 1", "remove", "stat", "hp"),
                              ch("U3", "rule", "П2", "rename", "", "", "П7"),
                              ch("U4", "entity", "Кажан", "remove"),
                              ch("U5", "rule", "П9", "remove"),
                              ch("U6", "entity", "Гравець", "set", "stat", "мана", "5"),
                              ch("U7", "entity", "Стіна", "rename", "", "", "гравець"),
                              ch("U8", "entity", "Гравець", "rename", "state", "оглушений", "Звичайний"),
                              ch("U9", "window", "Гра", "set", "item", "На паузу", "Налаштування"),
                              ch("U10", "field", "", "set", "prop", "колір", "синій"),
                              ch("U11", "field", "", "set", "prop", "topology", "трикутна"),
                              ch("U12", "field", "", "set", "prop", "gravity", "down"),
                              ch("U13", "entity", "Стіна", "set", "description", "", "  "),
                              ch("U14", "window", "Головне меню", "rename", "item", "Грати", "пауза"),
                              ch("U15", "entity", "Гравець", "rename", "state", "летить", "біжить"),
                              ch("U16", "window", "Головне меню", "set", "item", "Рекорди", "Гра"),
                              ch("X1", "entity", "Гравець", "set", "stat", "Життя", "3"),
                              ch("X2", "entity", "Стіна", "remove", "stat", "speed"),
                              ch("X3", "entity", "Двері", "remove", "state", "летить"),
                              ch("X4", "window", "Гра", "remove", "item", "Немає"),
                              ch("X5", "entity", "Стіна", "rename", "", "", "Стіна"),
                              ch("X6", "window", "Гра", "set", "description", "", "Тут  грають"),
                              ch("X7", "field", "", "set", "prop", "size", "20×15"),
                              ch("X8", "entity", "Привид", "rename", "state", "лютий", "злий")]))

    def card(tag, **want):
        x, got = it(tag), it(tag)["data"]
        diff = {k: (got.get(k, x.get(k)), v) for k, v in want.items() if got.get(k, x.get(k)) != v}
        check(f"{tag}: {', '.join(f'{k}={v}' for k, v in want.items() if k in ('was', 'now', 'state', 'hint'))}"[:150], x["group"] == "op" and not diff, diff or x)

    first, ops = d["id"], [x for x in d["items"] if x["group"] == "op"]
    check("every op: key x…, the contract's fields, back false, never needed", all(x["key"][0] == "x" and set(x["data"]) >= {"act", "what", "ref", "title", "part", "key", "label", "was", "now", "gone", "lost", "back"}
          and x["data"]["back"] is False and {"on", "differs", "like", "loose", "made"} <= set(x) for x in ops)
          and not any(k[0] == "x" for x in d["items"] for k in x["needs"]), [x["key"] for x in ops])
    card("Гравцю тепер швидкість 2", act="set", what="entity", ref=player, title="Гравець", part="stat", key="speed", label="Швидкість",
         was="1 кл/тік", now="2 кл/тік", made=f"p-{player}", state="open", loose=False)
    check("the same operation twice — once (the first)", "E1dup" not in [x["quote"] for x in d["items"]])
    card("E2", key="lives", label="Життя", was="3", now="", state="open", loose=True)
    card("E3", key="оглушений", label="стан", was="оглушений", now="приголомшений", hint="")
    card("E4", ref=ghost, was="наляканий", now="тікає", hint="слово зміниться і в правилах: 1")
    card("E5", act="remove", part="state", key="звичайний", was="звичайний", now="")
    card("E6", part="description", key="", label="опис", was="Через неї не пройти", now="Непрохідна", made=f"p-{wall}")
    card("E7", act="rename", part="", label="назва", was="Двері", now="Ворота")
    card("E8", act="remove", title="Привид", was="", now="", made=f"p-{ghost}", gone=[
        {"ref": f"r-{p2}", "text": "П2: КОЛИ Привид × Гравець → ТО життя -1"},
        {"ref": f"r-{p3}", "text": "П3: КОЛИ Привид перейшов у стан «наляканий» → ТО повідомлення «Ура»"},
        {"ref": f"c-{roles}", "text": "картка «Ворог»", "accepted": True}, {"ref": f"c-{chase}", "text": "картка «Погоня за гравцем»", "accepted": False},
        {"ref": f"c-{death}", "text": "картка «Поразка: скінчились життя»", "accepted": True}],
         lost={"rules": 2, "claims": 3, "accepted": 2, "shots": 3})
    card("W1", what="window", ref=pause_w, gone=[{"ref": f"r-{p4}", "text": "П4: КОЛИ ввід «Esc» → ТО відкривається вікно Пауза"},
                                                 {"ref": f"p-{menu_w}", "text": "пункт «Пауза» у «Головне меню» — лишиться без цілі"},
                                                 {"ref": f"p-{game_w}", "text": "пункт «На паузу» у «Гра» — лишиться без цілі"}],
         lost={"rules": 1, "items": 2})
    card("W2", was="Гра", now="Ігровий екран", made=f"p-{game_w}")
    card("W3", part="item", key="Вийти", label="пункт меню", was="Вийти", now="", made=f"p-{menu_w}")
    card("W4", key="Грати", was="Грати", now="Почати")
    card("W5", key="На паузу", label="пункт меню", was="веде на «Пауза»", now="веде на «Головне меню»", made=f"p-{game_w}")
    card("W6", label="опис", was="", now="Перший екран")
    card("L1", what="level", ref=lvl, gone=[], lost={})
    card("L2", title="Рівень 1", was="Рівень 1", now="Лабіринт")
    card("L3", was="Перший", now="Один-єдиний")
    card("R1", what="rule", ref=p1, title="П1", was="КОЛИ Гравець × Стіна → ТО не пускає", made=f"r-{p1}",
         gone=[{"ref": f"c-{walls}", "text": "картка «Непрохідні клітини»", "accepted": False}], lost={"claims": 1, "shots": 2})
    card("F1", what="field", ref=field, title="Поле", key="topology", label="Сітка", was="квадратна", now="гексагональна", made=f"p-{field}")
    card("F2", key="control", label="Керування", was="клавіші = рух аватара", now="клавіші = рух аватара, клік по клітині")
    card("RP", act="replace", what="rule", ref=p2, title="П2", was="КОЛИ Привид × Гравець → ТО життя -1", now="КОЛИ Привид × Гравець → ТО життя -2",
         rule={"when": {"kind": "contact", "a": "Привид", "b": "Гравець"}, "cond": [], "then": [{"kind": "lives", "n": -2}], "note": ""}, made=f"r-{p2}", needs=[])
    for tag, kind in (("X1", SO), ("X2", GONE), ("X3", GONE), ("X4", GONE), ("X5", SO), ("X6", SO), ("X7", SO), ("X8", SO)):
        card(tag, state="exists", hint=kind)
    card("X1", was="3", now="3")
    card("X8", was="лютий", now="злий")
    x9 = it("X9")
    check("a replacement saying what the rule says: the rule's own path, «exists»", x9["group"] == "rule" and x9["state"] == "exists" and x9["made"] == f"r-{p4}", x9)
    why = {x["quote"]: x["data"]["why"] for x in d["items"] if x["group"] == "unknown"}
    kinds = {x["data"]["kind"] for x in d["items"] if x["group"] == "unknown"}
    want = {
        "U1": "«Гравець»: такої зміни помічник не робить — зміни сам на сторінці гри",
        "U2": "«Рівень 1»: такої зміни помічник не робить — зміни сам на сторінці гри",
        "U3": "«П2»: такої зміни помічник не робить — зміни сам на сторінці гри",
        "U4": "Сутності «Кажан» у грі нема — перевір назву; зміни сам на сторінці гри",
        "U5": "Правила «П9» у грі нема — перевір назву; зміни сам на сторінці гри",
        "U6": "Сутність «Гравець»: параметра «мана» у неї нема — це доповнення: додай його сам на картці «Гравець»",
        "U7": "Сутність «Стіна»: «Гравець» у грі вже є — перейменуй сам на картці «Стіна»",
        "U8": "Сутність «Гравець»: стан «Звичайний» у неї вже є — перейменуй сам на картці «Гравець»",
        "U9": "Вікно «Гра»: вікна «Налаштування» у грі нема — зміни сам на картці «Гра»",
        "U10": "Поле: властивості «колір» у поля нема — зміни сам на картці поля",
        "U11": "Поле: «Сітка»: «трикутна» — не зі списку — зміни сам на картці поля",
        "U12": "Поле: «Гравітація» у полі ще не задано — це доповнення: задай сам на картці поля",
        "U13": "Сутність «Стіна»: нове значення порожнє — зміни сам на картці «Стіна»",
        "U14": "Вікно «Головне меню»: пункт «Пауза» у цьому меню вже є — перейменуй сам на картці «Головне меню»",
        "U15": "Сутність «Гравець»: стану «летить» у неї нема — зміни сам на картці «Гравець»",
        "U16": "Вікно «Головне меню»: пункту «Рекорди» у меню нема — зміни сам на картці «Головне меню»",
        "U17": "таке правило вже є: П1 — старе прибери сам"}
    for tag, line in want.items():
        check(f"зроби сам {tag}: {line}"[:120], why.get(tag) == line, why.get(tag))
    check("…every one of kind «change», nothing else unknown", kinds == {"change"} and set(why) == set(want), (kinds, set(why) ^ set(want)))
    print("NOTE ops:", json.dumps({x["data"]["act"]: x for x in ops if x["quote"] in ("Гравцю тепер швидкість 2", "E7", "E8", "RP")}, ensure_ascii=False))

    # the click: never in a batch, alone yes
    e1, bat = it("Гравцю тепер швидкість 2")["key"], it("Кажан")["key"]
    a = apply([e1, bat])
    check("in a batch: the proposal added, the operation left open, no «ops»", it("Кажан", a["draft"])["state"] == "added"
          and it("Гравцю тепер швидкість 2", a["draft"])["state"] == "open" and "ops" not in a["added"] and doc(player)["stats"][0]["value"] == "1", a["added"])
    a = apply([e1, it("E6")["key"]])
    check("two operations together: neither", sum(a["added"].values()) == 0 and doc(player)["stats"][0]["value"] == "1"
          and doc(wall)["description"] == "Через неї не пройти", a["added"])
    a = apply([e1])
    x = it("Гравцю тепер швидкість 2", a["draft"])
    check("alone: written, «ops»: 1, added, back, made stays", a["added"] == {"ops": 1} and a["skipped"] == [] and x["state"] == "added"
          and x["data"]["back"] is True and x["made"] == f"p-{player}" and doc(player)["stats"][0]["value"] == "2", (a, x))
    check("…the history has the stats as a change", changed(player)[-1].get("stats", {}).get("new", [{}])[0].get("value") == "2", changed(player)[-1])
    check("…the stat's auto-card follows its value", mongo[DB].claims.find_one({"part": player, "task": "stat-speed", "auto": True})["params"] == {"value": "2"})
    a = apply([e1])
    check("clicked again: nothing", a["added"] == {} and a["skipped"] == [] and doc(player)["stats"][0]["value"] == "2", a)

    # undo
    d = undo(e1).json()
    x = it("Гравцю тепер швидкість 2")
    check("undo: open again, back false, the value back, its card too", x["state"] == "open" and x["data"]["back"] is False
          and doc(player)["stats"][0]["value"] == "1" and mongo[DB].claims.find_one({"part": player, "task": "stat-speed"})["params"] == {"value": "1"}, x)
    apply([e1])
    put(player, stats=[{"key": "speed", "value": "5"}, {"key": "lives", "value": "3"}])
    r = undo(e1)
    check("undo after the game changed → 409 with its line, nothing written", r.status_code == 409 and r.json()["detail"] == LATE
          and doc(player)["stats"][0]["value"] == "5", r.text)

    # the game changed since the card: nothing written, the card shows the game now
    put(player, stats=[{"key": "speed", "value": "5"}, {"key": "lives", "value": "4"}])
    a = apply([it("E2")["key"]])
    x = it("E2", a["draft"])
    check("drift: skipped with its line, open, `was` from the game", a["skipped"] == [f"«Гравець»: {DRIFT}"] and x["state"] == "open"
          and x["data"]["was"] == "4" and a["added"] == {} and len(doc(player)["stats"]) == 2, (a["skipped"], x))
    a = apply([it("E2")["key"]])
    x = it("E2", a["draft"])
    check("…clicked again: the stat goes, made \"\", back false", x["state"] == "added" and x["made"] == "" and x["data"]["back"] is False
          and [s["key"] for s in doc(player)["stats"]] == ["speed"], x)
    check("…its auto-card goes with it", not mongo[DB].claims.find_one({"part": player, "task": "stat-lives"}))
    r = undo(it("E2")["key"])
    check("a removal has no undo → 409", r.status_code == 409, r.text)

    # a state renamed: in the rules too; undo
    d = cards(answer(changes=[ch("E4", "entity", "Привид", "rename", "state", "наляканий", "тікає")]))
    apply([it("E4")["key"]])
    check("a state renamed on the card and in the rule that names it", doc(ghost)["states"] == ["злий", "тікає"]
          and doc(p3, "rules")["when"]["s"] == "тікає" and changed(p3, "rules")[-1]["when"]["new"]["s"] == "тікає", doc(p3, "rules"))
    undo(it("E4")["key"])
    check("…undo: back in both", doc(ghost)["states"] == ["злий", "наляканий"] and doc(p3, "rules")["when"]["s"] == "наляканий")

    # menu items: renamed, led elsewhere; undo; 409
    d = cards(answer(changes=[ch("W4", "window", "Головне меню", "rename", "item", "Грати", "Почати"),
                              ch("W5", "window", "Гра", "set", "item", "На паузу", "Головне меню"),
                              ch("E6", "entity", "Стіна", "set", "description", "", "Непрохідна"),
                              ch("F1", "field", "", "set", "prop", "topology", "hex"),
                              ch("E7", "entity", "Двері", "rename", "", "", "Ворота")]))
    w4, w5, e6, f1, e7 = (it(t)["key"] for t in ("W4", "W5", "E6", "F1", "E7"))
    apply([w4])
    check("an item renamed, where it leads kept", doc(main_menu)["items"][0] | {} == {"title": "Почати", "window": game_w, "task": "", "note": ""}, doc(main_menu)["items"])
    undo(w4)
    check("…undo: «Грати» again", doc(main_menu)["items"][0]["title"] == "Грати")
    apply([w4])
    put(main_menu, items=[{"title": "Старт", "window": game_w}] + doc(main_menu)["items"][1:])
    check("…renamed by hand since → undo 409", undo(w4).status_code == 409)
    apply([w5])
    check("an item led elsewhere", doc(game_menu)["items"][0]["window"] == menu_w)
    undo(w5)
    check("…undo: back to «Пауза»", doc(game_menu)["items"][0]["window"] == pause_w)
    apply([e6])
    check("a description set", doc(wall)["description"] == "Непрохідна")
    undo(e6)
    check("…undo", doc(wall)["description"] == "Через неї не пройти")
    apply([f1])
    cl = {x["task"] for x in mongo[DB].claims.find({"part": field, "auto": True})}
    check("a field property: hex, its auto-card instead of the square's", doc(field)["props"]["topology"] == "hex" and "grid-hex" in cl and "grid-square" not in cl, cl)
    undo(f1)
    cl = {x["task"] for x in mongo[DB].claims.find({"part": field, "auto": True})}
    check("…undo: square and its card", doc(field)["props"]["topology"] == "square" and "grid-square" in cl and "grid-hex" not in cl, cl)
    apply([e7])
    check("a part renamed, a change in its history", doc(door)["title"] == "Ворота" and changed(door)[-1] == {"title": {"old": "Двері", "new": "Ворота"}}, changed(door)[-1])
    undo(e7)
    check("…undo", doc(door)["title"] == "Двері")

    # a rule replaced: its id and claims stay; undo; 409
    d = cards(answer(rules=[rl("RP", {"kind": "contact", "a": "Привид", "b": "Гравець"}, [{"kind": "lives", "n": -2}], "П2")]))
    rp = it("RP")["key"]
    a = apply([rp])
    check("replaced: the same rule, the new sentence, its claim stays", a["added"] == {"ops": 1} and doc(p2, "rules")["then"] == [{"kind": "lives", "n": -2}]
          and mongo[DB].claims.find_one({"_id": ObjectId(death)})["rule"] == p2 and it("RP", a["draft"])["data"]["back"] is True, a)
    check("…the history has the rule's change", changed(p2, "rules")[-1]["then"]["old"] == [{"kind": "lives", "n": -1}], changed(p2, "rules")[-1])
    undo(rp)
    check("…undo: the old sentence", doc(p2, "rules")["then"] == [{"kind": "lives", "n": -1}])
    apply([rp])
    r = c.put(f"{RULES}/{p2}", json={"when": {"kind": "contact", "a": ghost, "b": player}, "then": [{"kind": "lives", "n": -3}]})
    assert r.status_code == 200, r.text
    check("…changed by hand since → undo 409", undo(rp).status_code == 409 and doc(p2, "rules")["then"][0]["n"] == -3)

    # a replacement naming what the game has not yet: first that, then the rule
    d = cards(answer(rules=[rl("RN", {"kind": "contact", "a": "Летюча миша", "b": "Стіна"}, [{"kind": "block"}], "П1")]))
    rn_draft, rn, bat2 = d["id"], it("RN", group="op"), it("RN", group="entity")
    check("the replacement needs the mentioned entity", rn["needs"] == [bat2["key"]] and rn["data"]["now"] == "КОЛИ Летюча миша × Стіна → ТО не пускає", rn)
    a = apply([rn["key"]])
    check("…alone first: «спершу додай», open, nothing written", a["skipped"] == ["«П1»: спершу додай: «Летюча миша»"]
          and it("RN", a["draft"], "op")["state"] == "open" and doc(p1, "rules")["when"]["a"] == player, a["skipped"])
    apply([bat2["key"]])
    a = apply([rn["key"]])
    bat_id = str(mongo[DB].game_parts.find_one({"game": ObjectId(gid), "title": "Летюча миша"})["_id"])
    check("…then it stands", a["added"] == {"ops": 1} and doc(p1, "rules")["when"]["a"] == bat_id, a)
    check("…the base keeps what the undo needs", kept(rn_draft, rn["key"])["raw"]["now"]["when"]["a"] == bat_id, kept(rn_draft, rn["key"]))

    # the first card again: the rule's removal finds П1 changed, then goes; the entity's finds a new rule
    d = load(first)
    a = apply([it("R1")["key"]])
    check("removal, the rule changed since: skipped, `was` from the game", a["skipped"] == [f"«П1»: {DRIFT}"]
          and it("R1", a["draft"])["data"]["was"] == "КОЛИ Летюча миша × Стіна → ТО не пускає" and doc(p1, "rules"), a["skipped"])
    a = apply([it("R1")["key"]])
    check("…clicked again: the rule goes with its claim", it("R1", a["draft"])["state"] == "added" and it("R1", a["draft"])["made"] == ""
          and not doc(p1, "rules") and not mongo[DB].claims.find_one({"_id": ObjectId(walls)}), a)
    p5 = rule({"when": {"kind": "tick"}, "then": [{"kind": "move", "a": ghost, "dir": "toward"}]})
    a = apply([it("E8")["key"]])
    x = it("E8", a["draft"])
    check("removal, a rule naming it since: skipped, what goes counted anew", a["skipped"] == [f"«Привид»: {DRIFT}"] and x["state"] == "open"
          and x["data"]["lost"]["rules"] == 3 and f"r-{p5}" in [g["ref"] for g in x["data"]["gone"]] and doc(ghost), x["data"])
    a = apply([it("E8")["key"]])
    check("…clicked again: the entity goes with its rules, claims and the rules' claims", it("E8", a["draft"])["state"] == "added"
          and not doc(ghost) and not any(doc(r, "rules") for r in (p2, p3, p5)) and not mongo[DB].claims.find_one({"_id": ObjectId(death)})
          and not mongo[DB].claims.find_one({"part": ghost}), a)
    check("…its history row: deleted", changed(ghost)[-1]["title"] == {"old": "Привид", "new": None}, changed(ghost)[-1])
    a = apply([it("W1")["key"]])
    w1 = it("W1", a["draft"])
    check("a window removed: its rule goes, the items leading to it lead nowhere", w1["state"] == "added" and not doc(pause_w) and a["skipped"] == []
          and not doc(p4, "rules") and doc(main_menu)["items"][2]["window"] == "" and doc(game_menu)["items"][0]["window"] == "", a)
    check("…the rule's label shifted since (П4 → П1): the words refreshed, no «інакше» — the same things went", w1["data"]["gone"][0]["text"].startswith("П1: "), w1["data"])

    # an operation rejected and brought back; the target gone; the bit gone
    l2, l3 = it("L2")["key"], it("L3")["key"]
    check("rejected", it("L2", state([l2], "rejected"))["state"] == "rejected")
    a = apply([l2])
    check("…a rejected one clicked: nothing", a["added"] == {} and doc(lvl)["title"] == "Рівень 1")
    check("…brought back", it("L2", state([l2], "open"))["state"] == "open")
    c.delete(f"{PARTS}/{lvl}")
    a = apply([l3])
    check("the target deleted by hand: «exists», «уже нема», made \"\"", it("L3", a["draft"])["state"] == "exists" and it("L3", a["draft"])["hint"] == GONE
          and it("L3", a["draft"])["made"] == "" and a["skipped"] == [], it("L3", a["draft"]))
    put(main_menu, items=[x for x in doc(main_menu)["items"] if x["title"] != "Вийти"])
    a = apply([it("W3")["key"]])
    check("the bit deleted by hand: «exists», «уже нема»", it("W3", a["draft"])["state"] == "exists" and it("W3", a["draft"])["hint"] == GONE, it("W3", a["draft"]))

    # a proposal whose thing was deleted on the page may be added again; one still there stays added
    c.delete(f"{PARTS}/{mongo[DB].game_parts.find_one({'game': ObjectId(gid), 'title': 'Кажан'})['_id']}")
    x = it("Кажан", state([bat], "open"))
    check("deleted by hand → open, made \"\"", x["state"] == "open" and x["made"] == "", x)
    d = load(rn_draft)
    x = it("RN", state([bat2["key"]], "open"), "entity")
    check("…still in the game → stays added", x["state"] == "added" and x["made"] == f"p-{bat_id}", x)
    d = load(first)
    x = it("Гравцю тепер швидкість 2", state([e1], "open"))
    check("…an operation added is no proposal: stays added", x["state"] == "added", x)

    # a rename's new title in the same answer: it stands for the part renamed; clicked first, the proposals still find it
    def ent(title, **kw):
        return {"title": title, "role": "gate", "icon": "", "description": "", "stats": [], "states": [], "claims": [], "same": "",
                "quote": f"про {title}"} | kw

    def win(title, task="end-screen", items=()):
        return {"title": title, "task": task, "description": "", "claims": [], "same": "", "quote": f"вікно {title}",
                "items": [{"title": t, "window": w, "task": "", "note": ""} for t, w in items]}

    d = cards(answer(entities=[ent("Ворота", stats=[{"key": "lives", "value": "2", "unit": ""}])],
                     windows=[win("Головне меню", "main-menu", [("Налаштування", "Ігровий екран")])],
                     rules=[rl("NR", {"kind": "contact", "a": "Гравець", "b": "Ворота"}, [{"kind": "block"}])],
                     changes=[ch("RD", "entity", "Двері", "rename", "", "", "Ворота"), ch("RW", "window", "Гра", "rename", "", "", "Ігровий екран"),
                              ch("RX", "entity", "Ворота", "set", "description", "", "Нові ворота")]))
    gate, nr, mm = it("про Ворота"), it("NR"), it("вікно Головне меню")
    check("a rule under the new name points at the part renamed — no twin proposed", nr["group"] == "rule" and nr["data"]["when"]["b"] == "Двері"
          and nr["needs"] == [] and not [x for x in d["items"] if x["group"] == "entity" and not x["on"]], d["items"])
    check("an entity under the new name adds onto the part renamed", gate["on"] == door
          and gate["data"] == {"title": "Двері", "role": "gate", "stats": [{"key": "lives", "value": "2"}]}, gate)
    check("a menu item to the new name leads to the window renamed", mm["on"] == menu_w and mm["data"]["items"] == [{"title": "Налаштування", "window": "Гра"}], mm)
    check("another change under the new name finds the part; the renames as before", it("RX")["group"] == "op" and it("RX")["data"]["ref"] == door
          and it("RD")["data"]["now"] == "Ворота" and it("RW")["data"]["now"] == "Ігровий екран", [it(t) for t in ("RX", "RD", "RW")])
    apply([it("RD")["key"]])
    apply([it("RW")["key"]])
    a = apply([nr["key"], gate["key"], mm["key"]])
    check("renamed first, the proposals then: they find the parts, no twin made", a["skipped"] == []
          and all(it(t, a["draft"])["state"] == "added" for t in ("NR", "про Ворота", "вікно Головне меню"))
          and mongo[DB].rules.find_one({"game": ObjectId(gid), "when.kind": "contact", "when.b": door}) and [s["key"] for s in doc(door)["stats"]] == ["lives"]
          and not mongo[DB].game_parts.find_one({"game": ObjectId(gid), "title": {"$in": ["Двері", "Гра"]}})
          and {"title": "Налаштування", "window": game_w, "task": "", "note": ""} in doc(main_menu)["items"], (a, doc(main_menu)["items"]))
    check("…their cards say the titles now", it("NR", a["draft"])["data"]["when"]["b"] == "Ворота" and it("про Ворота", a["draft"])["data"]["title"] == "Ворота")

    # a menu item to a window proposed alongside
    d = cards(answer(windows=[win("Перемога")], changes=[ch("SI", "window", "Головне меню", "set", "item", "Старт", "перемога")]))
    si, won = it("SI"), it("вікно Перемога")
    check("an item to a window proposed alongside: it needs that one, «веде на» its title", si["group"] == "op" and si["needs"] == [won["key"]] and si["state"] == "open"
          and (si["data"]["was"], si["data"]["now"]) == ("веде на «Ігровий екран»", "веде на «Перемога»"), si)
    a = apply([si["key"]])
    check("…clicked first: «спершу додай: вікно», open", a["skipped"] == ["«Головне меню»: спершу додай: вікно «Перемога»"]
          and it("SI", a["draft"])["state"] == "open" and doc(main_menu)["items"][0]["window"] == game_w, a["skipped"])
    apply([won["key"]])
    a = apply([si["key"]])
    won_id = str(mongo[DB].game_parts.find_one({"game": ObjectId(gid), "title": "Перемога"})["_id"])
    check("…the window added: the item leads to it", a["added"] == {"ops": 1} and doc(main_menu)["items"][0]["window"] == won_id, a)
    undo(si["key"])
    check("…undo: back", doc(main_menu)["items"][0]["window"] == game_w)

    # what the removal of a thing takes anyway
    walls_rule = rule({"when": {"kind": "contact", "a": player, "b": wall}, "then": [{"kind": "block"}]})
    order = [str(r["_id"]) for r in mongo[DB].rules.find({"game": ObjectId(gid)}).sort([("created_at", 1), ("_id", 1)])]
    d = cards(answer(changes=[ch("WR", "rule", f"П{order.index(walls_rule) + 1}", "remove"), ch("WE", "entity", "Стіна", "remove"),
                              ch("GW", "window", "Ігровий екран", "remove"), ch("GI", "window", "Головне меню", "remove", "item", "Старт")]))
    quotes = [x["quote"] for x in d["items"]]
    check("a rule the entity's removal takes anyway — left out, the entity's card lists it", "WR" not in quotes
          and f"r-{walls_rule}" in [g["ref"] for g in it("WE")["data"]["gone"]], d["items"])
    check("…a menu item leading to a removed window: its own operation still", it("GI")["group"] == "op" and it("GW")["group"] == "op")

    # a state removed: the rules that name it stay
    rule({"when": {"kind": "state_on", "a": player, "s": "оглушений"}, "then": [{"kind": "message", "text": "Ой"}]})
    d = cards(answer(changes=[ch("RS", "entity", "Гравець", "remove", "state", "оглушений")]))
    check("a state removed: the hint counts the rules that keep naming it", it("RS")["hint"] == "цей стан називають правила: 1 — вони лишаться, перевір їх", it("RS"))

    # a value said with the stat's unit
    d = cards(answer(changes=[ch("UN", "entity", "Гравець", "set", "stat", "speed", "3 кл/тік")]))
    check("the stat's own unit said with the value: not doubled", (it("UN")["data"]["now"], it("UN")["raw"]["now"]) == ("3 кл/тік", "3"), it("UN"))
    d = cards(answer(changes=[ch("UO", "entity", "Гравець", "set", "stat", "speed", "3 с")]))
    check("…another word stays the student's", (it("UO")["data"]["now"], it("UO")["raw"]["now"]) == ("3 с кл/тік", "3 с"), it("UO"))

    # a coin lost by a change that is no removal: an accepted auto-card goes with a stat or an option
    speed = mongo[DB].claims.find_one({"part": player, "task": "stat-speed", "auto": True})["_id"]
    square = mongo[DB].claims.find_one({"part": field, "task": "grid-square", "auto": True})["_id"]
    mongo[DB].claims.update_one({"_id": speed}, {"$set": {"status": "accepted", "shots": ["x.png"]}})
    mongo[DB].claims.update_one({"_id": square}, {"$set": {"status": "accepted"}})
    d = cards(answer(changes=[ch("LS", "entity", "Гравець", "remove", "stat", "speed"), ch("LT", "field", "", "set", "prop", "topology", "hex")]))
    check("a stat's removal: its accepted auto-card in gone and lost", it("LS")["data"]["gone"] == [{"ref": f"c-{speed}", "text": "картка «Швидкість»", "accepted": True}]
          and it("LS")["data"]["lost"] == {"claims": 1, "accepted": 1, "shots": 1}, it("LS")["data"])
    check("an option swapped: the old one's accepted auto-card", it("LT")["data"]["gone"] == [{"ref": f"c-{square}", "text": "картка «Квадратна»", "accepted": True}]
          and it("LT")["data"]["lost"] == {"claims": 1, "accepted": 1}, it("LT")["data"])
    mongo[DB].claims.update_one({"_id": square}, {"$set": {"status": "returned"}})
    a = apply([it("LT")["key"]])
    check("…the teacher's word changed since: «інакше», nothing written, the card without it", a["skipped"] == [f"«Поле»: {DRIFT}"]
          and (it("LT", a["draft"])["data"]["gone"], it("LT", a["draft"])["data"]["lost"]) == ([], {}) and doc(field)["props"]["topology"] == "square", a["skipped"])
    a = apply([it("LT")["key"]])
    check("…clicked again: swapped", it("LT", a["draft"])["state"] == "added" and doc(field)["props"]["topology"] == "hex")
    a = apply([it("LS")["key"]])
    check("…the stat goes, its accepted card with it", it("LS", a["draft"])["state"] == "added" and not mongo[DB].claims.find_one({"_id": speed}))

    # no field yet; the replay's context
    login("nofield@nure.ua")
    c.post("/api/my/game", json={"title": "Порожня", "base_custom": "своя"})
    d = cards(answer(changes=[ch("NF", "field", "", "set", "prop", "topology", "hex")]))
    check("no field in the game → «зроби сам»", it("NF")["group"] == "unknown" and it("NF")["data"]["why"] == "Поля в грі ще нема — перевір назву; зміни сам на сторінці гри", it("NF"))
    items = normalize.items(answer(changes=[ch("RE", "entity", "гравець", "rename", "", "", "Герой")]), c.portal.call(context.of_names, ["Гравець"]))
    check("ai.replay's context: a rename of a named thing", items[0]["group"] == "op" and items[0]["data"]["was"] == "Гравець" and items[0]["data"]["now"] == "Герой", items)

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
