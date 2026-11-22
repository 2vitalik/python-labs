"""Windows of the answer → proposals: a window's type is a catalog card, a menu's links are checked against the windows. A window
the game has gets only the menu items its menu lacks and the new cards; one leading elsewhere is «у грі інакше» (delta.items)."""
from ai import delta
from ai.out import Out, quote, text
from ai.parts import named, part
from zones import kind_of


def menu(out: Out, x: dict, host: str) -> tuple[list, list]:
    """A window's menu items: a link to a window nobody has, or to a card the catalog lacks, is dropped with a word."""
    items, needs = [], []
    for it in x.get("items") or []:
        row = {k: text(it, k) for k in ("title", "window", "task", "note")}
        if not row["title"]:
            continue
        ref = ("window", row["window"].lower())
        if row["window"] and ref not in out.names:
            out.unknown(quote(x), f"Вікно «{host}»: пункт «{row['title']}» веде на вікно «{row['window']}», якого нема")
            row["window"] = ""
        elif row["window"]:
            row["window"] = out.names[ref][1]
            needs.append(ref)
        if row["task"] and row["task"] not in out.ctx.cards:
            out.unknown(quote(x), f"Вікно «{host}»: пункт «{row['title']}» веде на картку «{row['task']}», якої нема")
            row["task"] = ""
        items.append({k: v for k, v in row.items() if v})
    return items, needs


def grown(out: Out, items: list[dict]):
    """A window the game has: its type stays; the items its menu lacks, and what they lead to."""
    def more(doc):
        menu = out.ctx.menu(str(doc.id))
        add, differs = delta.items(menu.items if menu else [], items, out.ctx.title)
        needs = [("window", it["window"].lower()) for it in add if it.get("window")]
        return {"title": doc.title, "task": doc.task}, {"items": add} if add else {}, differs, needs
    return more


def windows(out: Out, xs: list[dict]) -> None:
    """First every window that may be — the menus point at each other — then each with its menu."""
    ok, taken = [], set()
    for x in xs:
        if not (t := named(out, "Вікно", x, taken)):
            continue
        task, have = out.ctx.cards.get(str(x.get("task", ""))), out.ctx.part("window", t)
        if not have and (not task or kind_of(task) != "window"):  # the game's window keeps its own type
            out.failed.add(("window", t.lower()))
            out.unknown(quote(x), f"Вікно «{t}»: «{x.get('task')}» — не тип вікна")
            continue
        if not have:
            out.name("window", t)
        ok.append((x, {"title": t, "task": task.slug if task else ""} | ({"description": d} if (d := text(x, "description")) else {})))
    for x, d in ok:
        items, needs = menu(out, x, d["title"])
        part(out, "window", "Вікно", x, d | ({"items": items} if items else {}), needs, grown(out, items))
