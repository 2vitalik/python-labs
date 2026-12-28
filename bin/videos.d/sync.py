"""bin/videos sync — the whole round at once: the newest copy of the server's base that bin/backup left → the links → what
is not on the disk yet → the columns on the dev site."""
import os
import subprocess
import sys
import time
from pathlib import Path

import get
import links
import status
import videopush
from copybase import connect

BASE = "python_labs_t519_videos"  # this command's own copy: only what the links are read off
NEED = ("videos", "student_games", "users")
STALE = 6  # hours: an older copy is said aloud


def newest(root: Path) -> Path:
    """Where bin/backup lays the copies: Dev.v4/backups/vv3, or BACKUP_DIR."""
    home = Path(os.environ.get("BACKUP_DIR") or root.parents[1] / "backups" / "vv3")
    files = sorted(home.glob("python-labs-*.gz"), key=lambda f: f.stat().st_mtime)
    return files[-1] if files else sys.exit(f"нема копій у {home} — спершу bin/backup python")


def sync(home: Path, root: Path) -> None:
    file = newest(root)
    age = (time.time() - file.stat().st_mtime) / 3600
    print(f"копія сервера: {file.name}, {age:.0f} год тому" + (" — свіжішу дасть bin/backup python" if age > STALE else ""))
    connect(BASE)
    subprocess.run(["mongorestore", "--quiet", "--gzip", f"--archive={file}", *(f"--nsInclude=python_labs.{c}" for c in NEED),
                    "--nsFrom=python_labs.*", f"--nsTo={BASE}.*", "--drop"], check=True)
    links.links(BASE, home)
    get.get(home, set())
    status.status(home, False)
    try:
        videopush.push(home, "dev", False)
    except SystemExit as e:  # the dev site is down: the videos are on the disk all the same
        print(f"колонки на дев-сайті не оновлено ({e}) — коли сайт запущено: bin/videos push --to dev")
