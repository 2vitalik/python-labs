"""Parakeet TDT v3 on the Mac's GPU (MLX): a second voice of another kin than Whisper. Unlike Whisper it takes a dictionary —
the names in the student's code — for the whole length of a video, and says more of the terms right for it (T524)."""
from functools import cache

from parakeet_mlx import Beam, DecodingConfig, boost, from_pretrained

MODEL = "mlx-community/parakeet-tdt-0.6b-v3"
WEIGHT = 4.0  # log-probability a word of the dictionary is given ahead
CHUNK, OVERLAP = 120, 15  # seconds


@cache
def model():
    return from_pretrained(MODEL)


def config(terms: list[str]) -> DecodingConfig:
    if not terms:
        return DecodingConfig()
    ahead = boost.words(dict.fromkeys(terms, WEIGHT))
    return DecodingConfig(decoding=Beam(booster=boost.lift(boost.prebind(str.lower, ahead), model().vocabulary)))


def lines(path: str, terms: list[str]) -> list[dict]:
    out = []
    for s in model().transcribe(path, decoding_config=config(terms), chunk_duration=CHUNK, overlap_duration=OVERLAP).sentences:
        words = []
        for t in s.tokens:
            if t.text.startswith(" ") or not words:
                words.append([round(t.start, 2), round(t.end, 2), t.text.strip()])
            else:
                words[-1][1:3] = round(t.end, 2), words[-1][2] + t.text
        out.append({"start": words[0][0], "end": words[-1][1], "text": s.text.strip(), "words": [w for w in words if w[2]]})
    return out
