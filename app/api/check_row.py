"""The free checks in the teacher's row of /table (T456): what bin/checks stored for the student, as `checks`."""
from core.config import settings
from core.db import mongo
from core.models.history import when
from core.routes import students


async def checks(users) -> dict:
    found = mongo[settings.db_name].checks.find({"user": {"$in": [u.email for u in users]}}, {"_id": 0, "test": 0})
    return {d.pop("user"): {"checks": d | {"at": when(d["at"])}} async for d in found}


students.TEACHER.append(checks)
