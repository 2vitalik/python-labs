"""The columns of /table that live in the base (T470 §3): a poll's answer and its «⚖️ Розбіжність», a teacher's own field and
its «🆕 є нове» — in the shape of the catalog's file, the way tableCols.js makes them."""
import re

from core.models.field import Field
from core.models.poll import Poll

FACTS = {"🌐", "💬", "🤖", "🐙", "⬇️", "✅"}  # the answers the site checks against its facts (tableCols.js)
KINDS = {"select": "enum"}  # a field's type as a column's, where they differ
WORDS = {"bool": "галочка з датою", "select": "вибір", "multi": "кілька варіантів", "number": "число", "text": "текст", "date": "дата",
         "link": "посилання", "look": "складена клітинка"}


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


def generic(key: str) -> str:
    """A lab's column whatever the lab, as the catalog lists it: lab3.answer → lab.answer, f.q.3 → f.q.lab."""
    return re.sub(r"^(lab)\d+|^(f\.[^.]+\.)\d+$", lambda m: m[1] or f"{m[2]}lab", key)


def look_col(col: dict, f: Field, cols: dict[str, dict]) -> dict:
    """A composite (T473) is not edited and says what it is made of (`cell`); it sorts and filters as the first column of its
    big value — that one's type and answers (a lab's state as a plain choice), the way tableLook.js compose() has it."""
    parts = {k: v for k, v in f.cell.model_dump().items() if v} if f.cell else {}
    keys = [k for v in parts.values() for k in ([v] if isinstance(v, str) else v)]
    lead = next((cols[g] for k in parts.get("main", []) if (g := generic(k)) in cols), {})  # the first the catalog knows, as the front
    kind = lead.get("type", "text")
    out = {k: v for k, v in col.items() if k not in ("edit", "options")} | {"type": "enum" if kind == "lab" else kind, "src": "auto", "cell": parts}
    names = dict.fromkeys(cols[generic(k)]["name"] for k in keys if generic(k) in cols)  # a part whose column is gone is not named
    out["about"] = f.about or f"Складена клітинка: {' · '.join(names) or 'частин нема'}"
    return out | ({"options": lead["options"]} if lead.get("options") else {})


def field_cols(f: Field, cols: dict[str, dict]) -> list[dict]:
    """A field on labs — once, as «this lab» (`f.<key>.lab`); `cols` — the catalog's columns by key: the one watched is named,
    a composite reads as one of them."""
    lab, fam = f.scope == "lab", f"f.{f.key}"
    col = {"key": f"{fam}.lab" if lab else fam, "name": f.title, "short": f"{f.emoji} {f.title}" if f.emoji else f.title,
           "type": KINDS.get(f.type, f.type), "cat": "Лаба" if lab else "Свої", "src": "hand", "fam": fam, "edit": True,
           "about": f.about or f"Своя колонка: {WORDS[f.type]}"}
    col |= ({"lab": True} if lab else {}) | ({"options": {o.id: f"{o.emoji} {o.text}".strip() for o in f.options}} if f.options else {})
    if f.type == "look":
        return [look_col(col, f, cols)]
    if not (f.watch and f.type == "bool" and not lab):
        return [col]
    return [col, {"key": f"{fam}.new", "name": f"{f.title}: є нове", "short": f"🆕 Нове: {f.title}", "type": "bool", "cat": "Свої", "src": "auto", "fam": fam,
                  "about": f"Після позначки зʼявилось нове: дата в колонці „{cols.get(f.watch, {}).get('name', f.watch)}“ пізніша за галочку"}]


async def db_cols(cols: dict[str, dict]) -> list[dict]:
    """The sent polls, newest first — as /api/table has them, then the fields in their order; `cols` — the file's columns by
    key. A composite is made knowing the polls and the plain fields too: any of them may be its part."""
    polls = await Poll.find({"status": {"$ne": "draft"}}).sort("-sent_at").to_list()
    fields = await Field.find_all().sort("order", "created_at").to_list()
    out = [c for p in polls for c in poll_cols(p)]
    known = cols | {c["key"]: c for c in out}
    known |= {c["key"]: c for f in fields if f.type != "look" for c in field_cols(f, known)}
    return [*out, *(c for f in fields for c in field_cols(f, known))]
