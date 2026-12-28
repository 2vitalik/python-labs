"""Smoke: /min60 from the student's chat, the forum and the bot's chat (T527): the cell of the `goal` field and its stamp, the line the
student reads, the teacher's preview; Telegram replaced by a recorder. Run from a site's api folder:
DB_NAME=<db>_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_min60.py"""
import asyncio
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.getcwd())
from aiogram.exceptions import TelegramAPIError  # noqa: E402
from aiogram.methods import SendMessage  # noqa: E402
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)

from core.bot import min60, notify, run as bot_run  # noqa: E402
from core.config import settings  # noqa: E402
from core.models.field import Field, FieldValue, Option  # noqa: E402
from core.models.user import Status, User  # noqa: E402
from db import init_db  # noqa: E402

settings.tg_bot_token = "fake"
sent, deleted, results = [], [], []


class FakeBot:
    async def send_message(self, chat_id, text, message_thread_id=None, business_connection_id=None):
        if business_connection_id == "bad":
            raise TelegramAPIError(SendMessage(chat_id=chat_id, text=text), "Forbidden: not enough rights")
        sent.append((chat_id, text, business_connection_id))

    async def delete_business_messages(self, business_connection_id, message_ids):
        deleted.append((business_connection_id, message_ids))


notify.bot = lambda: FakeBot()
alerts = lambda: [t for chat, t, _ in sent if chat == 7]  # noqa: E731 — the admin's chat is 7, the student's 42
student = lambda: [(t, conn) for chat, t, conn in sent if chat == 42]  # noqa: E731
cell = lambda: FieldValue.find_one(FieldValue.user == "vasya@nure.ua", FieldValue.field == "goal")  # noqa: E731
text = lambda line: f"🤖 <i>Бот записав:</i>\n🎯 {line}\n☝️ передумаєш — напиши)"  # noqa: E731


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


async def say(args, conn=None, chat_id=42, chat_type="private", reply=None):
    answers = []

    async def answer(t, **kw):
        answers.append((t, kw))
    m = SimpleNamespace(chat=SimpleNamespace(id=chat_id, type=chat_type), from_user=SimpleNamespace(id=7), business_connection_id=conn,
                        message_id=5, reply_to_message=reply, answer=answer, ephemeral_message_id=None)
    await min60.min60(m, SimpleNamespace(command="min60", args=args), await User.by_nick("v"))
    return answers


async def run():
    await init_db()
    await User(email="vasya@nure.ua", status=Status.student, last_name="Пупкін", first_name="Василь", group="ПЗПІ-25-1", tg_chat_id=42).insert()
    await User(email="v@nure.ua", status=Status.admin, tg_chat_id=7).insert()

    await say(None, "c1")
    check("no field → the teacher is told to make it, nothing written or said", "Нема поля <code>goal</code>" in alerts()[-1]
          and not await cell() and not student() and not deleted, sent)
    await Field(key="goal", title="Ціль", type="select", options=[Option(id="min", text="мінімум 60")]).insert()
    await say("+", "c1")
    check("no option → the same, with its id", "<code>plus</code>" in alerts()[-1] and not await cell() and not student(), alerts())
    await Field.find_one(Field.key == "goal").update({"$push": {"options": {"id": "plus", "text": "60+"}}})

    await say(None, "c1")
    c = await cell()
    check("/min60 → min, by the teacher", c and (c.value, c.by, c.lab) == ("min", "v@nure.ua", 0), c)
    check("…the student reads it, the command is gone", student() == [(text("бажана оцінка — мінімальний бал, 60"), "c1")] and deleted == [("c1", [5])], student())
    check("…the alert", alerts()[-1].startswith("🟨 Мінімум 60 · ") and "Пупкін Василь" in alerts()[-1], alerts())
    await say("", "c1")
    check("again → «без змін», the student hears nothing, the command is gone", alerts()[-1].startswith("☝️ Без змін · ") and len(student()) == 1 and len(deleted) == 2)
    await say("+", "c1")
    check("+ → plus, the texts", (await cell()).value == "plus" and alerts()[-1].startswith("🟪 60+ · ")
          and student()[-1][0] == text("бажана оцінка — вища за мінімальну, 60+"), student())
    await say("-", "c1")
    check("- → no cell, the texts", not await cell() and alerts()[-1].startswith("▫️ позначку знято · ")
          and student()[-1][0] == text("позначку про бажану оцінку знято"), student())
    await say("65", "c1")
    check("anything else → the hint, nothing written", alerts()[-1] == min60.HINT and not await cell() and len(student()) == 3)
    await say("", "bad")
    check("Telegram refuses → the mark stands, the alert warns", (await cell()).value == "min" and "⚠️ Студентові не написав" in alerts()[-1], alerts())

    n = len(sent)
    [(t, _)] = await say("vasya +", chat_id=7)
    check("the bot's chat, by nick → plus, the preview, nobody written to", (await cell()).value == "plus" and len(sent) == n and t.startswith("🟪 60+ · ")
          and t.endswith("\n\n👀 У чаті зі студентом він побачив би:\n" + text("бажана оцінка — вища за мінімальну, 60+")), t)
    [(t, kw)] = await say("-", chat_id=-100, chat_type="supergroup", reply=SimpleNamespace(from_user=SimpleNamespace(id=42), forum_topic_created=None))
    check("the forum, by reply → cleared, only the teacher sees", not await cell() and len(sent) == n and kw["ephemeral_message_parameters"].receiver_user_id == 7, t)
    [(t, _)] = await say("nobody", chat_id=7)
    check("unknown nick → the hint", t == min60.HINT, t)
    check("the dispatcher has the router", min60.router in bot_run.build().sub_routers)


asyncio.run(run())
MongoClient().drop_database(DB)
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
