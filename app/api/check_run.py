"""The free checks of every student (T456) → the `checks` collection of a local base: one document per student, updated
only when a number changed. Run as bin/checks (the help is there)."""
import argparse
import asyncio
import json
import os
from collections import defaultdict
from datetime import UTC, datetime

OTHERS = ("at", "llm")  # not this run's: its date, the model's verdicts (session L of T453)
TARGETS = {"dev": "python_labs"}  # any other name — a local base as it is (a copy of the server's: python_labs_prod)


async def gather(nicks: list[str], disk: bool = False) -> list[dict]:
    from core.labs import due_for, effective
    from core.models.deadline import Deadline, LabMark
    from core.models.user import Status, User

    from check_code import git, log, size, span
    from check_risk import LIVE, V, match, risk, scanned
    from check_text import measure
    from models.defense import Defense
    from models.game import Claim, Game, Part
    from models.rule import Rule
    from models.scan import Scan
    from scan import judge_code

    users = [u for u in await User.find(User.status == Status.student).to_list() if not nicks or u.nick in nicks]
    games = {g.owner: g for g in await Game.find({"owner": {"$in": [u.email for u in users]}}).to_list()}
    by_game = defaultdict(lambda: defaultdict(list))
    for model, key in ((Part, "parts"), (Rule, "rules"), (Claim, "claims")):
        for x in await model.find({"game": {"$in": [g.id for g in games.values()]}}).to_list():
            by_game[x.game][key].append(x)
    scans = {s.user: s.api() for s in await Scan.find_all().to_list()}
    if disk:  # the latest `bin/repos scan --dry` on this laptop, not what the base was sent: rules only, no judge
        scans = {u.email: json.loads(f.read_text()) for u in users if (f := judge_code.REPOS.parent / "reviews" / u.nick / "scan.json").exists()}
    live = {d.student for d in await Defense.find({"kind": {"$in": list(LIVE)}, "started_at": {"$ne": None}}).to_list()}
    deadlines, now = await Deadline.find_all().to_list(), datetime.now(UTC)
    marks = {(m.user, m.lab): m for m in await LabMark.find_all().to_list()}
    out = []
    for u in users:
        dues = [effective(marks.get((u.email, d.lab)), due_for(deadlines, d.lab, u.group)) for d in deadlines]
        due = max((d for d in dues if d and d <= now), default=None)  # the latest deadline already past
        home, g = judge_code.clone(u.nick), games.get(u.email)
        code = {**(size(home) if home else {"lines": 0, "files": 0}), **span(log(home) if home else [], due), "clone": bool(home),
                "due": due.isoformat() if due else None}
        mine = by_game[g.id] if g else {}
        rep = measure(g, mine.get("parts", []), mine.get("rules", []), mine.get("claims", []))
        scan = scans.get(u.email, {})
        found, read = scan.get("findings", []), scan.get("head", {}).get("sha")
        stale = bool(home and read and git(home, "rev-parse", "HEAD").strip() != read)  # commits came after the scan: its numbers are old
        m = match(mine.get("claims", []), found)
        out.append({"user": u.email, "v": V, "test": bool(u.test), "rep": rep, "code": code, "scan": scanned(found) | {"stale": stale},
                    "match": m, "live": u.email in live,
                    "risk": {"why": risk(rep, code, m, u.email in live), "narrow": risk(rep, code, m, u.email in live, 0.5),
                             "wide": risk(rep, code, m, u.email in live, 2)}})
    return out


async def run(a):
    from core.config import settings
    from core.db import mongo

    from db import init_db

    await init_db()
    col, changed = mongo[settings.db_name].checks, 0
    await col.create_index("user", unique=True)
    docs = await gather(a.nicks, a.scans == "disk")
    for d in docs:
        was = await col.find_one({"user": d["user"]}, {"_id": 0, **dict.fromkeys(OTHERS, 0)})
        if was != d and not a.dry:  # $set: what others add to the document (the model's verdicts) stays
            await col.update_one({"user": d["user"]}, {"$set": d | {"at": datetime.now(UTC)}}, upsert=True)
        changed += was != d
    real = [d for d in docs if not d["test"]]
    print(f"{settings.db_name}: студентів {len(docs)} (тестових {len(docs) - len(real)}), змінено {changed}{' — сухо, нічого не записано' if a.dry else ''}")
    if stale := sum(d["scan"]["stale"] for d in real):
        print(f"⚠️ скан старіший за код у {stale} студентів: «Збіг» занижений, ризик-група за ним завелика — спершу bin/repos scan --dry")
    print(f"ризик-група серед справжніх: {sum(bool(d['risk']['why']) for d in real)}; вужча (пороги вдвічі суворіші) — "
          f"{sum(bool(d['risk']['narrow']) for d in real)}; ширша (вдвічі м'якші) — {sum(bool(d['risk']['wide']) for d in real)}")


def main():
    p = argparse.ArgumentParser(prog="bin/checks")
    p.add_argument("-t", "--target", default="dev")
    p.add_argument("what", choices=("run", "stats", "push"))
    p.add_argument("nicks", nargs="*")
    p.add_argument("--dry", action="store_true")
    p.add_argument("--scans", choices=("base", "disk"), default="base")
    p.add_argument("--to", default="prod")  # push: the site of .site/.env
    a = p.parse_args()
    if a.target == "prod":
        raise SystemExit("-t — лише локальна база: dev або назва копії (python_labs_prod); на сайт — push --to prod")
    os.environ["DB_NAME"] = TARGETS.get(a.target, a.target)  # before core.config is first imported
    import check_push
    import check_stats
    asyncio.run({"run": run, "stats": check_stats.stats, "push": check_push.push}[a.what](a))


if __name__ == "__main__":
    main()
