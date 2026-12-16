from core import db
from models.base_game import BaseGame
from models.defense import Defense, Remark
from models.draft import Draft
from models.game import Claim, Game, Part
from models.game_day import DayRun, GameDay
from models.ludo_game import LudoGame
from models.queue import QueueDay, QueueTurn
from models.ref import Ref
from models.rule import Rule
from models.scan import Scan
from models.task import Task
from models.video import Video

MODELS = [BaseGame, Task, Game, Part, Claim, Rule, Ref, LudoGame, Draft, Video, Defense, Remark, Scan, GameDay, DayRun,
          QueueDay, QueueTurn]  # the site's own, next to the platform's


async def init_db():
    await db.init_db(MODELS)
