"""The grade after a defense on the game's page (T441): the student's own — the one sent last — and the teacher's look at
it; the student's answer to a grade that may go up: «мене влаштовує» or «покращуватиму». The grade itself is set on the
defense's page (/api/defenses); the teacher's table gets its column from here."""
from beanie import PydanticObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel

import defense_grade
import defense_vocab as V
import labs_grade
import options
from bot import defense_alerts
from core.deps import active_user
from core.models.history import record
from core.models.user import User
from core.routes import students
from defenses import saving, stamped
from models.defense import Defense, now

router = APIRouter(prefix="/api/grades")
students.TEACHER.append(defense_grade.overview)


class WishIn(BaseModel):
    state: str = ""  # "" — the answer taken back


async def graded(nick: str, user: User = Depends(active_user)) -> User:
    """Whose grade it is: only the owner and the teacher ask."""
    owner = await User.by_nick(nick)
    if not owner or (owner.email != user.email and not options.is_admin(user)):
        raise HTTPException(404)
    return owner


@router.get("/{nick}")
async def get_grade(owner: User = Depends(graded), user: User = Depends(active_user)):
    """null — no grade yet."""
    return await defense_grade.card(owner, options.is_admin(user))


@router.get("/{nick}/labs")
async def get_labs_grade(owner: User = Depends(graded)):
    """The grade for the labs and what it is made of (T545); null — not counted yet."""
    return await labs_grade.of(owner)


@router.put("/{id}/wish")
async def put_wish(id: PydanticObjectId, data: WishIn, tasks: BackgroundTasks, user: User = Depends(active_user)):
    async with saving:
        d = await Defense.get(id)
        if not d or d.student != user.email or not d.told:
            raise HTTPException(404)
        if d.told.get("final") or data.state not in ("", *V.WISHES):
            raise HTTPException(422, "Оцінка вже остаточна." if d.told.get("final") else "Такої відповіді нема.")
        wish = {"state": data.state, "grade": d.told["grade"], "at": now()} if data.state else {}
        new = await record(d, {"wish": wish}, actor=user.email)
    if new and wish:
        tasks.add_task(defense_alerts.wished, user, d)
    return {"wish": stamped(d.wish)}
