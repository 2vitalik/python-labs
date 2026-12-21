"""The fields every site starts with (T470 §5): each made once in a base's life — one the teacher deleted does not come back,
a key the teacher took for a field of their own stays theirs. They stand only in the views that name them."""
from pymongo.errors import DuplicateKeyError

from core.models.field import Field, Option
from core.models.pref import get_pref, set_pref

SEEDED = "table.fields_seeded"
WATCH = ""  # the site's date of the latest message, which «Telegram оброблено» watches: python msg.last, ods fw.last
WHERE = (("site", "🌐", "сайт"), ("tg", "✈️", "Telegram"), ("zoom", "💻", "Zoom"), ("drive", "☁️", "Drive"), ("none", "🚫", "нема"))
STANDARD = [  # `watch: True` — the site's WATCH
    {"key": "tg-done", "title": "Telegram оброблено", "emoji": "📭", "type": "bool", "watch": True,
     "about": "Моя позначка: листування зі студентом у Telegram прочитано до дати галочки"},
    {"key": "mail-done", "title": "Пошта оброблена", "emoji": "📮", "type": "bool", "about": "Моя позначка: листи студента розібрано до дати галочки"},
    {"key": "video-where", "title": "Де відео", "emoji": "🎞", "type": "select", "about": "Де лежить відео захисту студента",
     "options": [Option(id=i, emoji=e, text=t) for i, e, t in WHERE]},
    {"key": "note", "title": "Нотатка", "emoji": "📌", "type": "text", "about": "Короткий запис про студента для себе"},
]
COLS = ",".join(f"f.{s['key']}" for s in STANDARD)  # the end of a site's view that has them


async def ensure_fields():
    """The standard fields not made yet, last in order."""
    made = await get_pref(SEEDED, [])
    todo = [s for s in STANDARD if s["key"] not in made]
    if not todo:
        return
    fields = await Field.find_all().to_list()
    taken, order = {f.key for f in fields}, max((f.order for f in fields), default=-1) + 1
    for s in (s for s in todo if s["key"] not in taken):
        try:
            await Field(**s | {"watch": WATCH if s.get("watch") else ""}, spread=False, order=order).insert()
        except DuplicateKeyError:  # a parallel request made it first
            continue
        order += 1
    await set_pref(SEEDED, [*made, *(s["key"] for s in todo)])
