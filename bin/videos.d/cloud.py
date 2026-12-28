"""The voice of OpenAI — asked by name only (--steps openai) and with OPENAI_API_KEY set: the sound leaves the laptop. Its
gpt-transcribe takes the names in the student's code as keywords, but gives no times, so the sound goes to it in pieces cut at
pauses, and a piece is as exact as the times get. $0.0045 a minute (developers.openai.com, 2026-12-28)."""
import os
import subprocess
import sys
import time
from pathlib import Path

import httpx

URL, MODEL = "https://api.openai.com/v1/audio/transcriptions", "gpt-transcribe"
CUT = ["-vn", "-ac", "1", "-ar", "16000", "-f", "flac", "-"]  # a minute is about 1 MB; the limit is 25
TRIES = 4


def piece(video: Path, start: float, end: float) -> bytes:
    return subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(end - start), "-i", str(video), *CUT], check=True, capture_output=True).stdout


def ask(sound: bytes, lang: str, terms: list[str]) -> str:
    key = os.environ.get("OPENAI_API_KEY") or sys.exit("голос openai: у середовищі нема OPENAI_API_KEY")
    form = {"model": MODEL, "languages[]": [lang], "keywords[]": terms}
    for i in range(TRIES):
        r = httpx.post(URL, headers={"Authorization": f"Bearer {key}"}, data=form, files={"file": ("x.flac", sound, "audio/flac")}, timeout=120)
        if r.status_code != 429 and r.status_code < 500:
            break
        time.sleep(5 * 2**i)
    if r.is_error:
        raise RuntimeError(f"openai {r.status_code}: {r.text[:200]}")
    return r.json()["text"].strip()


def line(text: str, start: float, end: float) -> dict:
    """The words laid evenly over the piece: good to a few seconds, enough for a minute-by-minute check."""
    said = text.split()
    step = (end - start) / max(1, len(said))
    return {"start": start, "end": end, "text": text, "words": [[round(start + i * step, 2), round(start + (i + 1) * step, 2), w] for i, w in enumerate(said)]}


def lines(video: Path, pieces: list[list[float]], lang: str, terms: list[str]) -> list[dict]:
    said = ((ask(piece(video, a, b), lang, terms), a, b) for a, b in pieces)
    return [line(text, a, b) for text, a, b in said if text]
