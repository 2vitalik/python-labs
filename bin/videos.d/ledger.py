"""data/videos/texts.jsonl — a line per video of what is known of its words: made of the files beside it (sidecar.py), so a
killed run cannot put it wrong for long."""
import json
from datetime import datetime
from pathlib import Path

import sidecar
from agree import agree
from prose import prose, words
from recordings import Rec

BOOK = "texts.jsonl"
VOICES = ("youtube", "openai", "whisper", "parakeet")  # whose text is the main one: the first that heard enough
MUTE = 3  # seconds of speech: fewer are a click or a cough
LOW = 0.7  # of a minute's words in common; where both hear well it is 0.77 and more


def load(home: Path) -> dict[str, dict]:
    f = home / BOOK
    return {r["key"]: r for r in map(json.loads, f.open())} if f.exists() else {}


def save(home: Path, lines: dict[str, dict]) -> None:
    tmp = home / f".{BOOK}.tmp"
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in lines.values()))
    tmp.replace(home / BOOK)


def mute(sound: dict) -> bool:
    return sound["speech"] < MUTE


def heard(stems: list[Path]) -> dict[str, list[dict]]:
    return {v: x for v in VOICES if (x := sidecar.lines(stems, v)) is not None}


def compare(said: dict[str, list[dict]]) -> dict:
    """The main voice, how much of each other it bears out, and the minutes where none of them bears it out."""
    n = {v: len(words(x)) for v, x in said.items()}
    if not any(n.values()):
        return {"voices": n, "main": None, "match": {}, "low": []}
    main = next(v for v in VOICES if n.get(v, 0) * 2 > max(n.values()))
    met = {v: agree(said[main], x) for v, x in said.items() if v != main and x}
    best = {m: max(by.get(m, 0) for _, by in met.values()) for m in {m for _, by in met.values() for m in by}}
    return {"voices": n, "main": main, "match": {v: share for v, (share, _) in met.items()}, "low": sorted(m for m, x in best.items() if x < LOW)}


def state(sound: dict | None, said: dict, seen: dict, err: dict) -> str:
    if sound and (mute(sound) or ("whisper" in said and not seen["main"])):
        return "mute"
    if not seen["main"]:
        return "err" if err else "wait"
    return "listen" if seen["low"] or max(seen["match"].values(), default=1) < LOW else "ok"


def line(rec: Rec, stems: list[Path], was: dict, made: dict, err: dict) -> dict:
    sound, said = sidecar.sound(stems), heard(stems)
    seen = compare(said)
    if seen["main"] and (text := prose(said[seen["main"]], seen["low"])) != sidecar.get(stems, ".txt"):
        sidecar.put(stems, ".txt", text)
    final = sidecar.get(stems, ".md")
    return {"key": rec.key, "kind": rec.kind, "paths": rec.paths, "state": state(sound, said, seen, err),
            **{k: (sound or {}).get(k) for k in ("dur", "rms", "speech", "share", "lang", "sure")}, **seen,
            "doubts": None if final is None else final.count("[?]"), "err": err, "made": was.get("made", {}) | made, "at": datetime.now().astimezone().isoformat(timespec="seconds")}
