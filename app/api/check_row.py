"""The free checks (T456) on the site: the teacher's row of /table carries what bin/checks stored, as `checks`; the site's
view «Перевірки»; PUT /api/checks — bin/checks push brings the laptop's checks here (the clones live on the laptop)."""
from datetime import UTC, datetime

from core.config import settings
from core.db import mongo
from core.deps import editor_user
from core.models.history import when
from core.models.user import User
from core.routes import students
from fastapi import APIRouter, Depends
from pydantic import BaseModel

KEYS = {"v", "test", "rep", "code", "scan", "match", "live", "risk", "llm"}  # a document's own, besides `user` and `at`
VIEW = {"slug": "checks", "title": "Перевірки", "emoji": "🔎", "folder": "Кінець семестру", "pinned": False,
        "about": "Безплатні метрики звіту й коду: обсяг опису, рядки коду, час роботи, що знайшов скан; 🚩 — кого варто дати "
                 "перевірити моделлю (оцінку не підтвердив живий захист, а числа розходяться із заявленим).",
        "query": {"cols": "risk,way,polls:status,llm,match,code.scan,rep.level,rep.text,code.size,code.span,grade,est,gname,gfill,claims,gh,commits",
                  "group": "-", "sort": "risk,match"}}
router = APIRouter(tags=["checks"])


def stored():
    return mongo[settings.db_name].checks


async def checks(users) -> dict:
    found = stored().find({"user": {"$in": [u.email for u in users]}}, {"_id": 0, "test": 0})
    return {d.pop("user"): {"checks": d | {"at": when(d["at"])}} async for d in found}


class ChecksIn(BaseModel):
    docs: list[dict]


@router.put("/api/checks")
async def put_checks(data: ChecksIn, _: User = Depends(editor_user)):
    """Each document by its student, field by field: what is not sent stays. A student the site does not know is skipped."""
    known = {u.email for u in await User.find({"email": {"$in": [d.get("user") for d in data.docs]}}).to_list()}
    for d in (d for d in data.docs if d.get("user") in known):
        at = datetime.fromisoformat(d["at"]) if d.get("at") else datetime.now(UTC)
        await stored().update_one({"user": d["user"]}, {"$set": {k: v for k, v in d.items() if k in KEYS} | {"at": at}}, upsert=True)
    return {"set": sum(d.get("user") in known for d in data.docs), "unknown": sum(d.get("user") not in known for d in data.docs)}


students.TEACHER.append(checks)
