"""An answer line written in the words of a message (T483; T480 P9): a row of its own among the forwards, `kind` LINE, next to
the message's file and links; intake_apply.py makes it an attempt on the student's card at the time of the message."""
import re

from intake_read import score
from labs_check import LINE as WHOLE
from models.forward import LINE, Forward, ForwardHead

NAME = "рядок відповідей"
SAID = re.compile(r"\bLAB\d+\s+\S+(?:\s+[^\s=]+=\S+)+")
WHOSE = ("key", "tg_id", "name", "username", "mine", "sent_at", "got_at", "by", "msg", "student", "how", "skip")


def lines(text: str, had=()) -> list[str]:
    """The answer lines in the words, each once, in their order, without a sentence's stop; `had` — those the message's
    notebooks carry already."""
    found = [" ".join(m[0].split()).rstrip(".,;:!?)»\"'`") for m in SAID.finditer(text)]
    return [x for x in dict.fromkeys(found) if x not in {" ".join(h.split()) for h in had}]


async def read(line: str) -> dict:
    """The fields of a line's row, as intake_read.read() gives a notebook's."""
    m = WHOLE.match(line)
    ok, total = await score(int(m[1]), line)
    return {"file": {"name": NAME}, "kind": LINE, "lab": int(m[1]), "vid": m[2], "line": line, "ok": ok, "total": total}


async def catch_up() -> None:
    """Messages forwarded before their words were read; at the API's start. A row set aside stays so."""
    q = {"text": {"$regex": r"LAB\d"}, "mine": False, "kind": {"$ne": LINE}}
    for r in await Forward.find(q).sort("sent_at", "msg").project(ForwardHead).to_list():
        kin = await Forward.find(Forward.key == r.key, Forward.by == r.by, Forward.msg == r.msg).project(ForwardHead).to_list()
        for i, line in enumerate(lines(r.text, [k.line for k in kin])):
            await put(r, await read(line), own=not i and not r.file)


async def put(r: ForwardHead, fields: dict, own: bool) -> None:
    """`own` — the message is the words alone: the line is its own row's."""
    if own:
        await Forward.find_one(Forward.id == r.id).update({"$set": fields})
    else:
        await Forward(**{k: getattr(r, k) for k in WHOSE}, **fields).insert()
