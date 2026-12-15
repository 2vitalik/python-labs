"""Own cards (T443): a card the catalog lacks, proposed by a student and claimed in their game at once. It is a catalog card
of the status «idea» with its `author`: outside /api/tasks and the git snapshot, counted as a request (T319) — its coin is
the student's guess until the teacher's word on «Запити» (routes/asks.py): another price, this card for this student alone,
another card of the catalog, or the catalog itself."""
import secrets

from fastapi import HTTPException
from pydantic import BaseModel

from claims_clean import WHY_MAX, WHY_MIN
from models.task import Task
from zones import AUTO_KINDS, KINDS, ZONES, default_kind

IDEA = "idea"
COINS = ("wood", "tin", "bronze", "silver", "gold")  # a student's guess goes up to gold: no card of the catalog is a crown
TITLE = (3, 80)


class OwnIn(BaseModel):
    title: str = ""
    text: str = ""  # what it is and what in the game does it: the card's description and the claim's line why
    zone: str = ""
    subzone: str = ""
    kind: str = ""  # the anchor's kind (CardPicker); "" — the subzone's
    coin: str = ""
    part: str = ""
    rule: str = ""
    ref: str = ""  # the idea of /ideas it grows from


class OwnEdit(BaseModel):
    title: str | None = None
    coin: str | None = None


def clean_title(title: str) -> str:
    title = " ".join(title.split())
    if not TITLE[0] <= len(title) <= TITLE[1]:
        raise HTTPException(422, f"Назва картки — від {TITLE[0]} до {TITLE[1]} знаків.")
    return title


def clean_coin(coin: str) -> str:
    if coin not in COINS:
        raise HTTPException(422, "Ціна — від ☘️ до 🥇: обери монетку.")
    return coin


def clean_text(text: str) -> str:
    text = text.strip()
    if len(text) < WHY_MIN:
        raise HTTPException(422, f"Напиши хоч одне речення: що це і що саме у твоїй грі це робить (від {WHY_MIN} знаків).")
    return text[:WHY_MAX]


def card_fields(data: OwnIn) -> dict:
    """What the new card is: its place in the catalog decides its kind unless the place in the game said it."""
    if data.zone not in ZONES or data.subzone not in ZONES[data.zone]["subzones"]:
        raise HTTPException(422, "Обери, де картці місце в каталозі.")
    home = default_kind(data.zone, data.subzone, [])
    kind = data.kind or home
    if kind not in KINDS or kind in AUTO_KINDS:
        raise HTTPException(422, "Тип сутності, параметр, властивість поля чи тип вікна — це слова опису: їх пропонують ідеєю.")
    return {"title": clean_title(data.title), "description": clean_text(data.text), "zone": data.zone, "subzone": data.subzone,
            "kind": "" if kind == home else kind, "coin": clean_coin(data.coin)}


async def new_slug() -> str:
    while await Task.find_one(Task.slug == (slug := f"idea-{secrets.token_hex(4)}")):
        pass
    return slug


def own(task: Task | None, owner: str) -> bool:
    """The card is this game owner's own card, still the student's to change."""
    return bool(task) and task.status == IDEA and task.author == owner
