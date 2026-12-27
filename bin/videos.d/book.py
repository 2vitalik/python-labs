"""The two lists in the videos' home: links.jsonl — what the students gave, videos.jsonl — the register of what came of it,
a line per file or per failure, only added to."""
import json
import sys
from collections import defaultdict
from pathlib import Path

LINKS, BOOK = "links.jsonl", "videos.jsonl"
KEYS = ("nick", "group", "slot", "v", "link", "at")  # what the register keeps of a link


def load(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.open()] if path.exists() else []


def key(r: dict) -> tuple[str, str, int]:
    return r["nick"], r["slot"], r["v"]


def links(home: Path) -> list[dict]:
    return load(home / LINKS) or sys.exit(f"нема посилань у {home / LINKS} — спершу bin/videos links -b <база>")


def said(home: Path) -> dict[tuple, list[dict]]:
    """The version of a link → the register's lines about it, oldest first."""
    out = defaultdict(list)
    for x in load(home / BOOK):
        out[key(x)].append(x)
    return out


def files(home: Path, lines: list[dict]) -> list[dict]:
    """Of these lines — the files that are on the disk, each once."""
    return [x for x in {x["path"]: x for x in lines if "path" in x}.values() if (home / x["path"]).exists()]


def add(home: Path, lines: list[dict]) -> None:
    with (home / BOOK).open("a") as f:
        f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in lines)


def stem(home: Path, r: dict) -> Path:
    """Where a version's files lie, less the suffix."""
    return home / r["group"] / r["nick"] / f"{r['slot'].replace(':', '-')}-v{r['v']}"
