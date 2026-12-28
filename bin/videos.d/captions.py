"""The voice of YouTube: the track its own recogniser made, not a translation of it — with the time of every word."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from fetch import ENV, YT

ASK = ["--skip-download", "--no-playlist", "--write-auto-subs", "--sub-langs", ".*-orig", "--sub-format", "json3"]
GAP = 1.5  # seconds of silence that end a line
LONG = 12  # seconds a line may last: YouTube gives no sentences


class Busy(Exception):
    """429: YouTube wants no more questions today."""


def words(j: dict) -> list[list]:
    """[start, end, word]; its marks — [музика] and the like — are no words."""
    out = []
    for e in j["events"]:
        for s in e.get("segs", []):
            if text := re.sub(r"\[[^\]]*\]|>>", " ", s["utf8"]).strip():
                at = (e["tStartMs"] + s.get("tOffsetMs", 0)) / 1000
                out.append([at, at, text])
    for w, after in zip(out, [*out[1:], None]):
        w[1] = round(min(w[0] + 1, after[0]) if after else w[0] + 0.5, 2)
    return out


def lines(said: list[list]) -> list[dict]:
    rows = []
    for w in said:
        if not rows or w[0] - rows[-1][-1][1] > GAP or w[0] - rows[-1][0][0] > LONG:
            rows.append([])
        rows[-1].append(w)
    return [{"start": r[0][0], "end": r[-1][1], "text": " ".join(w[2] for w in r), "words": r} for r in rows]


def captions(link: str) -> tuple[list[dict], str]:
    """The lines and the track they are of; no lines — YouTube heard no speech there."""
    with tempfile.TemporaryDirectory() as tmp:
        p = subprocess.run([*YT, *ASK, "-o", f"{tmp}/x.%(ext)s", link], check=False, capture_output=True, text=True, env=ENV)
        if re.search(r"HTTP Error 429|Too Many Requests|not a bot", p.stderr):
            raise Busy(p.stderr[-200:])
        if files := sorted(Path(tmp).glob("*.json3")):
            return lines(words(json.loads(files[0].read_text()))), files[0].name.split(".")[1]
        if p.returncode:
            raise RuntimeError(next((x for x in p.stderr.splitlines() if x.startswith("ERROR")), p.stderr[-200:])[:300])
    return [], "нема"
