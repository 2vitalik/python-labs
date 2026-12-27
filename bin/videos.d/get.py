"""bin/videos get — what is not on the disk yet, a queue per site with pauses; a line in the register per file or failure."""
import os
import threading
import time
from collections import defaultdict
from pathlib import Path

import book
from fetch import facts, fetch, subs
from source import host, ident, src

PAUSE = {"youtube": 2, "drive": 1, "other": 0}  # seconds between two requests to one site
LOCK = threading.Lock()


def twin(f: Path, old: Path, stem: Path) -> Path:
    """The same video in another row: a hard link under that row's name, no second download."""
    new = Path(str(stem) + f.name[len(old.name):])
    if not new.exists():
        os.link(f, new)
    return new


def bring(home: Path, r: dict, got: dict) -> list[dict]:
    """One version of a link → its lines for the register; `got` — video → (stem, files) of all that is on the disk."""
    stem, line, video = book.stem(home, r), {k: r[k] for k in book.KEYS} | {"src": src(r["link"])}, ident(r["link"])
    stem.parent.mkdir(parents=True, exist_ok=True)
    try:
        if video in got:
            files = [twin(f, got[video][0], stem) for f in got[video][1]]
        elif files := fetch(r["link"], stem):
            got[video] = stem, files
        return [line | {"path": str(f.relative_to(home)), "subs": subs(f)} | facts(f) for f in files] or [line | {"err": "nothing came"}]
    except Exception as e:  # noqa: BLE001 — one closed link must not stop the queue
        return [line | {"err": f"{type(e).__name__}: {e}"[:300]}]


def brief(x: dict) -> str:
    return f"{x['dur'] // 60} хв {x['size'] >> 20} МБ" if "path" in x else "⚠️ " + x["err"][:80]


def work(home: Path, site: str, rows: list[dict], got: dict) -> None:
    for r in rows:
        lines = bring(home, r, got)
        with LOCK:
            book.add(home, lines)
        print(r["group"], r["nick"], r["slot"], f"v{r['v']}", " · ".join(map(brief, lines)), flush=True)
        time.sleep(PAUSE[site])


def get(home: Path, nicks: set[str]) -> None:
    rows, said, got, queues = book.links(home), book.said(home), {}, defaultdict(list)
    if lost := nicks - {r["nick"] for r in rows}:
        print("посилань нема:", ", ".join(sorted(lost)))
    for r in rows:
        if files := book.files(home, said[book.key(r)]):
            got[ident(r["link"])] = book.stem(home, r), [home / x["path"] for x in files]
        elif not nicks or r["nick"] in nicks:
            queues[host(r["link"])].append(r)
    print("скачати: " + (" · ".join(f"{site} {len(q)}" for site, q in queues.items()) or "нема чого — усе на диску"))
    threads = [threading.Thread(target=work, args=(home, site, q, got)) for site, q in queues.items()]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
