"""One forward → `forwards` documents (T368 §2.2): who wrote it and when, the words, the file — a notebook fetched from
Telegram, then read (intake_read.py); and a row more for every Colab / Drive link in the words or the caption (T455) — a Drive
folder's row says why there is no notebook — and for every answer line that no notebook of the message carries (T483). The
same message twice is stored once."""
import re

from aiogram.types import Message

import intake_match
import intake_read
import intake_words
import labs_pull
from core.bot import notify
from core.models.user import User
from lab_store import TOO_BIG
from models.forward import Forward
from models.lab_file import MAX_BYTES

ASKS = ("подовж", "продовж", "відстроч", "не встиг", "не встигаю", "запізн", "пізніше", "ще час", "більше часу", "перенес",
        "хворі", "лікарн", "дедлайн", "можна здати")
URL = re.compile(r"https?://\S+")


def asks(text: str) -> bool:
    return any(w in text.lower() for w in ASKS)


def media(message: Message) -> dict:
    """{name, size, uid, tg} of whatever file the message carries; a photo is named by its type."""
    m = message.document or message.video or message.audio or message.voice or message.animation or (message.photo or [None])[-1]
    return {"name": getattr(m, "file_name", None) or message.content_type, "size": m.file_size or 0, "uid": m.file_unique_id,
            "tg": m.file_id} if m else {}


FOLDER = "Тека Google Drive, не файл: відкрий теку й перешли сам ноутбук"


def links(text: str) -> list[str]:
    """The Google links in the words, each file or folder once, in their order; a sentence's stop is not the link's."""
    seen, out = set(), []
    for u in (u.rstrip(".,;:!?)»\"'") for u in URL.findall(text)):
        if (k := labs_pull.drive_id(u) or labs_pull.folder_id(u)) and k not in seen:
            seen.add(k)
            out.append(u)
    return out


async def fetch(file: dict) -> tuple[dict, bytes | None, str]:
    """(file, bytes, why there are none): Telegram's file — a notebook only."""
    if not intake_read.wanted(file["name"]):
        return file, None, intake_read.NOT_NB
    if file["size"] > MAX_BYTES:
        return file, None, TOO_BIG
    try:
        return file, (await notify.bot().download(file["tg"])).read(), ""
    except Exception as e:  # noqa: BLE001 — whatever Telegram says, the message is kept with the words
        return file, None, intake_read.NO_FILE.format(getattr(e, "message", "") or type(e).__name__)


async def pull(link: str) -> tuple[dict, bytes | None, str]:
    """The same for a link: the notebook behind it, or why not."""
    if labs_pull.folder_id(link):
        return {"name": "тека Drive", "link": link}, None, FOLDER
    try:
        return {"name": "colab.ipynb", "link": link}, await labs_pull.pull(link), ""
    except ValueError as e:
        return {"name": "colab.ipynb", "link": link}, None, str(e)


async def take(message: Message, admin: User) -> list[Forward]:
    """The rows of a person's forward (not a chat's or a channel's): the file, then the links and the answer lines, the words on
    the first one; [] — this very message is here already: the same file of the same writer, or, without a file, the same
    writer, moment and words (an album's files share the moment and have no words)."""
    o = message.forward_origin
    tg = o.sender_user if o.type == "user" else None
    name = tg.full_name if tg else o.sender_user_name
    text, file = message.text or message.caption or "", media(message)
    author = {"tg_id": tg.id} if tg else {"tg_id": None, "name": name}
    if await Forward.find_one(author | ({"file.uid": file["uid"]} if file else {"sent_at": o.date, "text": text})):
        return []
    mine = bool(tg) and tg.id == message.from_user.id
    key = "" if mine else f"tg:{tg.id}" if tg else f"name:{name}"
    same = {"key": key, "tg_id": tg.id if tg else None, "name": name, "username": (tg.username if tg else None) or "", "mine": mine,
            "sent_at": o.date, "by": admin.email, "msg": message.message_id, **await intake_match.owner(key)}
    got = ([await fetch(file)] if file else []) + [await pull(u) for u in links(text)]
    rows = [{"file": f, **(await intake_read.read(f["name"], data) if data else {"why": why})} for f, data, why in got]
    said = [] if mine else intake_words.lines(text, [r.get("line", "") for r in rows])
    rows += [await intake_words.read(x) for x in said]
    first = {"text": text, "asks": not mine and asks(text)}
    return [await Forward(**same, **({} if i else first), **r).insert() for i, r in enumerate(rows or [{}])]
