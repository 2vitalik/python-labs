"""The site's own bricks (T474): the core has none, a site appends its own to SEEDS in its table_bricks.py.
The teacher edits and archives them like any other; nothing is ever deleted, so none comes back twice."""
from pymongo.errors import DuplicateKeyError

from core.models.view import ViewBrick

SEEDS: list[dict] = []  # {slug, title, about, section, kind, part} — trusted: not run through the form's checks


async def ensure_bricks():
    """The missing ones made, first in order: a brick that is there, archived too, stays as the teacher left it."""
    have = set(await ViewBrick.get_pymongo_collection().distinct("slug"))
    for i, s in enumerate(SEEDS):
        if s["slug"] in have:
            continue
        try:
            await ViewBrick(**s, by="", order=-100 + i).insert()
        except DuplicateKeyError:  # a parallel request made it first
            continue
