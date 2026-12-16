"""Smoke: the versions of the defense desk (T449) — a defense saved by version 1 reads and edits with no migration; a page
sends only what it changed, each change touches its own key and stamps its own field, the raw document says so field by
field; the first start or end now moves a defense to the new desk; own phrases, questions and the bank of them; nothing
new reaches an agent or a student.
Run from app/api: DB_NAME=python_labs_t449_scheme_smoke TG_BOT_TOKEN= uv run python tests/smoke_defense_scheme.py"""
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.getcwd())
from bson import ObjectId  # noqa: E402
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)

from fastapi.testclient import TestClient  # noqa: E402

import defense_vocab as V  # noqa: E402
import main  # noqa: E402
from core.config import settings  # noqa: E402

settings.agent_tokens = "claude:tok"
AGENT = {"Authorization": "Bearer tok"}
D = "/api/defenses"
FACTS, RATES = {"own": "yes", "explains": "partly", "runs": "no"}, {"grasp": 3, "game": 2.5, "all": 4}
LATER = {"seen": {}, "phrases": [], "asks": [], "grade": None, "grade_final": False, "grade_note": "", "told": {}, "wish": {}}  # the model's own since version 1
NEW = ("seen", "phrases", "asks")
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def login(c, email, status):
    settings.fake_user_email = email
    c.get("/api/auth/dev-login")
    mongo[DB].users.update_one({"email": email}, {"$set": {"status": status, "group": "ПЗПІ-25-1"}})


def v1(**over) -> str:
    """A defense in the exact shape version 1 saved it, straight into Mongo."""
    n = mongo[DB].defenses.count_documents({})
    doc = {"student": "stud@nure.ua", "labs": [1, 2], "kind": "online", "started_at": datetime(2026, 12, 14, 10), "ended_at": datetime(2026, 12, 14, 10, 25),
           "opened_at": None, "facts": dict(FACTS), "rates": dict(RATES), "marks": ["star", "nerves"], "note": "сильний, але квапиться", "result": "cond",
           "rank": 1.5, "scale": 1, "link": "https://youtu.be/rec", "sent_at": None, "by": "admin@nure.ua", "created_at": datetime(2026, 12, 14, 9) + timedelta(minutes=n)}
    return str(mongo[DB].defenses.insert_one(doc | over).inserted_id)


def raw(did):
    return mongo[DB].defenses.find_one({"_id": ObjectId(did)}, {"_id": 0})


def changed(before, after):
    """What an edit changed in the raw document; a field the model adds with its default is no change."""
    return {k: after.get(k) for k in before.keys() | after.keys() if before.get(k, LATER.get(k)) != after.get(k, LATER.get(k))}


