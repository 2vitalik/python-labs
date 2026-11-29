from datetime import datetime
from typing import Annotated

from beanie import Document, Indexed, PydanticObjectId
from pymongo import IndexModel


class GameDay(Document):
    """A student's game as its page showed it when a day ended, Kyiv time (T425, game_days.py): the site writes it itself
    at midnight, only when something differs from the game's last one — a day without one is the same as the day before."""
    game: PydanticObjectId
    owner: str  # the student's email
    day: str  # YYYY-MM-DD, Kyiv: the day whose end this is — a deadline «до 23:59» of that day
    at: datetime  # when it was taken
    hash: str  # of `page`: what tells a change
    page: dict  # game_days.page(): the game, parts, rules, cards with the teacher's word, videos, AI requests, wallet, pace, extensions

    class Settings:
        name = "game_days"
        indexes = [IndexModel([("game", 1), ("day", 1)], unique=True), IndexModel([("owner", 1), ("day", 1)])]


class DayRun(Document):
    """One midnight's round over every game: the day was looked at — what has no GameDay of it did not change."""
    day: Annotated[str, Indexed(unique=True)]
    at: datetime
    games: int
    changed: int
    late: bool = False  # well after midnight (the site was down): its pages hold what was there at `at`

    class Settings:
        name = "game_day_runs"
