"""Smoke: /due from the student's chat (Chat Automation), the forum and the bot's chat (T235); the dates it takes; the line the student
reads from the teacher's account (T245); /due a — the async defense (T512); Telegram replaced by a recorder. Run from a site's api folder:
DB_NAME=<db>_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_due.py"""
import asyncio
import os
import sys
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

sys.path.insert(0, os.getcwd())
from aiogram.exceptions import TelegramAPIError  # noqa: E402
from aiogram.methods import SendMessage  # noqa: E402
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
MongoClient().drop_database(DB)

from core.bot import due, notify  # noqa: E402
from core.config import settings  # noqa: E402
from core.lab_marks import TZ, parse_due  # noqa: E402
from core.models.deadline import Deadline, LabMark  # noqa: E402
from core.models.user import Status, User  # noqa: E402
from db import init_db  # noqa: E402

settings.tg_bot_token, settings.labs = "fake", 5
sent, deleted, reacted, results = [], [], [], []


class FakeBot:
    async def send_message(self, chat_id, text, message_thread_id=None, business_connection_id=None):
        if business_connection_id == "bad":  # the student has not written for a day, or «Reply to messages» is off
            raise TelegramAPIError(SendMessage(chat_id=chat_id, text=text), "Forbidden: not enough rights")
        sent.append((chat_id, text, business_connection_id))

    async def set_message_reaction(self, chat_id, message_id, reaction):
        reacted.append((chat_id, message_id, reaction[0].emoji))

    async def get_business_connection(self, business_connection_id):
        return SimpleNamespace(rights=SimpleNamespace(can_reply=True, can_read_messages=True, can_delete_sent_messages=False, can_delete_all_messages=False))

    async def delete_business_messages(self, business_connection_id, message_ids):
        deleted.append((business_connection_id, message_ids))


notify.bot = lambda: FakeBot()


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def fake(chat_id=42, user_id=7, chat_type="private", conn=None, reply=None, ephemeral=None):
    answers = []

    async def answer(t, **kw):
        answers.append((t, kw))
    m = SimpleNamespace(chat=SimpleNamespace(id=chat_id, type=chat_type), from_user=SimpleNamespace(id=user_id, username="vitalik"),
                        business_connection_id=conn, message_id=5, reply_to_message=reply, answer=answer, ephemeral_message_id=ephemeral)
    return m, answers


cmd = lambda args: SimpleNamespace(command="due", args=args)  # noqa: E731
alert = lambda: [m for m in sent if m[0] == 7][-1][1]  # noqa: E731 — the admin's chat is 7, the student's 42
student = lambda: [m for m in sent if m[0] == 42]  # noqa: E731
utc = lambda *a: datetime(*a, tzinfo=timezone.utc)  # noqa: E731

today = datetime(2026, 10, 25, tzinfo=TZ)
check("5.11 → 2026-11-05 23:59 Kyiv = 21:59Z", parse_due("5.11", today) == utc(2026, 11, 5, 21, 59), parse_due("5.11", today))
check("05.11.26 · 5.11.2026 · 2026-11-05 → the same", parse_due("05.11.26", today) == parse_due("5.11.2026", today) == parse_due("2026-11-05", today) == utc(2026, 11, 5, 21, 59))
check("2026-11-05 18:35 keeps its time → 16:35Z", parse_due("2026-11-05 18:35", today) == utc(2026, 11, 5, 16, 35), parse_due("2026-11-05 18:35", today))
check("summer: 5.6 → 20:59Z", parse_due("5.6", today) == utc(2026, 6, 5, 20, 59))
check("not a date → None", parse_due("?", today) is None and parse_due("вчора", today) is None and parse_due("32.13", today) is None)


