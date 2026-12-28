"""bin/videos text — the words of every video: is there a voice at all, then the voices one by one, then what they agree on.
What is there is not made again; a killed run goes on from the video it was at."""
import fcntl
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import ledger
import sidecar
from captions import Busy
from recordings import Rec, chosen, recordings, stems
from textstatus import brief
from voices import Voices

STEPS = ("sound", "youtube", "whisper")
MORE = ("parakeet", "openai")  # by name only: the first takes twice Whisper's time, with the second the voices leave the laptop


@contextmanager
def alone(home: Path) -> Iterator[None]:
    with (home / ".texts.lock").open("w") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("bin/videos text уже працює в іншому вікні")
        yield


def todo(rec: Rec, at: list[Path], steps: list[str], redo: bool) -> list[str]:
    sound = sidecar.sound(at)
    first = ["sound"] if sound is None or (redo and "sound" in steps) else []
    if not first and ledger.mute(sound):
        return []
    return first + [v for v in steps if v != "sound" and (v != "youtube" or rec.youtube) and (redo or sidecar.lines(at, v) is None)]


def work(rec: Rec, at: list[Path], steps: list[str], voices: Voices) -> tuple[dict, dict]:
    """What made each new file, and what went wrong with the rest."""
    made, err = {}, {}
    for step in steps:
        if step == "youtube" and voices.busy or (step != "sound" and ledger.mute(sidecar.sound(at) or {"speech": 0})):
            continue
        try:
            if step == "sound":
                facts, made[step] = voices.sound(rec)
                sidecar.put_sound(at, facts)
            else:
                lines, made[step] = getattr(voices, step)(rec, sidecar.sound(at))
                sidecar.put_lines(at, step, lines)
        except Busy:
            voices.busy = True
            print("  ⏳ YouTube: 429 — субтитрів сьогодні більше не питаю, решта йде далі; повторний запуск спитає знову", flush=True)
        except RuntimeError as e:
            err[step] = str(e)[:300]
    return made, err


def refresh(home: Path, recs: list[Rec], book: dict[str, dict]) -> None:
    """A video known by now under one more name, still waiting, or left without its line by a kill."""
    for r in recs:
        sidecar.spread(at := stems(home, r))
        was = book.get(r.key) or {}
        if was.get("state", "wait") == "wait" or was["paths"] != r.paths or set(was["voices"]) != set(ledger.heard(at)):
            book[r.key] = ledger.line(r, at, was, {}, was.get("err", {}))
    ledger.save(home, book)


def text(home: Path, names: list[str], steps: list[str], limit: int, redo: bool) -> None:
    if wrong := set(steps) - {*STEPS, *MORE}:
        sys.exit(f"нема такого кроку: {', '.join(sorted(wrong))}; є {', '.join((*STEPS, *MORE))}")
    with alone(home):
        every, book, voices = recordings(home), ledger.load(home), Voices(home)
        recs = chosen(every, names)
        refresh(home, every, book)
        jobs = [(r, at, need) for r in recs if (need := todo(r, at := stems(home, r), steps, redo))]
        now = jobs[:limit or None]
        print(f"відео {len(recs)} · до роботи {len(jobs)}" + (f", зараз {len(now)}" if len(now) < len(jobs) else ""), flush=True)
        for i, (r, at, need) in enumerate(now, 1):
            if voices.busy and need == ["youtube"]:
                continue
            start = time.monotonic()
            made, err = work(r, at, need, voices)
            book[r.key] = ledger.line(r, at, book[r.key], made, err)
            ledger.save(home, book)
            print(f"{i}/{len(now)}", brief(book[r.key]), f"· {time.monotonic() - start:.0f} с", flush=True)
