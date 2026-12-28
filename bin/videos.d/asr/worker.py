"""The speech models, in an environment of their own (engine.py starts it): a job per line in, an answer per line out. It
lives as long as its stdin does, so a model is loaded once."""
import json
import sys
from functools import cache
from pathlib import Path

sys.stdout, OUT = sys.stderr, sys.stdout  # whatever a library prints must not land among the answers
sys.path.append(str(Path(__file__).parent))

import parakeet
import whisper
from speech import Cut, pieces, samples, sound, spans


@cache
def heard(path: str) -> tuple:
    a = samples(path)
    return a, spans(a)


def look(job: dict) -> dict:
    a, said = heard(job["path"])
    return sound(a, said) | (whisper.language(Cut(a, said).audio) if said else {"lang": None, "sure": 0.0})


def say(job: dict) -> dict:
    a, said = heard(job["path"])
    return {"lines": whisper.lines(Cut(a, said), job["lang"]) if said else []}


def say_too(job: dict) -> dict:
    return {"lines": parakeet.lines(job["path"], job["terms"])}


JOBS = {"sound": look, "whisper": say, "parakeet": say_too, "pieces": lambda job: {"pieces": pieces(heard(job["path"])[0])}}

for line in sys.stdin:
    job = json.loads(line)
    if heard.cache_info().currsize > 1:  # half an hour of samples is 120 MB
        heard.cache_clear()
    try:
        answer = JOBS[job["do"]](job)
    except Exception as e:  # noqa: BLE001 — one broken file must not stop the queue
        answer = {"err": f"{type(e).__name__}: {e}"[:300]}
    print(json.dumps(answer, ensure_ascii=False), file=OUT, flush=True)
