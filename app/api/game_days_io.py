"""The days of the games by hand (T425, game_days.py), from app/api:
    uv run python game_days_io.py take               — the day that ended, if not taken yet (what the API does at midnight)
    uv run python game_days_io.py list <nick>        — the days the student's game changed
    uv run python game_days_io.py show <nick> <day>  — that day's page (the last one taken by then), JSON"""
import asyncio
import json
import sys
from datetime import timezone

from core.models.user import User
from db import init_db
from game_days import TZ, ended, take
from models.game import Game
from models.game_day import GameDay


async def main(args: list[str]) -> None:
    await init_db()
    if args == ["take"]:
        run = await take(ended())
        print(f"{run.day}: змінилось {run.changed} з {run.games} ігор" + (" · пізно" if run.late else "") if run else "цей день уже знято")
        return
    if len(args) in (2, 3) and args[0] in ("list", "show"):
        owner = await User.by_nick(args[1])
        game = owner and await Game.find_one(Game.owner == owner.email)
        if not game:
            sys.exit(f"нема гри: {args[1]}")
        if args[0] == "list":
            for d in await GameDay.find(GameDay.game == game.id).sort("day").to_list():
                w, n = d.page["coins"]["wood"], d.page
                print(f"{d.day} · {d.at.replace(tzinfo=timezone.utc).astimezone(TZ):%d.%m %H:%M} · заявлено {w['claimed']} ☘️, перевірено {w['accepted']} · "
                      f"план «{n['game'].get('defense') or '—'}» · частин {len(n['parts'])}, правил {len(n['rules'])}, карток {len(n['claims'])}")
            return
        d = await GameDay.find(GameDay.game == game.id, GameDay.day <= args[2]).sort("-day").first_or_none()
        print(json.dumps(d.page, ensure_ascii=False, indent=1, default=str) if d else "до цього дня знімків нема")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
