"""«Загубився» (T459): a student with no defense held and one of the reasons — never on the site; neither the bot, a GitHub
link nor a game; nothing done for DAYS days (a visit, a commit, a line in Telegram). Counted, never set by hand: the teacher
says otherwise in a column of their own."""
from datetime import UTC, datetime, timedelta

from core.models.history import when
from core.models.repo import Repo
from core.models.user import User

from models.game import Game

DAYS = 21


def reasons(u: User, game: bool, last: datetime | None, now: datetime) -> list[str]:
    why = ["не заходив на сайт"] if u.first_seen_at is None else []
    if u.tg_chat_id is None and not u.github and not game:
        why.append("нема бота, GitHub і гри")
    if not last or now - last > timedelta(days=DAYS):
        why.append(f"нічого нового понад {DAYS} день" if last else "жодної дії")  # the words of ods (T453): DAYS = 21
    return why


async def of(users: list[User], held: dict[str, bool], wrote: dict[str, datetime | None]) -> dict[str, dict | None]:
    """email → {why, last} or None. `held` — a defense is behind the student; `wrote` — their last line in Telegram."""
    emails = [u.email for u in users]
    games = set(await Game.get_pymongo_collection().distinct("owner", {"owner": {"$in": emails}}))
    found = await Repo.get_pymongo_collection().aggregate([{"$match": {"user": {"$in": emails}}},
                                                          {"$project": {"user": 1, "last": {"$max": "$commits.at"}}}])
    commits = {r["user"]: r["last"] async for r in found}
    now, out = datetime.now(UTC).replace(tzinfo=None), {}
    for u in users:
        last = max((at.replace(tzinfo=None) for at in (u.last_seen_at, commits.get(u.email), wrote.get(u.email)) if at), default=None)
        why = [] if held.get(u.email) else reasons(u, u.email in games, last, now)
        out[u.email] = {"why": why, "last": when(last)} if why else None
    return out