def at(hours=0):
    return (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()


with TestClient(main.app) as c:
    login(c, "stud@nure.ua", "student")
    login(c, "admin@nure.ua", "admin")
    old = v1()
    first = raw(old)
    p = c.get(f"{D}/{old}").json()
    check("a version-1 defense reads: every old field as saved, the new ones empty", (p["facts"], p["rates"], p["marks"], p["note"], p["result"], p["scale"])
          == (FACTS, RATES, ["star", "nerves"], "сильний, але квапиться", "cond", 1) and (p["seen"], p["phrases"], p["asks"], p["grade"]) == ({}, [], [], None), p)
    check("…in the list too, and a read writes nothing", [x["rates"] for x in c.get(D).json()] == [RATES] and raw(old) == first)

    seen = {}

    def step(name, body, want, stamps=()):
        """`want` — the fields the edit changes, with their new values; `stamps` — the fields it stamps; the rest stays."""
        before = raw(old)
        r = c.put(f"{D}/{old}", json=body)
        seen.update(dict.fromkeys(stamps, 2))
        got = changed(before, raw(old))
        check(name, r.status_code == 200 and got == want | ({"seen": dict(seen)} if stamps and seen != before.get("seen", {}) else {}), (r.status_code, got))

    step("a fact added: only that key, only its stamp", {"facts": {"basics": "mostly"}}, {"facts": FACTS | {"basics": "mostly"}}, ["facts.basics"])
    step("a fact sent as it is (an old page sends them all): nothing changes, no stamp", {"facts": {"own": "yes"}}, {})
    step("a fact taken back: only that key goes", {"facts": {"runs": None}}, {"facts": {"own": "yes", "explains": "partly", "basics": "mostly"}}, ["facts.runs"])
    step("a step and a half: only that scale", {"rates": {"game": 3.5}}, {"rates": RATES | {"game": 3.5}}, ["rates.game"])
    step("the new top step and the new scale", {"rates": {"all": 5, "ai": 1.5}}, {"rates": RATES | {"game": 3.5, "all": 5, "ai": 1.5}}, ["rates.all", "rates.ai"])
    step("a mark on: added at the end", {"marks": {"tired": True}}, {"marks": ["star", "nerves", "tired"]}, ["marks.tired"])
    step("a mark off: only it goes", {"marks": {"nerves": False}}, {"marks": ["star", "tired"]}, ["marks.nerves"])
    step("a grade: stamped as a whole", {"grade": 78, "grade_note": "до 85 — тести"}, {"grade": 78, "grade_note": "до 85 — тести"}, ["grade"])
    step("a note stamps nothing", {"note": "сильний; квапиться менше"}, {"note": "сильний; квапиться менше"})
    step("a link stamps nothing", {"link": "https://youtu.be/rec2"}, {"link": "https://youtu.be/rec2"})
    step("the labs stamp nothing", {"labs": [2, 1, 3]}, {"labs": [1, 2, 3]})
    step("«looked, leave it»: only the stamps", {"seen": ["rates.grasp", "facts.explains"]}, {}, ["rates.grasp", "facts.explains"])
    step("a phrase: one line, its tone", {"phrases": {"  Пояснює своїми\n  словами. ": "good"}}, {"phrases": [{"text": "Пояснює своїми словами.", "tone": "good"}]}, ["phrases"])
    step("the same phrase in another case and without the dot: the first spelling, the new tone; a new one to the end, cut",
         {"phrases": {"пояснює своїми словами": "memo", "довго шукає в коді": "bad", "x" * 100: "good"}},
         {"phrases": [{"text": "Пояснює своїми словами.", "tone": "memo"}, {"text": "довго шукає в коді", "tone": "bad"}, {"text": "x" * V.PHRASE, "tone": "good"}]})
    step("a phrase taken back by its likeness", {"phrases": {"ДОВГО шукає в коді.": None, "x" * 80: None}}, {"phrases": [{"text": "Пояснює своїми словами.", "tone": "memo"}]})
    q1 = {"id": "q1", "q": "Навіщо тут клас?", "a": "", "note": ""}
    step("a question: a new row, one line", {"asks": {"q1": {"q": "  Навіщо\n  тут клас? "}}}, {"asks": [q1]}, ["asks"])
    q1 |= {"a": "mostly", "note": "сам дійшов до відповіді"}
    step("its answer and a word beside it; a second one cut to the limit",
         {"asks": {"q1": {"a": "mostly", "note": " сам дійшов\nдо відповіді "}, "Q2": {"q": "Що повертає ця функція? " + "x" * 300}}},
         {"asks": [q1, {"id": "Q2", "q": ("Що повертає ця функція? " + "x" * 300)[:V.ASK], "a": "", "note": ""}]})
    step("a question taken back", {"asks": {"Q2": None}}, {"asks": [q1]})
    r = raw(old)
    check("scale stays 1 after every edit", r["scale"] == 1, r["scale"])

    before = raw(old)
    stale = c.put(f"{D}/{old}", json={"facts": {"own": "yes", "explains": "partly", "runs": "yes"}, "rates": {"grasp": 3, "game": 3.5, "all": 4}}).json()
    check("an old page's whole facts and rates: the keys added meanwhile stay", stale["facts"] == {"own": "yes", "explains": "partly", "basics": "mostly", "runs": "yes"}
          and stale["rates"] == {"grasp": 3, "game": 3.5, "all": 4, "ai": 1.5}, (stale["facts"], stale["rates"]))
    listed = c.put(f"{D}/{old}", json={"marks": ["star", "idea"]}).json()
    check("an old page's list of marks replaces them, as before; only the marks that changed are stamped", listed["marks"] == ["star", "idea"]
          and {k for k in listed["seen"] if k.startswith("marks.")} - {k for k in before["seen"] if k.startswith("marks.")} == {"marks.idea"}
          and "marks.star" not in listed["seen"] and listed["seen"]["marks.tired"] == 2, listed["seen"])
    mongo[DB].defenses.update_one({"_id": ObjectId(old)}, {"$set": {"facts.later": "maybe", "rates.later": 9}})
    c.put(f"{D}/{old}", json={"facts": {"own": "no"}, "rates": {"grasp": 2}})
    r = raw(old)
    check("a key a later desk wrote stays through an edit of another", r["facts"]["later"] == "maybe" and r["rates"]["later"] == 9 and r["facts"]["own"] == "no", r["facts"])

    before = raw(old)
    wrong = [{"facts": {"nope": "yes"}}, {"facts": {"own": "maybe"}}, {"facts": {"own": 1}}, {"facts": {"own": ["yes"]}}, {"rates": {"grasp": 5}},
             {"rates": {"grasp": 4.5}}, {"rates": {"all": 5.5}}, {"rates": {"all": 2.2}}, {"rates": {"ai": True}}, {"rates": {"grasp": "3"}}, {"rates": {"nope": 1}},
             {"marks": {"nope": True}}, {"marks": {"star": "yes"}}, {"marks": ["star", "nope"]}, {"seen": ["facts.nope"]}, {"seen": ["note"]}, {"seen": ["facts"]},
             {"phrases": {"гарно": "great"}}, {"phrases": {"  ": "good"}}, {"phrases": {"гарно": 1}}, {"asks": {"no id!": {"q": "x"}}}, {"asks": {"a" * 25: {"q": "x"}}},
             {"asks": {"z1": {"a": "yes"}}}, {"asks": {"z1": {"q": "x", "a": "maybe"}}}, {"asks": {"z1": {"q": "x", "x": "y"}}}, {"asks": {"z1": "x"}},
             {"asks": {"z1": {"q": 1}}}, {"asks": {"q1": {"q": "  "}}}, {"note": "не мало б записатись", "facts": {"own": "yes", "nope": "yes"}}]
    codes = [c.put(f"{D}/{old}", json=b).status_code for b in wrong]
    said = c.put(f"{D}/{old}", json={"facts": {"own": "maybe"}}).json().get("detail")
    check("an unknown key or value → 422, and nothing of the request is saved", set(codes) == {422} and raw(old) == before and said == "Такого значення в захисті нема.",
          [b for b, s in zip(wrong, codes) if s != 422])
    check("an empty question → its own words", c.put(f"{D}/{old}", json={"asks": {"q1": {"q": " "}}}).json().get("detail") == "Питання не може бути порожнім.")

    hist = list(mongo[DB].history.find({"doc_id": ObjectId(old)}).sort("_id", 1))
    firsts = {k: next(h["changes"][k]["old"] for h in hist if k in h["changes"]) for k in ("facts", "rates", "marks", "note", "link", "labs")}
    check("the history keeps the old values", firsts == {"facts": FACTS, "rates": RATES, "marks": ["star", "nerves"], "note": "сильний, але квапиться",
                                                          "link": "https://youtu.be/rec", "labs": [1, 2]}, firsts)

    planned = v1(started_at=None, ended_at=None, facts={"own": "yes"}, rates={"grasp": 2}, marks=["star"], grade=70)
    c.put(f"{D}/{planned}", json={"facts": {"explains": "no"}, "phrases": {"поспішав": "memo"}})
    c.put(f"{D}/{planned}", json={"started_at": at(0)})
    r, h = raw(planned), mongo[DB].history.find_one({"doc_id": ObjectId(planned)}, sort=[("_id", -1)])
    check("a first start now: the new desk; the old answers keep version 1, the ones touched since — 2", r["scale"] == 2 and r["seen"] == {
        "facts.own": 1, "rates.grasp": 1, "marks.star": 1, "grade": 1, "facts.explains": 2, "phrases": 2}, r["seen"])
    check("…in one change with the start", set(h["changes"]) == {"started_at", "seen", "scale"}, h["changes"].keys())
    going = {"started_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=3), "ended_at": None}  # on while the new desk came
    ended = v1(**going, marks=[])
    c.put(f"{D}/{ended}", json={"ended_at": at(0)})
    check("a first end of a defense going on now: the same", raw(ended)["scale"] == 2 and raw(ended)["seen"] == {
        "facts.own": 1, "facts.explains": 1, "facts.runs": 1, "rates.grasp": 1, "rates.game": 1, "rates.all": 1}, raw(ended))
    for name, did, body in (("a start written in two days later", v1(started_at=None, ended_at=None), {"started_at": at(48), "ended_at": at(47)}),
                            ("a defense of days ago ended only now", v1(ended_at=None), {"ended_at": at(0)}),
                            ("a start moved to now when there was one", v1(), {"started_at": at(0), "ended_at": at(-1)})):
        before = raw(did)
        c.put(f"{D}/{did}", json=body)
        check(f"{name}: no new desk", raw(did)["scale"] == 1 and raw(did).get("seen", {}) == {} and raw(did)["facts"] == before["facts"], raw(did))
    fresh = c.post(D, json={"nick": "stud", "start": False}).json()["id"]
    c.put(f"{D}/{fresh}", json={"facts": {"own": "yes"}})
    c.put(f"{D}/{fresh}", json={"started_at": at(0)})
    check("a defense of the new desk: a start moves nothing", raw(fresh)["scale"] == V.SCALE and raw(fresh)["seen"] == {"facts.own": 2}, raw(fresh))
    late = v1(ended_at=None)
    c.post(f"{D}/{late}/send")
    check("…and sent only now: no new desk", raw(late)["scale"] == 1 and not raw(late).get("seen") and raw(late)["ended_at"], raw(late))
    unsent = v1(**going)
    c.post(f"{D}/{unsent}/send")
    check("«send» gives the first end: the new desk too", raw(unsent)["scale"] == 2 and raw(unsent)["seen"]["facts.own"] == 1 and raw(unsent)["sent_at"], raw(unsent))

    both, kept = v1(), []
    with ThreadPoolExecutor(3) as pool:  # the note's autosave and two clicks at the same moment
        for n in range(20):
            say, step_, on = f"слово {n}", 1 + n % 4, n % 2 == 0
            list(pool.map(lambda b: c.put(f"{D}/{both}", json=b), [{"note": say}, {"rates": {"ai": step_}}, {"marks": {"more": on}}]))
            r = raw(both)
            kept.append((r["note"], r["rates"]["ai"], "more" in r["marks"]) == (say, step_, on))
    check("saves at the same moment undo none of each other", all(kept), f"{kept.count(False)} of {len(kept)} rounds lost a save")

    c.put(f"{D}/{fresh}", json={"phrases": {"пояснює своїми словами": "good", "Новий вираз": "bad"}, "asks": {"k1": {"q": "навіщо тут клас?."}, "k2": {"q": "Як ти тестував гру?"}}})
    b = c.get(f"{D}/bank").json()
    used = [{"text": "Пояснює своїми словами.", "tone": "good", "n": 2}, {"text": "поспішав", "tone": "memo", "n": 1}, {"text": "Новий вираз", "tone": "bad", "n": 1}]
    seeds = [{"text": t, "tone": tone, "n": 0} for tone, texts in V.PHRASES.items() for t in texts if t not in ("пояснює своїми словами", "поспішав")]
    check("the bank of phrases: one row per likeness, the first spelling and the latest tone, the most used first, the samples after",
          b["phrases"] == used + seeds, b["phrases"][:4])
    check("the bank of questions the same way", b["asks"] == [{"q": "Навіщо тут клас?", "n": 2}, {"q": "Як ти тестував гру?", "n": 1}]
          + [{"q": q, "n": 0} for q in V.ASKS if q != "Навіщо тут клас?"], b["asks"][:3])

    a = c.get(f"{D}/{old}", headers=AGENT).json()
    rows = c.get(D, headers=AGENT).json()
    check("an agent reads none of the new fields: page, others, list", not {*NEW, "facts", "rates", "marks", "scale"} & (a.keys() | {k for o in a["others"] for k in o}
                                                                                                                 | {k for x in rows for k in x}), a.keys())
    c.cookies.clear()
    check("the bank is the teacher's: an agent's bare token → 401", c.get(f"{D}/bank", headers=AGENT).status_code == 401)
    login(c, "stud@nure.ua", "student")
    mine = c.get("/api/my/remarks").json()["defenses"]
    check("a student reads none of the new fields, nor the bank", mine and all(not {*NEW, "facts", "rates", "marks", "scale"} & m.keys() for m in mine)
          and c.get(f"{D}/bank").status_code == 403, [m.keys() for m in mine])

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
