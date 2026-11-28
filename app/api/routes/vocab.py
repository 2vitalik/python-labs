from fastapi import APIRouter, Depends

import features
import grading
import insides
import options
from core.config import settings
from core.deps import viewer
from core.models.user import User
from models.vocab import vocab
from zones import KINDS

router = APIRouter()


@router.get("/api/vocab")
async def get_vocab(user: User | None = Depends(viewer)):
    """The description language for the forms: the rules' dictionaries, the arguments' names, the card kinds,
    and from the catalog — entity roles, stats, the field's options; the page's features — which are closed, and to whom it matters; `insides` — a guest's word on the lock (T407): the signed-in have theirs in /api/me."""
    admin = options.is_admin(user)
    cat = await options.catalog(admin)
    seen = admin or (settings.grade_scale == "open" and insides.opened(user))  # the scale goes with the wallet (T407)
    return vocab() | await options.described(cat) | {
        "kinds": KINDS, "insides": insides.reads(user), "features": {"all": list(features.EXTRAS), "closed": await features.closed(), "free": admin},
        "grade": {"wood": grading.WOOD, "scale": grading.SCALE if seen else [], "draft": settings.grade_scale != "open",
                  "gold": grading.GOLD, "labs": grading.LABS, "defense": grading.DEFENSE},
    }
