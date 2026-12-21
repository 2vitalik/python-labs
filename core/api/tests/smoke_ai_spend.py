"""Smoke: what the model costs the site (T475) — a call that answered and one that failed are rows of `ai_calls`; the month
counts this month's rows only and a site's own source with them; the ceiling's steps 50/80/100 % alert once each; no key —
no model; the day, the month and the semester start on the site's clock. The model is a fake. Run from a site's api folder:
DB_NAME=<db>_smoke ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_ai_spend.py"""
import asyncio
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.getcwd())
from pymongo import MongoClient  # noqa: E402

DB = os.environ["DB_NAME"]
assert DB.endswith("_smoke"), "refuse to run on a non-smoke DB"
mongo = MongoClient()
mongo.drop_database(DB)

from core import ai_call, ai_client, ai_cost, ai_spend  # noqa: E402
from core.config import settings  # noqa: E402
from core.models.ai_call import AiCall  # noqa: E402
from db import init_db  # noqa: E402

settings.anthropic_api_key, settings.tg_bot_token, settings.ai_budget_usd = "k", "", 30
CENT = {"model": "claude-sonnet-5-5", "input_tokens": 5000}  # $2 a million in: a cent — the one that answered, not the one asked
real, asked, results = ai_client.ask, [], []


async def fake(model, system, user, schema=None, effort=""):
    asked.append((model, user, schema, effort))
    if user == "fail":
        raise ai_client.AskError("Модель відмовилась", CENT, "відмова")
    await asyncio.sleep(0.1)
    return {"ok": True}, CENT


ai_client.ask = fake


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def alerts():
    return [e["text"] for e in mongo[DB].events.find({"kind": "ai"})]


async def spent():
    return round(await ai_spend.spent(), 6)


async def run():
    await init_db()
    answer, call, month = await ai_call.ask("view", "t@nure.ua", "claude-haiku-5-5", "sys", "msg", {"type": "object"}, "low", "лише друга група")
    row = mongo[DB].ai_calls.find_one({"_id": call.id})
    check("an answer: its row — who, the model that answered, usage, the price by it, seconds, the request",
          answer == {"ok": True} and (row["kind"], row["by"], row["model"], row["usage"], row["error"], row["text"])
          == ("view", "t@nure.ua", "claude-sonnet-5-5", CENT, "", "лише друга група")
          and row["cost"] == ai_cost.of(CENT, "claude-haiku-5-5") == 0.01 and row["seconds"] >= 0.1 and month == 0.01, row)
    check("…the model got the schema and the effort", asked[-1] == ("claude-haiku-5-5", "msg", {"type": "object"}, "low"), asked[-1])
    answer, call, month = await ai_call.ask("remark", "model@agent", "claude-haiku-5-5", "sys", "fail")
    row = mongo[DB].ai_calls.find_one({"_id": call.id})
    check("a failure: its row with the person's line and the cause, the usage paid for and its price",
          answer is None and (row["error"], row["reason"], row["usage"], row["cost"]) == ("Модель відмовилась", "відмова", CENT, 0.01)
          and round(month, 6) == 0.02, row)
    check("the alert's tail: the price and the month's sum", ai_spend.month_line(0.007, 0.5) == "💵 $0.007 · за місяць $0.50 з $30")

    await AiCall(kind="view", cost=5, at=ai_spend.since("month") - timedelta(seconds=1)).insert()
    await AiCall(kind="view", cost=0.5, at=ai_spend.since("month")).insert()
    check("the month: from its first second on, the month before is not counted", await spent() == 0.52, await spent())

    async def site():
        return 0.25
    ai_spend.SOURCES.append(site)
    check("a site's own source is counted with the calls", await spent() == 0.77, await spent())
    ai_spend.SOURCES.remove(site)

    await AiCall.find_all().delete()
    settings.ai_budget_usd = 0.045  # a cent a call: 50 % — on the 3rd, 80 % — on the 4th, 100 % — on the 5th
    seen = []
    for _ in range(6):
        await ai_call.ask("view", "t@nure.ua", "claude-sonnet-5-5", "sys", "msg")
        seen.append(len(alerts()))
    got = alerts()
    check("the ceiling's steps: an alert each, at the call that stepped over it, never again", seen == [0, 0, 1, 2, 3, 3], seen)
    check("…50, 80, 100 %; at 100 % — no more requests", [p for p in (50, 80, 100) for t in got if f"витрачено {p} %" in t] == [50, 80, 100]
          and ["не приймаються" in t for t in got] == [False, False, True], got)
    check("…and the ceiling is reached", ai_spend.over(await spent()) and not ai_spend.over(0.044))
    check("one call over two steps — both", ai_spend.crossed(0.03, 0.05) == [80, 100])
    settings.ai_budget_usd = 0
    check("no ceiling set — no steps", ai_spend.crossed(0, 1) == [])

    ai_client.ask, settings.anthropic_api_key = real, ""
    try:
        await ai_client.ask("claude-haiku-5-5", "sys", "msg")
        failed = None
    except ai_client.AskError as e:
        failed = e
    check("no key: not ready, ask() fails with a line, nothing paid", not ai_client.ready() and failed and failed.message == ai_client.DOWN
          and failed.usage == {}, failed and failed.reason)
    answer, call, _ = await ai_call.ask("view", "t@nure.ua", "claude-haiku-5-5", "sys", "msg")
    check("…through ai_call: a row with the line, free", answer is None and call.error == ai_client.DOWN and call.cost == 0 and call.id)

    tz, since = ai_spend.TZ, ai_spend.since

    def at(*a):
        return datetime(*a, tzinfo=tz)
    utc = at(2026, 12, 1, 0, 30).astimezone(timezone.utc)
    check("the day and the month by the site's clock, not by UTC", since("day", utc) == since("month", utc) == at(2026, 12, 1)
          and since("month", at(2026, 11, 30, 23, 59)) == at(2026, 11, 1))
    check("the semester: January is autumn's, February starts spring, August is still spring",
          (since("semester", at(2027, 1, 31, 23, 59)), since("semester", at(2027, 2, 1)), since("semester", at(2026, 8, 31, 23, 59)),
           since("semester", at(2026, 9, 1))) == (at(2026, 9, 1), at(2027, 2, 1), at(2026, 2, 1), at(2026, 9, 1)))

asyncio.run(run())
ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
