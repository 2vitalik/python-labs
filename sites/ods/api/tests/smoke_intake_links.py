"""Smoke: links in forwarded messages (T455) — every Colab / Drive link of a message is a row, not the first one only; a link
in the caption of a photo or a PDF is read too; a Drive folder's link is a row that says why there is no notebook, not
nothing. Through the bot's real handler, Telegram replaced by a recorder, Google by a stub. Made-up data.
Run from sites/ods/api: DB_NAME=ods_t455_links_smoke SESSION_SECRET=x ~/.venvs/python-labs/bin/python tests/smoke_intake_links.py"""
import asyncio
import io
import os
import sys
from datetime import datetime, timezone
from itertools import count
from pathlib import Path

sys.path.insert(0, os.getcwd())
sys.path.insert(0, str(Path(__file__).parent))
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

import labs_pull  # noqa: E402
import main  # noqa: E402
from bot import intake as bot_intake  # noqa: E402
from bot.intake_take import FOLDER  # noqa: E402
from core.bot import notify  # noqa: E402
from core.config import settings  # noqa: E402
from core.models.user import User  # noqa: E402
from intake_read import NOT_NB  # noqa: E402

NB = fx.notebook([("code", "import numpy as np\nprint(np.pi)", [], 1)])
C1, C2 = "https://colab.research.google.com/drive/1AAAAAAAAAAAA", "https://colab.research.google.com/drive/1BBBBBBBBBBBB"
DRIVE = "https://drive.google.com/file/d/1DDDDDDDDDDDD/view?usp=sharing"
FOLDER_LINK = "https://drive.google.com/drive/folders/1CCCCCCCCCCCC"
pulled, seq = [], count(100)


class FakeBot:
    sent, downloads = [], []

    async def send_message(self, chat_id, text, **kw):
        self.sent.append((chat_id, text))

    async def set_message_reaction(self, *a, **kw):
        pass

    async def download(self, file_id):
        self.downloads.append(file_id)
        return io.BytesIO(b"")


async def pull(link):
    pulled.append(link)
    return NB


tg, labs_pull.pull = FakeBot(), pull
notify.bot = lambda: tg
TEACHER = TgUser(id=7, is_bot=False, first_name="Віталій")
ANNA = TgUser(id=101, is_bot=False, first_name="Анна", last_name="Антоненко")


def at(day, hour=10):
    return datetime(2026, 12, day, hour, tzinfo=timezone.utc)


def fwd(when, text=None, document=None, photo=None):
    media = document or photo
    return Message(message_id=next(seq), date=datetime.now(timezone.utc), chat=Chat(id=7, type="private"), from_user=TEACHER,
                   forward_origin=MessageOriginUser(date=when, sender_user=ANNA), text=None if media else text,
                   caption=text if media else None, document=document, photo=photo)


async def burst(msgs, admin):
    await asyncio.gather(*(bot_intake.forwarded(m, admin) for m in msgs))
    b = bot_intake.BURSTS.pop(TEACHER.id)
    b.timer.cancel()
    return await bot_intake.close(b.ids, b.again, b.other)


def rows(when):
    return list(db.forwards.find({"sent_at": when.replace(tzinfo=None)}).sort("_id"))


