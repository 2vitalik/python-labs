"""The columns of /table that live in the base (T470 §3): a poll's answer and its «⚖️ Розбіжність», a teacher's own field and
its «🆕 є нове» — in the shape of the catalog's file, the way tableCols.js makes them."""
from core.models.field import Field
from core.models.poll import Poll

FACTS = {"🌐", "💬", "🤖", "🐙", "⬇️", "✅"}  # the answers the site checks against its facts (tableCols.js)
KINDS = {"select": "enum"}  # a field's type as a column's, where they differ
WORDS = {"bool": "галочка з датою", "select": "вибір", "multi": "кілька варіантів", "number": "число", "text": "текст", "date": "дата",
         "link": "посилання"}


def poll_cols(p: Poll) -> list[dict]:
    """A poll with answers the site checks has a column of doubt too; a lab's status poll may have none (T340) — the catalog
    does not weigh it and lists one."""
    key = f"poll.{p.id}"
    out = [{"key": key, "name": p.title, "short": p.title, "type": "poll", "cat": "Опитування", "src": "auto", "fam": key, "tags": p.tags,
            "about": f"Відповідь студента в опитуванні «{p.title}»; час голосу — у підказці",
            "options": {str(i): f"{o.emoji or i + 1} {o.text}".strip() for i, o in enumerate(p.options)}}]
    if any(o.emoji in FACTS for o in p.options):
        out.append({"key": f"{key}.doubt", "name": f"{p.title}: відповідь розходиться з фактами сайту", "short": "⚖️ Розбіжність", "type": "bool",
                    "cat": "Опитування", "src": "auto", "fam": key, "tags": p.tags,
                    "about": "Відповідь не збігається з тим, що бачить сайт: каже «дав GitHub», а посилання в профілі нема"})
    return out


def field_cols(f: Field, names: dict[str, str]) -> list[dict]:
    """A field on labs — once, as «this lab» (`f.<key>.lab`); `names` — the catalog's columns by key, to name the one watched."""
    lab, fam = f.scope == "lab", f"f.{f.key}"
    col = {"key": f"{fam}.lab" if lab else fam, "name": f.title, "short": f"{f.emoji} {f.title}" if f.emoji else f.title,
           "type": KINDS.get(f.type, f.type), "cat": "Лаба" if lab else "Свої", "src": "hand", "fam": fam, "edit": True,
           "about": f.about or f"Своя колонка: {WORDS[f.type]}"}
    col |= ({"lab": True} if lab else {}) | ({"options": {o.id: f"{o.emoji} {o.text}".strip() for o in f.options}} if f.options else {})
    if not (f.watch and f.type == "bool" and not lab):
        return [col]
    return [col, {"key": f"{fam}.new", "name": f"{f.title}: є нове", "short": f"🆕 Нове: {f.title}", "type": "bool", "cat": "Свої", "src": "auto", "fam": fam,
                  "about": f"Після позначки зʼявилось нове: дата в колонці „{names.get(f.watch, f.watch)}“ пізніша за галочку"}]


async def db_cols(names: dict[str, str]) -> list[dict]:
    """The sent polls, newest first — as /api/table has them, then the fields in their order."""
    polls = await Poll.find({"status": {"$ne": "draft"}}).sort("-sent_at").to_list()
    fields = await Field.find_all().sort("order", "created_at").to_list()
    return [*(c for p in polls for c in poll_cols(p)), *(c for f in fields for c in field_cols(f, names))]