async def run():
    await init_db()
    await User(email="vasya@nure.ua", status=Status.student, last_name="Пупкін", first_name="Василь", group="ПЗПІ-25-1", tg_chat_id=42,
               tg_username="vasya_tg", github="https://github.com/v/g").insert()
    admin = await User(email="v@nure.ua", status=Status.admin, tg_chat_id=7).insert()
    await Deadline(lab=1, at=datetime(2026, 10, 20, 20, 59)).insert()

    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 5.11 хворів"), admin)
    mark = await LabMark.find_one(LabMark.user == "vasya@nure.ua")
    check("/due 1 5.11 хворів in the student's chat: until 5.11 21:59Z, reason, 🙋 asked, by the teacher",
          mark and mark.until == datetime(2026, 11, 5, 21, 59) and mark.reason == "хворів" and mark.asked and mark.by == "v@nure.ua", mark)
    check("command taken out of the chat, alert 📅 with ⏳, 💬 and 🙋, the card link",
          deleted == [("c1", [5])] and alert().startswith("📅 Лаба 1 · ") and "⏳ до 5.11 23:59" in alert() and "💬 хворів" in alert()
          and "🙋 просив подовжити" in alert() and "/students/vasya/edit" in alert(), alert())
    check("the teacher's line in the student's chat via the business connection: the bot named first, the lab, the day",
          student() == [(42, "🤖 <i>Бот записав:</i>\n1️⃣ дедлайн подовжено:  <b>5.11</b>  23:59  (четвер)", "c1")], student())

    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 ?"), admin)
    mark = await LabMark.find_one(LabMark.user == "vasya@nure.ua")
    check("/due 1 ? → open, no date, the reason kept", mark.open and mark.until is None and mark.reason == "хворів" and "дата поки невідома" in alert(), alert())
    check("…and the student hears «дату узгодимо окремо»", len(student()) == 2 and "1️⃣ дедлайн подовжено, дату узгодимо окремо" in student()[-1][1], student())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 ?"), admin)
    check("the same again → «без змін», the command still taken out, nothing more to the student", alert().startswith("☝️ Без змін") and len(deleted) == 3 and len(student()) == 2, alert())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 7.11"), admin)
    mark = await LabMark.find_one(LabMark.user == "vasya@nure.ua")
    check("/due 1 7.11 without words → the date closes «?», the reason kept",
          mark.until == datetime(2026, 11, 7, 21, 59) and not mark.open and mark.reason == "хворів" and "⏳ до 7.11 23:59" in alert(), (mark, alert()))
    check("…the student hears the day", "1️⃣ дедлайн подовжено:  <b>7.11</b>  23:59  (субота)" in student()[-1][1], student())
    soon = datetime.now(TZ) + timedelta(days=7)  # «ще є час» needs the extension still ahead
    mark.until = parse_due(f"{soon:%d.%m.%Y}")
    await mark.save()
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1"), admin)
    check("/due 1 → the line carries 🙋 and 💬", f"⏱ ще є час · Лаба 1 · до {soon:%-d.%m} 23:59 · 🙋 просив · 💬 хворів" in alert(), alert())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 -"), admin)
    mark = await LabMark.find_one(LabMark.user == "vasya@nure.ua")
    check("/due 1 - → extension gone, 🙋 stays", not mark.open and mark.until is None and mark.asked and "✖️ подовження знято" in alert(), alert())
    check("…the student hears the base deadline is back", "1️⃣ подовження знято, дедлайн знову:  <b>20.10</b>  23:59  (вівторок)" in student()[-1][1] and len(student()) == 4, student())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 ! хоче на тиждень"), admin)
    mark = await LabMark.find_one(LabMark.user == "vasya@nure.ua")
    check("/due 1 ! хоче на тиждень → asked_for, no extension, alert 🙋 · words",
          mark.asked_for == "хоче на тиждень" and mark.until is None and not mark.open and "🙋 просив подовжити · хоче на тиждень" in alert(), (mark, alert()))
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 !"), admin)
    check("/due 1 ! again → «без змін»", alert().startswith("☝️ Без змін"), alert())
    check("! says nothing to the student", len(student()) == 4)
    m, _ = fake(conn="bad")
    await due.due(m, cmd("2 5.11"), admin)
    mark = await LabMark.find_one(LabMark.lab == 2)
    check("Telegram refuses the student's line → the mark stands, the alert warns and says why",
          mark and mark.until == datetime(2026, 11, 5, 21, 59) and "⚠️ Студентові не написав: Forbidden" in alert() and "Reply to messages" in alert(), alert())

    m, _ = fake(conn="c1")
    await due.due(m, cmd(""), admin)
    check("/due → the student's labs as an alert: 🔍 for lab 1, — for lab 5",
          alert().startswith("📅 ") and "🔍 не перевірено · Лаба 1 · до 20.10 23:59" in alert() and "— дедлайн не заданий · Лаба 5" in alert(), alert())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1"), admin)
    check("/due 1 → one lab, 🙋 with their words", "Лаба 1" in alert() and "Лаба 2" not in alert() and "🙋 просив хоче на тиждень" in alert(), alert())
    m, _ = fake(conn="c1")
    await due.due(m, cmd("9 5.11"), admin)
    check("/due 9 → hint", alert() == due.HINT)
    m, _ = fake(conn="c1")
    await due.due(m, cmd("1 вчора"), admin)
    check("not a date → hint", alert() == due.HINT)
    check("hint is HTML-safe", "<" not in due.HINT and "&lt;лаба | a&gt;" in due.HINT)

    reply = SimpleNamespace(from_user=SimpleNamespace(id=42), forum_topic_created=None)
    m, answers = fake(chat_id=-100, chat_type="supergroup", reply=reply, ephemeral=9)
    await due.due(m, cmd("2 2026-11-20 поїздка"), admin)
    mark = await LabMark.find_one(LabMark.lab == 2)
    check("forum, ephemeral reply: lab 2 until 20.11, ephemeral ✔️ to the teacher",
          mark.until == datetime(2026, 11, 20, 21, 59) and answers[0][0] == "✔️ Записав" and answers[0][1]["ephemeral_message_parameters"].receiver_user_id == 7, (mark, answers))

    m, answers = fake(chat_id=7)
    await due.due(m, cmd("vasya 3 1.12"), admin)
    mark = await LabMark.find_one(LabMark.lab == 3)
    check("bot's chat with a nick: lab 3, ✍ reaction, no text", mark.until == datetime(2026, 12, 1, 21, 59) and reacted[-1] == (7, 5, "✍") and not answers, (mark, answers))
    m, answers = fake(chat_id=7)
    await due.due(m, cmd("nobody 1 1.12"), admin)
    check("unknown nick → the hint as the answer", answers[0][0] == due.HINT, answers)
    mark.until = parse_due(f"{soon:%d.%m.%Y}")  # still ahead whatever the day the smoke runs on
    await mark.save()
    m, answers = fake(chat_id=7)
    await due.due(m, cmd("vasya"), admin)
    check("bot's chat: /due nick → the labs answered", answers[0][0].startswith("📅 ") and f"⏱ ще є час · Лаба 3 · до {soon:%-d.%m} 23:59" in answers[0][0], answers)
    check("history: a row per change", await LabMark.find_all().count() == 3)

    # `a` in place of the lab's number — the async defense (T512)
    async def say(args):
        m, _ = fake(conn="c1")
        await due.due(m, cmd(args), admin)
        return await LabMark.find_one(LabMark.user == "vasya@nure.ua", LabMark.lab == 0)

    lab1 = lambda: LabMark.find_one(LabMark.user == "vasya@nure.ua", LabMark.lab == 1)  # noqa: E731
    rows = lambda: alert().split("\n")[1:]  # noqa: E731 — under the student's name
    told = lambda what: f"🤖 <i>Бот записав:</i>\n🔵 асинхронний захист — {what}"  # noqa: E731

    await say("")
    check("no word on the defense yet → /due has the labs only", len(rows()) == 5 and "захист" not in alert(), alert())
    before, taken, heard = await lab1(), len(deleted), len(student())
    mark = await say("a 30.12 хворів")
    check("/due a 30.12 хворів → the mark of lab 0: until 30.12 21:59Z, reason, 🙋 asked, by the teacher",
          mark and mark.until == datetime(2026, 12, 30, 21, 59) and mark.reason == "хворів" and mark.asked and mark.by == "v@nure.ua", mark)
    check("…lab 1 of the same student is untouched", await lab1() == before, (before, await lab1()))
    check("…the alert names the async defense, with ⏳, 💬 and 🙋", alert().startswith("📅 Асинхронний захист · ") and "⏳ до 30.12 23:59" in alert()
          and "💬 хворів" in alert() and "🙋 просив подовжити" in alert(), alert())
    check("…the student hears the day, the command taken out of the chat", deleted[taken:] == [("c1", [5])]
          and student()[heard:] == [(42, told("дедлайн подовжено:  <b>30.12</b>  23:59  (середа)"), "c1")], (deleted[taken:], student()[heard:]))
    await say("a")
    check("/due a → the defense alone, 🙋 and 💬 along", rows() == ["🔵 Асинхронний захист · ⏳ подовжено до 30.12 23:59 · 🙋 просив · 💬 хворів"], alert())
    await say("")
    check("/due → the labs, the defense the last", len(rows()) == 6 and all("Лаба" in r for r in rows()[:5]) and rows()[5].startswith("🔵 Асинхронний захист · "), alert())

    mark = await say("\u0430 ?")  # the Cyrillic «а»
    check("/due а ? (Cyrillic) → open, no date, the reason kept", mark.open and mark.until is None and mark.reason == "хворів", mark)
    check("…the student hears «дату узгодимо окремо»", student()[-1][1] == told("дедлайн подовжено, дату узгодимо окремо"), student()[-1])
    await say("a")
    check("…/due a → the date unknown", "⏳ подовжено, дата невідома" in rows()[0], alert())
    mark = await say("D -")
    check("/due D - → extension gone, 🙋 stays", not mark.open and mark.until is None and mark.asked, mark)
    check("…the student hears it is gone, no base deadline named", student()[-1][1] == told("подовження знято"), student()[-1])
    await say("a")
    check("…/due a → no extension, 🙋", rows() == ["🔵 Асинхронний захист · подовження нема · 🙋 просив"], alert())
    heard = len(student())
    mark = await say("з ! до 5.01")
    check("/due з ! до 5.01 → asked_for, no extension, nothing to the student",
          mark.asked_for == "до 5.01" and mark.until is None and not mark.open and len(student()) == heard, (mark, student()[heard:]))
    await say("a")
    check("…/due a → 🙋 with their words", rows() == ["🔵 Асинхронний захист · подовження нема · 🙋 просив до 5.01"], alert())
    await say("a 30.12")
    heard = len(student())
    await say("a 30.12")
    check("/due a 30.12 twice → «без змін» names the defense, nothing more to the student",
          alert().startswith("☝️ Без змін · ") and alert().endswith(" · Асинхронний захист") and len(student()) == heard, alert())
    for args in ("0 30.12", "x 30.12"):
        await notify.send("due", "—")  # so that the hint is this command's own
        await say(args)
        check(f"/due {args} → hint, no mark made", alert() == due.HINT and await LabMark.find_all().count() == 4, alert())


asyncio.run(run())
print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
