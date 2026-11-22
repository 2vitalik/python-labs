"""Who sees the panel «У твоєму коді» and who adds a card from it in one click — CODE_CLAIMS (T401 §4)."""
from core.config import settings
from core.models.user import Status, User

from models.defense import Defense
from models.game import Game
from models.video import Video

MODES = ("off", "admin", "map", "defense", "all")
PASSED = ("passed", "cond")


async def defended(email: str, game: Game | None) -> bool:
    """A defense video with a link the teacher has not returned, or a defense passed — once the student was sent its result."""
    if game and any(v.versions and v.status != "returned" for v in await Video.find(
            Video.game == game.id, {"slot": {"$in": ["defense1", "defense2"]}}).to_list()):
        return True
    return await Defense.find(Defense.student == email, {"result": {"$in": list(PASSED)}, "sent_at": {"$ne": None}}).count() > 0


async def gate(user: User, owner: str, game: Game | None) -> dict:
    """`owner` — whose code: the game's owner, also when the teacher opens it. `why` — why not in one click: "" · map · defense."""
    mode = settings.code_claims if settings.code_claims in MODES else "off"
    teacher = user.status == Status.admin
    see = mode != "off" and (teacher or mode != "admin")
    quick = see and (teacher or mode == "all" or mode == "defense" and await defended(owner, game))
    why = "" if quick or not see else mode
    return {"mode": mode, "see": see, "quick": quick, "why": why}
