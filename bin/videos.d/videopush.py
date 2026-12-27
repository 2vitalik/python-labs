"""bin/videos push — the state of the videos → a site of .site/.env through its API, with the agent's token: the fields on a
student, a value per student × field, the view. It writes to the site — prod only with the teacher's word; --dry sends nothing."""
from collections import Counter, defaultdict
from pathlib import Path

import state
from siteapi import call
from videofields import FIELDS, SLUG, VIEW

EMPTY = (None, "", [])


def plan(rows: list[dict], table: dict) -> tuple[list, Counter, set]:
    """What differs from the site: [(nick, field, value)], the count by field and kind, the students the site has not.
    Every student of the site is asked about: one with no links any more is cleared."""
    mine, todo, n = defaultdict(list), [], Counter()
    for r in rows:
        mine[r["nick"]].append(r)
    for there in table["rows"]:
        nick, now = there["nick"], there["fields"]
        for f in FIELDS:
            was, value = now.get(f.key), f.value(mine[nick]) if nick in mine else None
            value = None if value in EMPTY else value
            kind = ("none" if value is None else "same") if was == value else "new" if was is None else "clear" if value is None else "change"
            n[f.key, kind] += 1
            if kind not in ("none", "same"):
                todo.append((nick, f.key, value))
    return todo, n, set(mine) - {r["nick"] for r in table["rows"]}


def stale(now: dict, f) -> bool:
    """A field of ours the site keeps under an older name, description or list of answers."""
    if (now["type"], now["scope"]) != (f.type, "student"):
        raise SystemExit(f"поле «{f.key}» на сайті іншого типу ({now['type']}, {now['scope']}): з таким ключем там чуже поле")
    answers = [(o["id"], o["text"], o["emoji"], o["color"]) for o in now["options"]]
    return (now["title"], now["emoji"], now["about"], answers) != (f.title, f.emoji, f.about, list(f.options))


def tell(to: str, rows: list[dict], table: dict, make: list, fix: list, n: Counter, lost: set) -> None:
    print(f"{to}: рядків відео {len(rows)}, студентів із посиланнями {len({r['nick'] for r in rows})}, на сайті студентів {len(table['rows'])}, сайт не знає: {len(lost)}")
    print(f"поля: створити {len(make)} з {len(FIELDS)}, оновити опис чи варіанти {len(fix)}" + (f" — {', '.join(f.key for f in make + fix)}" if make or fix else ""))
    for f in FIELDS:
        print(f"  {f.key:14} {f.type:7} нових {n[f.key, 'new']:3} · змінити {n[f.key, 'change']:3} · стерти {n[f.key, 'clear']:3} · без змін {n[f.key, 'same']:3}  {f.emoji} {f.title}")


def push(home: Path, to: str, dry: bool) -> None:
    rows, table = state.rows(home), call(to, "GET", "/table")
    site = {f["key"]: f for f in table["fields"]}
    make, fix = [f for f in FIELDS if f.key not in site], [f for f in FIELDS if f.key in site and stale(site[f.key], f)]
    todo, n, lost = plan(rows, table)
    look = SLUG not in {v["slug"] for v in table["views"]}  # a view that is there is the teacher's: not sent again
    tell(to, rows, table, make, fix, n, lost)
    print(f"значень записати: {len(todo)} · вид «{VIEW['title']}» — " + ("створити" if look else "вже є, не чіпаю"))
    if dry:
        return print("сухо — на сайт нічого не надіслано")
    for f in make:  # under its key first: the site makes a key of the first title; then the title people read
        if (made := call(to, "POST", "/fields", f.body(f.key)))["key"] != f.key:
            raise SystemExit(f"сайт дав полю ключ «{made['key']}» замість «{f.key}»: прибери його й розберись, перш ніж слати далі")
    for f in make + fix:
        call(to, "PUT", f"/fields/{f.key}", f.body())
    for nick, key, value in todo:
        call(to, "PUT", f"/students/{nick}/fields/{key}", {"value": value})
    if look and (made := call(to, "POST", "/views", VIEW))["slug"] != SLUG:
        print(f"⚠️ сайт дав виду адресу «{made['slug']}», а не «{SLUG}»: наступний запис створить його ще раз")
    print(f"надіслано: полів нових {len(make)}, оновлених {len(fix)}, значень {len(todo)}, видів {int(look)}")
