"""What «Вид за запитом» asks of the model (T475): the answer's schema, the stable start — the instruction and the catalog of
columns, the same bytes for the same catalog (cached) — and the message with all that changes: the views, the one open and
the look on the screen, the groups, the labs, today, the teacher's words last."""
from core.ai_schema import B, S, arr, enum, obj
from core.ai_view_rules import RULES

COND = obj(key=S, spec=S, no=B)
SCHEMA = obj(
    base=obj(slug=S, quote=S),
    lab=obj(n=S, quote=S),
    cols=arr(obj(op=enum(["add", "drop"]), key=S, quote=S, sure=B)),
    filters=arr(obj(op=enum(["add", "drop"]), alts=arr(COND), quote=S, sure=B)),
    group=obj(set=B, keys=arr(S), quote=S, sure=B),
    sort=obj(set=B, keys=arr(obj(key=S, desc=B)), quote=S, sure=B),
    unknown=arr(obj(quote=S, why=S)),
    title=S, emoji=S)
LAB_KEYS = "ключі „lab.…“ — про „цю лабу“ виду; про лабу N — „labN.…“"
LAB_FIELDS = "; своє поле „f.….lab“ про лабу N — „f.….N“"


def one_line(s) -> str:
    return " ".join(str(s or "").split())


def col_line(c: dict) -> str:
    """- key · type · Назва — about · значення: id=підпис; …"""
    name = c.get("name") or c["key"]
    short = one_line(c.get("short"))
    head = f"- {c['key']} · {c.get('type', 'text')} · {name}" + (f" ({short})" if short and short != name else "")
    about = f" — {one_line(c['about'])}" if c.get("about") else ""
    opts = c.get("options") or {}
    return head + about + (" · значення: " + "; ".join(f"{k}={one_line(v)}" for k, v in opts.items()) if opts else "")


def section(cat: str, cols: list[dict]) -> str:
    lab = [c for c in cols if c.get("lab")]
    note = LAB_KEYS + (LAB_FIELDS if any(c["key"].startswith("f.") for c in lab) else "") if lab else ""
    return "\n".join([f"### {cat}", *([note] if note else []), *map(col_line, cols)])


def system(catalog: dict) -> str:
    """The instruction and the catalog by its sections in the order of `cats`; a section the file does not list goes last."""
    cats = list(dict.fromkeys([*catalog.get("cats", []), *(c.get("cat", "") for c in catalog["cols"])]))
    parts = [section(cat or "Інше", [c for c in catalog["cols"] if c.get("cat", "") == cat]) for cat in cats]
    return RULES + "\n\n## Каталог колонок\n\n" + "\n\n".join(p for p in parts if "\n- " in p)


def look(query: dict) -> str:
    """A view's look as its query keeps it, each part in braces — «;» and «|» are the filter's own: {ключ=значення} …"""
    return " ".join(f"{{{k}={v}}}" for k, v in query.items() if v not in ("", None)) or "порожньо"


def view_line(v: dict) -> str:
    parts = [v["slug"], f"{v.get('emoji', '')} {v['title']}".strip(), v.get("folder") and f"папка «{v['folder']}»", one_line(v.get("about")),
             f"вигляд: {look(v.get('query') or {})}"]
    return "- " + " · ".join(p for p in parts if p)


def message(views: list[dict], view: str, query: dict, groups: list[str], labs: int, today: str, text: str) -> str:
    """`views` — the views as their api() has them, the archived left out here; `view` and `query` — what is open now and
    how it looks on the screen."""
    live = [view_line(v) for v in views if not v.get("archived_at")]
    open_ = f"{view}; на екрані: {look(query)}" if view else f"вид не вибрано; на екрані: {look(query)}"
    return "\n\n".join([
        "## Види\n" + ("\n".join(live) or "видів нема"),
        f"## Відкритий зараз\n{open_}",
        "## Групи\n" + (", ".join(groups) or "груп нема"),
        f"## Лаб у курсі: {labs}",
        f"## Сьогодні: {today}",
        f"## Запит викладача\n«{text}»"])
