"""The lock on a game's insides (T407): entities, rules, windows, cards and their claims, the AI, the grade — all beyond the
game's head (base, title, description). While the site's `game_insides` is `admin`, a student has the head alone, as the
site was before; the teacher and the test students («Очима студента») have everything. `students` opens it to all."""
from fastapi import Depends, HTTPException

from core.config import settings
from core.deps import active_user
from core.models.user import Status, User
from core.routes import me

HEAD = ("title", "base_game", "base_custom", "icon", "description")  # what a student writes of the game while it is locked
SHUT = "Опис гри ще відкривається: поки що — основа, назва й текст."


def opened(user: User | None) -> bool:
    if not user or user.status == Status.pending:
        return False
    return user.status == Status.admin or user.test or settings.game_insides == "students"


def head_of(game) -> dict:
    """A game as a reader its insides are locked for gets it: whose it is and its head."""
    whole = game.api()
    return {k: whole[k] for k in ("id", "owner", "created_at", *HEAD)}


def reads(user: User | None) -> bool:
    """A base game's sample is anyone's to read, a guest's too, once the insides are open to students."""
    return settings.game_insides == "students" or opened(user)


me.EXTRAS.append(lambda user: {"insides": opened(user)})  # the pages read it off the user


async def insider(user: User = Depends(active_user)) -> User:
    """Who signed in, not the sandbox's made-up owner (my_game.author): that one is a test student by its looks."""
    if not opened(user):
        raise HTTPException(403, SHUT)
    return user
