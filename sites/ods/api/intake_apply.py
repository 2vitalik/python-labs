"""A forwarded notebook becomes a version of «Моя лаба» (T368 §2.5) with the time of the student's message, an answer line of
the words — an attempt at that time (T483). The teacher brings it over, so the lab gates do not apply and no alert goes out;
what stopped it is kept in words for the teacher."""
import zlib

from fastapi import HTTPException

from core.models.history import record
from core.models.user import User
from intake_match import by_telegram
from lab_claim import held
from lab_line import attempt
from lab_store import store
from models.forward import LINE, Forward
from models.lab import LabVariant


async def why_not(f: Forward, user: User) -> str:
    """The two usual causes in the teacher's words (store() speaks to the student): no card of the lab is pinned to the
    student, or the file carries another one — whose, if somebody's."""
    if not (own := await held(f.lab, user)):
        return f"За студентом не закріплено картки лаби {f.lab} — закріпи її на «Результатах»"
    if not f.vid or f.vid == own.vid:
        return ""
    v = await LabVariant.find_one(LabVariant.lab == f.lab, LabVariant.vid == f.vid)
    holder = v and v.student and await User.find_one(User.email == v.student)
    whose = f" ({holder.person()['name'] or holder.nick})" if holder else ""
    return f"У {'рядку' if f.kind == LINE else 'файлі'} картка {f.vid}{whose}, а за студентом закріплено {own.vid}"


async def count(f: Forward, user: User) -> str:
    """The line on the student's card: one more attempt; the very line the card has — not one more, its first time only."""
    v = await held(f.lab, user)
    fields, note = attempt(v, f.line, f.sent_at)
    if f.line == " ".join(v.line.split()):
        fields = {"line_at": fields["line_at"]}
    await record(v, fields, actor=f.by, note=f"рядок із повідомлення {note}")
    return str(v.id)


async def bring(f: Forward, user: User) -> dict:
    """What the row became; a file without a card takes the vid of the card it went to."""
    if f.kind == LINE:
        return {"version": await count(f, user)}
    _, made, _ = await store(f.lab, user, f.file.get("name") or "telegram.ipynb", zlib.decompress(f.raw), at=f.sent_at, via="telegram", by=f.by)
    return {"version": str(made.id), "vid": f.vid or made.vid}


async def apply(f: Forward) -> bool:
    """A notebook or a line with its lab and student known → `version`; `trouble` — why not (no card pinned, a foreign card or line)."""
    try:
        if not (user := await User.find_one(User.email == f.student)):
            raise HTTPException(404, f"Студента {f.student} на сайті нема")
        if word := await why_not(f, user):
            raise HTTPException(409, word)
        got = await bring(f, user)
    except HTTPException as e:
        await f.set({Forward.trouble: str(e.detail)})
        return False
    await f.set({"trouble": ""} | got)
    return True


async def settle(user: User | None = None) -> int:
    """Whatever can be done now: talks whose writer linked the bot become theirs, their notebooks — versions, oldest first;
    the teacher's own lines and the rows set aside are left. A row that failed waits for «ще раз» or a change that clears
    its trouble, so a page load does not re-read it; `user` — only theirs («Моя лаба»), the failed too: the teacher may
    have pinned their card since. How many versions were made."""
    await by_telegram(user)
    q = {"kind": {"$ne": ""}, "lab": {"$ne": None}, "student": user.email if user else {"$ne": ""}, "version": "", "skip": False,
         "mine": False} | ({} if user else {"trouble": ""})
    return sum([await apply(f) for f in await Forward.find(q).sort("sent_at", "msg", "_id").to_list()])
