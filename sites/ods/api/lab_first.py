"""`line_at` of the cards checked before it was kept (T483), out of history: the first line since the card last started afresh.
Runs at the API's start (main.py); once every card has it, it is one empty query."""
from datetime import datetime

from core.models.history import Change
from models.lab import LabVariant


async def first(v: LabVariant) -> datetime | None:
    found = None
    log = Change.find(Change.coll == LabVariant.Settings.name, Change.doc_id == v.id, {"changes.checked_at": {"$exists": True}})
    for c in await log.sort("at").to_list():
        at = c.changes["checked_at"]["new"]
        found = min(found or at, at) if at else None  # None — the card was freed: what came before is not this holder's
    return found


async def fill() -> None:
    for v in await LabVariant.find({"checked_at": {"$ne": None}, "line_at": None}).to_list():
        at = min(await first(v) or v.checked_at, v.checked_at)
        await LabVariant.find_one(LabVariant.id == v.id).update({"$set": {"line_at": at}})
