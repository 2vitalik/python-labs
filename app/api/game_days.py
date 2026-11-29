"""Every student's game as its page showed it at the end of each day (T425, Vitalik's word 2026-11-29): the site takes it
itself at midnight Kyiv time — a deadline «до 23:59» is that day's end, an extension is just another day — and keeps a page
only when it changed. Between two pages `history` holds every change with its moment and author (game_log.py).
By hand and to read them — game_days_io.py."""
import asyncio
import hashlib
import json
import logging
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

from pymongo.errors import DuplicateKeyError

import videos
from core.config import settings
from core.models.deadline import LabMark
from core.models.user import User
from grading import wood
from models.draft import Draft
from models.game import Game
from models.game_day import DayRun, GameDay
from pace import trail
from passport import passport

TZ = ZoneInfo(settings.tz)
LATE = timedelta(minutes=15)  # a round this long after midnight says so
CARD = ("title", "kind", "coin", "amount", "core", "status")  # of the catalog — what the wallet and the rows need, not the texts


async def page(game: Game, owner: User | None) -> dict:
    """The game page's state: the passport with the cards' names and prices of the day, the wallet in ☘️ and its pace by
    deadlines, the video rows, the AI requests, the student and the teacher's word on their deadlines (extensions)."""
    p = await passport(game)
    tasks = p.pop("tasks")
    p["cards"] = {s: {k: t.get(k) for k in CARD} for s, t in tasks.items()}
    p["coins"]["wood"] = {k: wood(v) for k, v in p["coins"].items()}
    p["videos"] = await videos.rows(game, owner, p["claims"], tasks)
    p["drafts"] = [d.api() for d in await Draft.find(Draft.game == game.id).sort("created_at").to_list()]
    if owner:
        p["coins"]["trail"] = await trail(game, owner)
        p["student"] = owner.person() | {"group": owner.group}
        p["marks"] = [m.model_dump(exclude={"id", "revision_id"}) for m in await LabMark.find(LabMark.user == owner.email).sort("lab").to_list()]
    return p


def digest(p: dict) -> str:
    return hashlib.sha1(json.dumps(p, sort_keys=True, default=str, ensure_ascii=False).encode()).hexdigest()


def ended(now: datetime | None = None) -> date:
    """The last day that is over, Kyiv time."""
    return ((now or datetime.now(timezone.utc)).astimezone(TZ) - timedelta(days=1)).date()


def end_of(day: date) -> datetime:
    return datetime.combine(day + timedelta(days=1), time(0), TZ)


async def take(day: date) -> DayRun | None:
    """Every student's game at the end of `day`, kept where it differs from the game's last page; None — taken already.
    A round cut short (a restart) goes on where it stopped: a game with its page of the day is skipped."""
    key = day.isoformat()
    if await DayRun.find_one(DayRun.day == key):
        return None
    started = datetime.now(timezone.utc)
    users = {u.email: u for u in await User.find_all().to_list()}
    games = await Game.find({"owner": {"$not": {"$regex": "@etalon$"}}}).to_list()  # an etalon is the catalog's sample
    changed = 0
    for g in games:
        if await GameDay.find_one(GameDay.game == g.id, GameDay.day == key):
            continue
        p = await page(g, users.get(g.owner))
        h = digest(p)
        last = await GameDay.find(GameDay.game == g.id).sort("-day").first_or_none()
        if last and last.hash == h:
            continue
        try:
            await GameDay(game=g.id, owner=g.owner, day=key, at=datetime.now(timezone.utc), hash=h, page=p).insert()
            changed += 1
        except DuplicateKeyError:  # another round of the same day got there first
            pass
    run = DayRun(day=key, at=started, games=len(games), changed=changed, late=started - end_of(day) > LATE)
    try:
        await run.insert()
    except DuplicateKeyError:
        return None
    return run


async def loop() -> None:
    """The API's clock (core.app jobs): the day that ended — at start, if it was missed, then at every midnight."""
    if settings.db_name.endswith("_smoke"):  # a smoke's app lives seconds; its rounds would only stir its scratch base
        return
    while True:
        try:
            if run := await take(ended()):
                logging.info("game days %s: %d of %d games changed%s", run.day, run.changed, run.games, " (late)" if run.late else "")
        except Exception:  # noqa: BLE001 — a bad night must not stop the next ones
            logging.exception("game days")
        now = datetime.now(timezone.utc)
        await asyncio.sleep((end_of(now.astimezone(TZ).date()) - now).total_seconds() + 5)
