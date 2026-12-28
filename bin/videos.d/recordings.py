"""The videos on the disk, each once: a file is known by its content — the same one lies under several rows (demo3, demo4, a
defense) and versions, as hard links or as copies."""
import hashlib
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

import book
import state
from source import host

ORDER = ("defense", "gold", "demo")  # what is needed first; a file of two kinds goes with the first
EDGE = 1 << 20


class Rec(NamedTuple):
    key: str
    rows: list[dict]  # the register's lines about it, a line per path

    @property
    def paths(self) -> list[str]:
        return [r["path"] for r in self.rows]

    @property
    def kind(self) -> str:
        return min((state.kind(r["slot"]) for r in self.rows), key=ORDER.index)

    @property
    def youtube(self) -> str:
        return next((r["link"] for r in self.rows if host(r["link"]) == "youtube"), "")


def fingerprint(f: Path) -> str:
    """The size, the first and the last megabyte: 5 GB are not read for it."""
    size = f.stat().st_size
    with f.open("rb") as h:
        head = h.read(EDGE)
        h.seek(max(0, size - EDGE))
        return hashlib.sha1(b"%d" % size + head + h.read()).hexdigest()[:12]


def recordings(home: Path) -> list[Rec]:
    same = defaultdict(list)
    for r in {r["path"]: r for r in book.load(home / book.BOOK) if "path" in r}.values():
        if (home / r["path"]).exists():
            same[fingerprint(home / r["path"])].append(r)
    return sorted((Rec(k, sorted(rows, key=lambda r: r["path"])) for k, rows in same.items()), key=lambda x: (ORDER.index(x.kind), x.paths))


def chosen(recs: list[Rec], names: list[str]) -> list[Rec]:
    """`names` — kinds, slots, groups, nicks, sites (youtube, drive, other): of one sort — any of them, of different sorts — all together."""
    sorts = (lambda r: state.kind(r["slot"]), lambda r: r["slot"], lambda r: r["group"], lambda r: r["nick"], lambda r: host(r["link"]))
    asked = [set(names) & {of(r) for x in recs for r in x.rows} for of in sorts]
    if lost := set(names) - set().union(*asked):
        sys.exit(f"не знаю, що це: {', '.join(sorted(lost))} — можна вид ({', '.join(ORDER)}), слот (defense2), групу, нік, сайт (youtube, drive, other)")
    return [x for x in recs if any(all(not want or of(r) in want for of, want in zip(sorts, asked)) for r in x.rows)]


def stems(home: Path, rec: Rec) -> list[Path]:
    return [home / os.path.splitext(p)[0] for p in rec.paths]