with TestClient(main.app) as c:
    run = c.portal.call
    for email, status, fields in (("admin@nure.ua", "admin", {"tg_chat_id": 7}),
                                  ("a@nure.ua", "student", {"group": "КН-1", "last_name": "Антоненко", "first_name": "Анна", "tg_chat_id": 101})):
        settings.fake_user_email = email
        c.get("/api/auth/dev-login")
        db.users.update_one({"email": email}, {"$set": {"status": status, **fields}})
    admin = run(User.find_one, User.email == "admin@nure.ua")

    check("labs_pull: a folder is told from a file and from a foreign link", labs_pull.wrong(FOLDER_LINK) == labs_pull.FOLDER
          and labs_pull.wrong(C1) == "" and labs_pull.wrong("https://example.com/x.ipynb") == labs_pull.NOT_GOOGLE
          and labs_pull.folder_id("https://drive.google.com/drive/u/0/folders/1CCCCCCCCCCCC") == "1CCCCCCCCCCCC")

    two = f"лаба 1 {C1}, а лаба 2 — {C2}. Можна здати третю пізніше? Тека: {FOLDER_LINK} і ще {C1}?usp=sharing https://youtu.be/xyz"
    photo = [PhotoSize(file_id="p1", file_unique_id="up1", width=90, height=90, file_size=900)]
    pdf = Document(file_id="d1", file_unique_id="ud1", file_name="звіт.pdf", file_size=1000)
    say = run(burst, [fwd(at(1), two), fwd(at(2), f"мій колаб {C2}", photo=photo), fwd(at(3), f"ось {DRIVE}", document=pdf),
                      fwd(at(4), f"усе в теці {FOLDER_LINK}")], admin)

    r1 = rows(at(1))
    check("every link of a message is a row — not the first one only; the same file twice is one row",
          [x["file"].get("link") for x in r1] == [C1, C2, FOLDER_LINK], [x["file"] for x in r1])
    check("…the words and 🙋 on the first row only, the notebooks read, the folder not fetched", r1[0]["text"] == two and r1[0]["asks"]
          and [x["text"] for x in r1[1:]] == ["", ""] and not any(x["asks"] for x in r1[1:]) and [x["kind"] for x in r1] == ["ipynb", "ipynb", ""]
          and pulled.count(C1) == 1 and pulled.count(C2) == 2 and FOLDER_LINK not in pulled, pulled)
    check("a folder's link: a row that says so, not a silent skip", (r1[2]["file"], r1[2]["why"]) == ({"name": "тека Drive", "link": FOLDER_LINK}, FOLDER), r1[2])
    r2, r3 = rows(at(2)), rows(at(3))
    check("a link in a photo's caption is read: the photo's row and the notebook's", len(r2) == 2 and r2[0]["file"]["uid"] == "up1"
          and r2[0]["why"] == NOT_NB and r2[0]["text"] == f"мій колаб {C2}" and r2[1]["file"]["link"] == C2 and r2[1]["kind"] == "ipynb", r2)
    check("…and in a PDF's caption, a Drive file link", len(r3) == 2 and r3[0]["file"]["name"] == "звіт.pdf" and r3[1]["file"]["link"] == DRIVE
          and r3[1]["kind"] == "ipynb" and not tg.downloads, (r3, tg.downloads))
    r4 = rows(at(4))
    check("a folder alone: one row with the words and the reason", len(r4) == 1 and r4[0]["text"].startswith("усе в теці")
          and r4[0]["why"] == FOLDER and r4[0]["file"]["link"] == FOLDER_LINK, r4)
    check("summary: messages, not rows; the folder with its reason", "📥 Записав повідомлень: 4" in say and "💬 повідомлень: 4" in say
          and f"📎 тека Drive · {FOLDER}" in say and "📎 photo · Не ноутбук" in say, say)
    check("the message log: a row each", db.messages.count_documents({"kind": "forward"}) == 8, db.messages.count_documents({"kind": "forward"}))

    say = run(burst, [fwd(at(1), two), fwd(at(2), f"мій колаб {C2}", photo=photo), fwd(at(4), f"усе в теці {FOLDER_LINK}")], admin)
    check("the same messages again: nothing new, nothing fetched again", db.forwards.count_documents({}) == 8 and "♻️ вже були: 3" in say
          and len(pulled) == 4, (db.forwards.count_documents({}), say, pulled))

    settings.fake_user_email = "admin@nure.ua"
    c.get("/api/auth/dev-login")
    talk = next(p for p in c.get("/api/intake").json()["people"] if p["key"] == "tg:101")
    folder = [x["file"] for x in talk["rows"] if x["file"] and x["file"]["link"] == FOLDER_LINK]
    check("«Вхідні»: the folder's rows show the link and the reason", len(folder) == 2 and all(f["why"] == FOLDER and f["name"] == "тека Drive" for f in folder), folder)

mongo.drop_database(DB)
ok = sum(r for _, r in results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
