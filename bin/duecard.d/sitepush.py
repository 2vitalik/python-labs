"""bin/duecard push — the ledger → a site of .site/.env through its API, with the agent's token: the fields on a lab, a value
per student × lab × field, two views. It writes to the site — only with the teacher's word; --dry sends nothing."""
import json
from collections import Counter

import cardstore
from course import LABS
from siteapi import call
from sitefields import FIELDS, slug, view

EMPTY = (None, "", [])


def cells(rows: list[dict]) -> dict[tuple[str, str, int], object]:
    """(nick, field, lab) → the value; a card that waits and a cell the card no longer fills — None: cleared on the site."""
    return {(r["nick"], f.key, r["lab"]): (f.value(r) if "code" in r else None) for r in rows for f in FIELDS}


def plan(led: dict, table: dict) -> tuple[list, Counter, set]:
    """What differs from the site: [(nick, field, lab, value)], the count by field and kind, the students the site has not."""
    now, todo, n, lost = {r["nick"]: r["fields"] for r in table["rows"]}, [], Counter(), set()
    for (nick, key, lab), value in cells(led["rows"]).items():
        if nick not in now:
            lost.add(nick)
            continue
        was, value = now[nick].get(f"{key}.{lab}"), None if value in EMPTY else value
        kind = "same" if was == value else "new" if was is None else "clear" if value is None else "change"
        n[key, kind] += 1
        if kind != "same":
            todo.append((nick, key, lab, value))
    return todo, n, lost


def stale(now: dict, f) -> bool:
    """A field of ours the site keeps under an older name, description or list of answers."""
    if (now["type"], now["scope"]) != (f.type, "lab"):
        raise SystemExit(f"поле «{f.key}» на сайті іншого типу ({now['type']}, {now['scope']}): з таким ключем там чуже поле")
    answers = [(o["id"], o["text"], o["emoji"], o["color"]) for o in now["options"]]
    return (now["title"], now["emoji"], now["about"], answers) != (f.title, f.emoji, f.about, list(f.options))


def push(to: str, dry: bool) -> None:
    led, table = json.loads(cardstore.LEDGER.read_text()), call(to, "GET", "/table")
    site, views = {f["key"]: f for f in table["fields"]}, {v["slug"] for v in table["views"]}
    make, fix = [f for f in FIELDS if f.key not in site], [f for f in FIELDS if f.key in site and stale(site[f.key], f)]
    todo, n, lost = plan(led, table)
    looks = [n for n in LABS if slug(n) not in views]  # a view that is there is the teacher's, renamed or not: not sent again
    print(f"{to}: карток у зведенні {len(led['rows'])} (копія {led['src'].get('copy')}), студентів на сайті {len(table['rows'])}, сайт не знає: {len(lost)}")
    print(f"поля: створити {len(make)} з {len(FIELDS)}, оновити опис чи варіанти {len(fix)}" + (f" — {', '.join(f.key for f in make + fix)}" if make or fix else ""))
    for f in FIELDS:
        print(f"  {f.key:15} {f.type:7} нових {n[f.key, 'new']:3} · змінити {n[f.key, 'change']:3} · стерти {n[f.key, 'clear']:3} · без змін {n[f.key, 'same']:3}  {f.emoji} {f.title}")
    print(f"значень записати: {len(todo)} · види: " + (", ".join(f"«{view(n)['title']}» — створити" for n in looks) or "обидва вже є, не чіпаю"))
    if dry:
        return print("сухо — на сайт нічого не надіслано")
    for f in make:  # under its key first: the site makes a key of the first title; then the title people read
        made = call(to, "POST", "/fields", f.body(f.key))
        if made["key"] != f.key:
            raise SystemExit(f"сайт дав полю ключ «{made['key']}» замість «{f.key}»: прибери його й розберись, перш ніж слати далі")
    for f in make + fix:
        call(to, "PUT", f"/fields/{f.key}", f.body())
    for i, (nick, key, lab, value) in enumerate(todo, 1):
        call(to, "PUT", f"/students/{nick}/fields/{key}", {"value": value, "lab": lab})
        if i % 200 == 0:
            print(f"  … {i} з {len(todo)}")
    for n in looks:
        if (made := call(to, "POST", "/views", view(n)))["slug"] != slug(n):
            print(f"⚠️ сайт дав виду адресу «{made['slug']}», а не «{slug(n)}»: наступний запис створить його ще раз")
    print(f"надіслано: полів нових {len(make)}, оновлених {len(fix)}, значень {len(todo)}, видів {len(looks)}")
