"""Forwards in the message log (T432): a row of a talk is also a row of `messages`, the way a pasted chat is (T230) — a line of
the teacher's own chat with the student, at the time it was written — so «Активність» shows what the student sent and when.
Written again whenever the talk or its student changes; a student who links the bot later is found on reading (T150)."""
from beanie import PydanticObjectId
from beanie.operators import NotIn

from core.models.message import TgMessage
from models.forward import LINE, Forward, ForwardHead


def line(r: ForwardHead) -> dict:
    """The talk's chat is the student's Telegram id; a hidden account has none and is found by `about` alone."""
    name = "" if r.kind == LINE else r.file.get("name", "")
    return {"dir": "in", "chat_id": int(r.key[3:]) if r.key.startswith("tg:") else 0, "chat_type": "business", "from_id": r.tg_id,
            "username": r.username, "user": r.by if r.mine else r.student, "about": r.student,
            "text": "\n".join(x for x in (r.text, name and f"📎 {name}") if x), "content_type": "document" if name else "text",
            "file_id": r.file.get("tg", ""), "kind": "forward", "raw": {"forward": str(r.id), "author": r.name}, "at": r.sent_at}


async def mirror(rows: list[ForwardHead]) -> None:
    for r in rows:
        if r.key and (r.text or r.kind != LINE):  # "" — the teacher's line of nobody's talk; a line beside a file — its message has a row
            old = await TgMessage.find_one({"raw.forward": str(r.id)})
            await (old.set(line(r)) if old else TgMessage(**line(r)).insert())


async def catch_up() -> None:
    """Rows the log has not seen: taken before it existed, or in a burst a restart of the bot cut short."""
    seen = [PydanticObjectId(x) for x in await TgMessage.distinct("raw.forward", {"kind": "forward"})]
    await mirror(await Forward.find(Forward.key != "", NotIn(Forward.id, seen), {"$or": [{"kind": {"$ne": LINE}}, {"text": {"$ne": ""}}]}).project(ForwardHead).to_list())
