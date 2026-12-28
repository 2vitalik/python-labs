"""bin/videos links — every version of every link the students gave, off the site with the agent's token; nothing is written there."""
import json
import sys
from pathlib import Path

import book
from siteapi import call


def links(site: str, home: Path) -> None:
    rows = [r | {"group": r["group"] or "без-групи"} for r in call(site, "GET", "/videos")]
    if not rows:  # the list at hand is better than an empty one
        sys.exit(f"{site}: посилань на відео нема, {home / book.LINKS} не чіпаю")
    rows.sort(key=lambda r: (r["group"], *book.key(r)))
    home.mkdir(parents=True, exist_ok=True)
    was = {(r["nick"], r["slot"], r["link"]) for r in book.load(home / book.LINKS)}
    (home / book.LINKS).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"{site}: посилань {len(rows)}, нових {sum((r['nick'], r['slot'], r['link']) not in was for r in rows)}, "
          f"рядків відео {len({(r['nick'], r['slot']) for r in rows})}, студентів {len({r['nick'] for r in rows})}")
