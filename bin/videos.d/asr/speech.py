"""The sound of a file: its samples, how loud it is, where someone speaks."""
import subprocess

import numpy as np
from faster_whisper.vad import VadOptions, get_speech_timestamps

RATE = 16000
PAUSE = 2000  # ms: a shorter silence is part of the speech


def samples(path: str) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=False)
    if p.returncode and not p.stdout:
        raise RuntimeError(p.stderr.decode()[-200:])
    return np.frombuffer(p.stdout, np.float32)


def pieces(a: np.ndarray, long: int = 60) -> list[list[float]]:
    """The speech cut at pauses into pieces of up to `long` seconds: a cut in the middle of a word makes words up."""
    out = []
    for x in get_speech_timestamps(a, VadOptions(min_silence_duration_ms=300, max_speech_duration_s=long, speech_pad_ms=150)):
        s, e = round(x["start"] / RATE, 2), round(x["end"] / RATE, 2)
        if out and e - out[-1][0] <= long:
            out[-1][1] = e
        else:
            out.append([s, e])
    return out


def db(x: float) -> float:
    return round(20 * float(np.log10(max(x, 2**-15.1))), 1)  # -91 — the floor of 16 bits: a digital silence


def spans(a: np.ndarray) -> list[tuple[int, int]]:
    return [(x["start"], x["end"]) for x in get_speech_timestamps(a, VadOptions(min_silence_duration_ms=PAUSE))]


def sound(a: np.ndarray, said: list[tuple[int, int]]) -> dict:
    speech = sum(e - s for s, e in said) / RATE
    dur = len(a) / RATE
    return {"dur": round(dur, 1), "rms": db(np.sqrt((a**2).mean())) if len(a) else -180.0, "peak": db(np.abs(a).max()) if len(a) else -180.0,
            "speech": round(speech, 1), "share": round(speech / dur, 3) if dur else 0.0, "spans": [[round(s / RATE, 2), round(e / RATE, 2)] for s, e in said]}


class Cut:
    """The speech alone, the pauses taken out: a model that hears silence makes words up. `at` puts a time back."""

    def __init__(self, a: np.ndarray, said: list[tuple[int, int]]):
        self.audio, self.marks, done = np.concatenate([a[s:e] for s, e in said]), [], 0
        for s, e in said:
            self.marks.append((done / RATE, s / RATE))
            done += e - s

    def at(self, t: float) -> float:
        here, there = next((m for m in reversed(self.marks) if m[0] <= t), self.marks[0])
        return round(there + t - here, 2)
