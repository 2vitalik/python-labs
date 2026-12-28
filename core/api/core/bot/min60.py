"""/min60 — the student goes for the minimal grade (T527): the teacher's own column `goal`, written as a click on its cell writes it.
From the chat with them (Chat Automation — the command vanishes, the student reads a line from the teacher's account), the forum
(ephemeral) or the bot's own chat: there the student gets nothing, the teacher sees what they would read."""
from aiogram import Router, html
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

from core.bot import notify
from core.bot.alerts import who
from core.bot.due import tell_student
from core.bot.notes import ack, as_admin, target, vanish
from core.models.field import Field, FieldValue
from core.models.user import User
from core.routes.fields import ValueIn, put_value

# what the student reads: the head, the line of the goal, the tail
HEAD = "🤖 <i>Бот записав:</i>"
SAID = {"min": "🎯 бажана оцінка — мінімальний бал, 60",
        "plus": "🎯 бажана оцінка — вища за мінімальну, 60+",
        None: "🎯 позначку про бажану оцінку знято"}
TAIL = "☝️ передумаєш — напиши)"

NOTED = {"min": "🟨 Мінімум 60", "plus": "🟪 60+", None: "▫️ позначку знято"}  # what the teacher reads
HINT = html.quote("☝️ /min60 — студент іде на мінімальний бал · /min60 + — на 60+ · /min60 - — зняти позначку\n"
                  "☝️ у форумі й чаті з ботом: відповіддю або /min60 <нік> [+ | -]")
KEY = "goal"  # the field is made by hand in «Звід», with the options `min` and `plus`
GOALS = {"": "min", "+": "plus", "-": None}

router = Router()
COMMANDS = {"min60": "студент іде на мінімальний бал, 60 (команда зникає)"}  # registered as ephemeral
router.message.filter(Command(*COMMANDS), as_admin)
router.business_message.filter(Command(*COMMANDS), as_admin)


def told(goal: str | None) -> str:
    return "\n".join([HEAD, SAID[goal], TAIL])


async def put(student: User, goal: str | None, admin: User) -> bool:
    """False — the cell already says so."""
    cell = await FieldValue.find_one(FieldValue.user == student.email, FieldValue.field == KEY, FieldValue.lab == 0)
    if goal == (cell.value if cell else None):
        return False
    await put_value(student.nick, KEY, ValueIn(value=goal), admin)
    return True


@router.message()
@router.business_message()
async def min60(message: Message, command: CommandObject, admin: User):
    business = message.business_connection_id
    student, _, text = await target(message, command.args or "")

    async def tell(t: str) -> None:  # in the student's chat the bot stays silent: the teacher hears through the alert
        await (notify.send("note", t, student.email if student else "") if business else ack(message, t))

    if not student or (sign := text.strip()) not in GOALS:
        await tell(HINT)
        return
    goal = GOALS[sign]
    field = await Field.find_one(Field.key == KEY)
    if not field or (goal and goal not in [o.id for o in field.options]):
        await tell(f"☝️ Нема поля <code>{KEY}</code> з варіантом <code>{goal or 'min'}</code> — створи його в «Зводі»")
        return
    changed = await put(student, goal, admin)
    line = f"{NOTED[goal] if changed else '☝️ Без змін'} · {who(student)}"
    if changed and not business:
        line += f"\n\n👀 У чаті зі студентом він побачив би:\n{told(goal)}"
    await tell(line)
    if business:
        warn = await tell_student(message, told(goal)) if changed else []
        warn += await vanish(message)
        if warn:
            await notify.send("note", "\n".join(warn), student.email)
