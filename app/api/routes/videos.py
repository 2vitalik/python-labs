"""Every link to a video the students gave, all versions (T519): the teacher's bin/videos takes the list from here."""
from fastapi import APIRouter, Depends

from core.deps import editor_user
from core.models.history import stamp
from core.models.user import Status, User
from models.game import Game
from models.video import Video

router = APIRouter(prefix="/api/videos")


@router.get("")
async def links(user: User = Depends(editor_user)):
    """A line per version; the test students are left out."""
    users = {u.email: u for u in await User.find(User.status == Status.student, {"test": {"$ne": True}}).to_list()}
    owner = {g.id: users[g.owner] for g in await Game.find({"owner": {"$in": list(users)}}).to_list()}
    docs = await Video.find({"game": {"$in": list(owner)}}).to_list()
    return [{"nick": owner[d.game].email.split("@")[0], "group": owner[d.game].group, "slot": d.slot, "v": v, "of": len(d.versions),
             "link": x["link"], "at": stamp(x["at"])} for d in docs for v, x in enumerate(d.versions, 1)]
