"""Smoke: an answer line written in the words of a forwarded message (T483, T480 P9) — an attempt on the student's card at the
time of the message, in «Вхідні» a row of its own; a foreign card waits with the reason; an older message does not undo what the
card says; messages forwarded before the words were read are caught up. Through the bot's real handler, Telegram and Google
stubbed. Made-up data. Run from sites/ods/api: DB_NAME=ods_t483_words_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python tests/smoke_intake_words.py"""
import asyncio
import io
import os
import sys
from datetime import datetime, timezone
from itertools import count
from pathlib import Path

sys.path[:0] = [os.getcwd(), str(Path(__file__).parent)]
from pymongo import MongoClient  # noqa: E402

import nb_fixture as fx  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)
db = mongo[DB]
os.environ |= {"SESSION_SECRET": os.environ.get("SESSION_SECRET", "x"), "LAB_GATES": ""}
results = []


def check(name, cond, extra=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


from aiogram.types import Chat, Document, Message, MessageOriginUser, PhotoSize  # noqa: E402
from aiogram.types import User as TgUser  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import intake_words  # noqa: E402
import main  # noqa: E402
from bot import intake as bot_intake  # noqa: E402
from core.bot import notify  # noqa: E402
from core.config import settings  # noqa: E402
from core.models.user import User  # noqa: E402

KEY = {"x": {"value": 2, "step": 0, "traps": []}, "y": {"value": 3, "step": 0, "traps": []}}
L1, HALF, L2 = "LAB1 КН-1-01 x=2 y=3", "LAB1 КН-1-01 x=2 y=9", "LAB2 КН-1-01 x=2 y=3"
seq = count(100)
FILES = {"same": fx.notebook(fx.student("КН-1-02", 1)), "bare": fx.notebook(fx.student("КН-1-02", 2, ""))}


class FakeBot:
    async def send_message(self, *a, **k):
        pass

    async def set_message_reaction(self, *a, **k):
        pass

    async def download(self, file_id):
        return io.BytesIO(FILES[file_id])


notify.bot = lambda: FakeBot()
TEACHER = TgUser(id=7, is_bot=False, first_name="Віталій")
A, B = (TgUser(id=n, is_bot=False, first_name=name) for n, name in ((101, "Анна"), (102, "Богдан")))


def at(day, hour=10):
    return datetime(2026, 12, day, hour, tzinfo=timezone.utc)


def fwd(who, when, text, media=None):
    more = {"photo": media} if isinstance(media, list) else {"document": media}
    return Message(message_id=next(seq), date=datetime.now(timezone.utc), chat=Chat(id=7, type="private"), from_user=TEACHER,
                   forward_origin=MessageOriginUser(date=when, sender_user=who), text=None if media else text, caption=text if media else None, **more)


async def burst(msgs, admin):
    await asyncio.gather(*(bot_intake.forwarded(m, admin) for m in msgs))
    b = bot_intake.BURSTS.pop(TEACHER.id)
    b.timer.cancel()
    return await bot_intake.close(b.ids, b.again, b.other)


def rows(when):
    return list(db.forwards.find({"sent_at": when.replace(tzinfo=None)}).sort("_id"))


def card(lab, n=1):
    v = db.variants.find_one({"lab": lab, "vid": f"КН-1-{n:02d}"})
    return v["attempts"], sum(x["ok"] for x in v["verdict"].values()), *(v[k] and v[k].day for k in ("line_at", "checked_at"))


said = intake_words.lines
check("found: in a sentence, over two lines, two labs, once each; a stop is not the line's", said(f"Ось: {L1}. Дякую, і LAB2 КН-1-01\nx=2  y=3\n{L1}") == [L1, L2], said(L1))
check("not found: words about a lab, a line without answers; one the notebook carries", said("LAB2 зробив, LAB1 КН-1-01") == [] and said(L1, ["LAB1 КН-1-01  x=2 y=3"]) == [])

with TestClient(main.app) as c:
    run = c.portal.call
    db.variants.insert_many([{"lab": lab, "vid": f"КН-1-{n:02d}", "group": "КН-1", "n": n, "card": "", "answers": KEY, "student": e}
                             for lab in (1, 2) for n, e in ((1, "a@nure.ua"), (2, "b@nure.ua"))])
    for email, status, fields in (("a@nure.ua", "student", {"last_name": "Антоненко", "first_name": "Анна", "tg_chat_id": 101}),
                                  ("b@nure.ua", "student", {"last_name": "Бойко", "first_name": "Богдан", "tg_chat_id": 102}), ("admin@nure.ua", "admin", {"tg_chat_id": 7})):
        settings.fake_user_email = email
        c.get("/api/auth/dev-login")
        db.users.update_one({"email": email}, {"$set": {"status": status, "group": "КН-1", **fields}})
    admin = run(User.find_one, User.email == "admin@nure.ua")

    say = run(burst, [fwd(A, at(3), f"сайт не приймає, тому тут: {HALF}. Дякую")], admin)
    r = rows(at(3))
    check("a line in the words: one row — the words, the line, its lab, card and score", len(r) == 1 and r[0]["text"].startswith("сайт") and (r[0]["kind"], r[0]["lab"], r[0]["vid"],
          r[0]["ok"], r[0]["total"]) == ("line", 1, "КН-1-01", 1, 2), r)
    check("…an attempt on the card at the time of the message", card(1) == (1, 1, 3, 3) and r[0]["version"] and db.history.find_one({"note": "рядок із повідомлення 1/2", "actor": "admin@nure.ua"}), card(1))
    check("summary: the line, counted", "📨 Рядок · Лаба 1 · КН-1-01 · 1/2 ✅ · 03.12 12:00 · зараховано" in say, say)
    run(burst, [fwd(A, at(5), L1), fwd(A, at(1), "LAB1 КН-1-01 x=7 y=9")], admin)
    check("a newer line — the card's; an older message — the first time only, one more attempt", card(1) == (3, 2, 1, 5), card(1))
    run(burst, [fwd(A, at(6), f"ще раз {L1}")], admin)
    check("the line the card has — not one more attempt nor a later hand-in", card(1) == (3, 2, 1, 5) and rows(at(6))[0]["version"], card(1))
    check("…the message again: nothing new", "♻️ вже були: 1" in run(burst, [fwd(A, at(6), f"ще раз {L1}")], admin) and len(rows(at(6))) == 1)

    nb = lambda k: Document(file_id=k, file_unique_id=f"u{k}", file_name=f"{k}.ipynb", file_size=5000)  # noqa: E731
    photo = [PhotoSize(file_id="p", file_unique_id="up", width=9, height=9, file_size=900)]
    run(burst, [fwd(B, at(7), "LAB1 КН-1-02 x=2 y=3", nb("same")), fwd(B, at(8), "рядок: LAB2 КН-1-02 x=2 y=3", nb("bare")), fwd(B, at(9), "LAB2 КН-1-02 x=2 y=1", photo)], admin)
    check("the notebook carries the same line — the notebook's row only", [x["kind"] for x in rows(at(7))] == ["ipynb"] and card(1, 2) == (1, 2, 7, 7), rows(at(7)))
    b8 = rows(at(8))
    check("a notebook without a line, the line in the caption: both count", [(x["kind"], x["lab"], bool(x["version"])) for x in b8] == [("ipynb", 2, True), ("line", 2, True)]
          and [bool(x["text"]) for x in b8] == [True, False], [(x["kind"], x["lab"], x["trouble"]) for x in b8])
    check("under a photo: the photo's row and the line's", [x["kind"] for x in rows(at(9))] == ["", "line"] and card(2, 2) == (2, 1, 8, 9), card(2, 2))

    say = run(burst, [fwd(A, at(10), "за друга: LAB1 КН-1-02 x=2 y=3"), fwd(TEACHER, at(10, 11), f"твій рядок {L1}")], admin)
    r = rows(at(10))[0]
    check("a foreign card: not counted, the reason in the teacher's words", not r["version"] and r["trouble"].startswith("У рядку картка КН-1-02 (Бойко Богдан)") and "не зараховано" in say, (r["trouble"], say))
    check("the teacher's own words are not read", rows(at(10, 11))[0]["kind"] == "")

    say = run(burst, [fwd(A, at(10, 12), "LAB1 КН-1-01 x=багато y=3"), fwd(A, at(10, 13), "LAB7 КН-1-01 x=1")], admin)
    odd = [rows(at(10, h))[0] for h in (12, 13)]
    check("a line nobody can read, a lab the site has not — a reason, not a crash", all(r["trouble"] and not r["version"] for r in odd)
          and "Не розберу" in odd[0]["trouble"] and card(1) == (3, 2, 1, 5), [r["trouble"] for r in odd])

    # forwarded before the words were read: the words alone, a photo's caption, one set aside
    old = {"key": "tg:102", "tg_id": 102, "name": "Богдан", "username": "", "mine": False, "by": "admin@nure.ua", "student": "b@nure.ua", "how": "tg", "kind": "", "version": "", "trouble": "", "skip": False}
    db.variants.update_many({"vid": "КН-1-02"}, {"$set": {"attempts": 0, "line": "", "verdict": {}, "checked_at": None, "line_at": None}})
    db.forwards.insert_many([old | {"msg": 1, "sent_at": at(11).replace(tzinfo=None), "got_at": at(12), "text": "LAB1 КН-1-02 x=2 y=3 LAB2 КН-1-02 x=2 y=3", "file": {}},
                             old | {"msg": 2, "sent_at": at(12).replace(tzinfo=None), "got_at": at(12), "text": "LAB1 КН-1-02 x=2 y=4", "file": {"name": "photo", "tg": "p"}, "why": "Не ноутбук"},
                             old | {"msg": 3, "sent_at": at(13).replace(tzinfo=None), "got_at": at(13), "text": "LAB1 КН-1-02 x=1 y=1", "file": {}, "skip": True}])
    for _ in (1, 2):
        run(intake_words.catch_up)
    data = c.get("/api/intake").json()
    check("caught up once: the first line on the words' own row, the others beside", [[(x["kind"], bool(x["text"])) for x in rows(at(d))] for d in (11, 12, 13)]
          == [[("line", True), ("line", False)], [("", True), ("line", False)], [("line", True)]], [[(x["kind"], x["text"]) for x in rows(at(d))] for d in (11, 12, 13)])
    check("…and counted with «Вхідні»; the one set aside is not", (card(1, 2), card(2, 2)) == ((2, 1, 11, 12), (1, 2, 11, 11)) and not rows(at(13))[0]["version"], (card(1, 2), card(2, 2)))
    files = [x["file"] for p in data["people"] for x in p["rows"] if x["file"] and x["file"]["kind"] == "line"]
    check("INTAKE: a line's row has no bytes to download", len(files) == 13 and not any(f["raw"] for f in files), len(files))
    check("the strips count notebooks only", [[x["n"] for x in s["cells"]] for s in data["strips"]] == [[2], [2]], data["strips"])
    log = list(db.messages.find({"kind": "forward"}))
    check("the message log: a message once, its words, no empty rows", all(m["text"] for m in log) and len({m["raw"]["forward"] for m in log}) == len(log) == 14, [m["text"] for m in log])
    fw = {r["email"]: r["fw"] for r in c.get("/api/table").json()["rows"]}["a@nure.ua"]
    check("/table: a line is not a file; one not counted is open", (fw["files"], fw["open"]) == (0, 3), fw)

mongo.drop_database(DB)
print(f"\n{sum(ok for _, ok in results)}/{len(results)} PASS")
sys.exit(not all(ok for _, ok in results))
