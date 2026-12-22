"""A view made and a view deleted for good, each in an order that survives a break: the unique slug is taken first, and what
an old view left under it is swept; the view itself goes last, so a delete cut short is simply asked again (T481)."""
from pymongo.errors import DuplicateKeyError

from core.fields import free_key, slugify
from core.models.history import record_delete, record_new
from core.models.view import View, ViewStep, ViewVersion
from core.views_seed import forget_seed

TRIES = 3


async def sweep(slug: str):
    await ViewVersion.find(ViewVersion.view == slug).delete()
    await ViewStep.find(ViewStep.view == slug).delete()


async def insert_free(fields: dict, actor: str) -> View:
    """Under the title in Latin; one taken, the site's own too, gets `-2`. Two made at once — the index says so, and another try."""
    for left in reversed(range(TRIES)):
        views = await View.find_all().to_list()
        slug = free_key(slugify(fields["title"]), {v.slug for v in views}, "vyd")
        try:
            return await View(slug=slug, **fields, order=max((x.order for x in views), default=-1) + 1, by=actor).insert()
        except DuplicateKeyError:
            if not left:
                raise


async def make_view(fields: dict, actor: str, note: str = "") -> View:
    """Version 1 is what it is now. Until it is written the view says `version: 0`, and core.views mends such a one at a read."""
    v = await insert_free(fields, actor)
    await sweep(v.slug)
    first = {"title": v.title, "emoji": v.emoji, "query": v.query, "name": "", "note": note, "star": False, "by": actor, "at": v.created_at}
    await ViewVersion.get_pymongo_collection().update_one({"view": v.slug, "n": 1}, {"$set": first}, upsert=True)
    await v.set({"version": 1})
    await record_new(v, actor)
    return v


async def drop_view(v: View, actor: str):
    """With its versions and everyone's steps on it; the site's own is not made again."""
    await sweep(v.slug)
    await forget_seed(v.slug)
    await record_delete(v, actor)
