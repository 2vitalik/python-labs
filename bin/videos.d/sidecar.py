"""The files about a video beside it, under the same name: <імʼя>.sound.json, .<голос>.jsonl, .txt, .md. A video under
several names has them under each — hard links to one."""
import json
import os
from pathlib import Path

SUFFIXES = (".sound.json", ".youtube.jsonl", ".whisper.jsonl", ".parakeet.jsonl", ".openai.jsonl", ".txt", ".md")


def beside(stem: Path, suffix: str) -> Path:
    return stem.with_name(stem.name + suffix)  # not with_suffix: a card's name may have a dot


def link(have: Path, to: Path) -> None:
    tmp = to.with_name(f".{to.name}.tmp")
    tmp.unlink(missing_ok=True)
    os.link(have, tmp)
    tmp.replace(to)


def put(stems: list[Path], suffix: str, text: str) -> None:
    """Whole or not at all: what a killed run leaves behind is never taken for a result."""
    first = beside(stems[0], suffix)
    tmp = first.with_name(f".{first.name}.tmp")
    tmp.write_text(text)
    tmp.replace(first)
    for s in stems[1:]:
        link(first, beside(s, suffix))


def get(stems: list[Path], suffix: str) -> str | None:
    return next((f.read_text() for s in stems if (f := beside(s, suffix)).exists()), None)


def spread(stems: list[Path]) -> None:
    """A video given under one more name since: what is known of it goes there too."""
    for suffix in SUFFIXES:
        files = [beside(s, suffix) for s in stems]
        if have := next((f for f in files if f.exists()), None):
            for f in files:
                if not f.exists():
                    link(have, f)


def put_lines(stems: list[Path], voice: str, lines: list[dict]) -> None:
    put(stems, f".{voice}.jsonl", "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lines))


def lines(stems: list[Path], voice: str) -> list[dict] | None:
    """None — never asked; [] — asked, and it heard no words."""
    text = get(stems, f".{voice}.jsonl")
    return None if text is None else [json.loads(x) for x in text.splitlines()]


def put_sound(stems: list[Path], facts: dict) -> None:
    put(stems, ".sound.json", json.dumps(facts) + "\n")


def sound(stems: list[Path]) -> dict | None:
    return json.loads(text) if (text := get(stems, ".sound.json")) else None
