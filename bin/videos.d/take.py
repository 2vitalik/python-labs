"""bin/videos take — a file the teacher downloaded by hand, to its place and into the register."""
import shutil
import sys
from itertools import count
from pathlib import Path

import book
from fetch import facts, left
from source import dropbox_folder, folder_id


def place(stem: Path, link: str) -> Path:
    """The free name: of a folder's files — the next number, of a video — its only one."""
    if folder_id(link) or dropbox_folder(link):
        return next(s for i in count(1) if not left(s := stem.with_name(f"{stem.name}-{i}")))
    if there := left(stem):
        sys.exit(f"на місці вже є {there[0]} — прибери його, якщо відео інше")
    return stem


def take(home: Path, file: Path, nick: str, slot: str, v: int) -> None:
    slot = slot.replace("gold-", "gold:", 1) if slot.startswith("gold-") else slot  # as the file on the disk is named
    mine = [r for r in book.links(home) if r["nick"] == nick]
    rows = [r for r in mine if r["slot"] == slot and v in (0, r["v"])]
    if not rows:
        sys.exit(f"у {nick} нема посилання {slot}{f' v{v}' if v else ''}; є: " + (", ".join(f"{r['slot']} v{r['v']}" for r in mine) or "нічого"))
    if not file.is_file():
        sys.exit(f"нема файла {file}")
    if not (seen := facts(file))["h"]:
        sys.exit(f"{file.name} — не відео")
    r = max(rows, key=lambda r: r["v"])
    stem = place(book.stem(home, r), r["link"])
    to = Path(f"{stem}{file.suffix.lower()}")
    to.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(file, to)
    book.add(home, [{k: r[k] for k in book.KEYS} | {"src": "hand", "path": str(to.relative_to(home)), "subs": 0} | seen])
    print(f"{file.name} → {to} · {seen['dur'] // 60} хв {seen['size'] >> 20} МБ")
