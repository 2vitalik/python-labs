"""What became of every video a student has a link for: by the latest version of the link and the register's word on it."""
import re
from pathlib import Path

import book
from source import ident

WHY = {"closed": ("доступ закрито", "🔒"), "private": ("приватне на YouTube", "🙈"), "gone": ("видалено", "🗑"),
       "nolink": ("не посилання на відео", "❓"), "wait": ("ще не пробували", "⏳"), "other": ("інша помилка", "⚠️")}
ERRORS = ((r"try again later|rate-limited|Sign in to confirm|format is not available", "other"),  # YouTube's mood, not the video: worth another try
          (r"Private video|is private", "private"), (r"Error 40[13]", "closed"), (r"Unsupported URL", "nolink"),
          (r"Error 404|Video unavailable|not available|no longer available|removed", "gone"))


def why(line: dict) -> str:
    found = next((w for sign, w in ERRORS if re.search(sign, line["err"])), "other")
    return "other" if found == "closed" and line["src"] == "yt" else found  # YouTube's 403 is a broken download


def look(home: Path, r: dict, lines: list[dict]) -> dict:
    files = book.files(home, lines)
    state = "ok" if files else "no" if lines and "err" in lines[-1] else "wait"
    return r | {"state": state, "files": files, "why": why(lines[-1]) if state == "no" else "wait" if state == "wait" else ""}


def rows(home: Path) -> list[dict]:
    """A row per student × slot: the latest version of its link, `state` (ok · no · wait), `why` not, `files`."""
    said, last = book.said(home), {}
    for r in book.links(home):
        if r["v"] == r["of"]:
            last[r["nick"], r["slot"]] = look(home, r, said[book.key(r)])
    return list(last.values())


def kind(slot: str) -> str:
    """demo3 → demo, gold:<card> → gold."""
    return slot.split(":")[0].rstrip("0123456789")


def files(some: list[dict]) -> list[dict]:
    """The files of these rows, a video once — given under two rows, or both in a folder and by its own link."""
    videos = {(r["nick"], ident(r["link"])): r["files"] for r in some if r["state"] == "ok"}
    return list({(nick, x["size"]): x for (nick, _), those in videos.items() for x in those}.values())


def minutes(some: list[dict]) -> int | None:
    came = files(some)
    return max(1, round(sum(x["dur"] for x in came) / 60)) if came else None
