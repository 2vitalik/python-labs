from fastapi import APIRouter, Depends

from core.models.user import User
from core.routes.guide import foreign, reader
from lab_gates import gates, teacher
from models.lab_page import LabPage

router = APIRouter(prefix="/api/labpages")


@router.get("")
async def list_pages(user: User | None = Depends(reader)):
    """The labs' pages beyond the list of labs, in the order the site shows them; open to whoever reads the texts —
    a hidden lab's (lab_gates.py) to the teacher only, to a guest — those open to them (T464)."""
    pages = await LabPage.find_all().sort("lab", "order").to_list()
    states = {} if teacher(user) else await gates()
    return [p.model_dump(exclude={"id"}) for p in pages if states.get(p.lab) != "hidden" and not foreign(user, p.slug)]
