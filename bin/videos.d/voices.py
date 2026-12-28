"""One voice on one video → its lines and what made them."""
import time
from pathlib import Path

import captions
from engine import MADE, Engine
from names import names, spoken
from recordings import Rec

REPOS = Path(__file__).resolve().parents[2] / "data" / "repos"
KINDS = ("class", "def", "call", "file")  # of the names in the code — the ones said aloud
SHORT = 3  # letters: shorter ones would push ordinary words out
BREATH = 6  # seconds between two questions to YouTube


def terms(rec: Rec) -> list[str]:
    found = names(REPOS / rec.rows[0]["group"] / rec.rows[0]["nick"])
    return sorted({spoken(x) for k in KINDS for x in found[k] if len(x) > SHORT})


class Voices:
    def __init__(self, home: Path):
        self.home, self.engine, self.asked, self.busy = home, Engine(), 0.0, False

    def sound(self, rec: Rec) -> tuple[dict, str]:
        return self.engine.ask("sound", self.home / rec.paths[0]), MADE["sound"]

    def youtube(self, rec: Rec, sound: dict) -> tuple[list[dict], str]:
        time.sleep(max(0, self.asked + BREATH - time.monotonic()))
        try:
            return captions.captions(rec.youtube)
        finally:
            self.asked = time.monotonic()

    def whisper(self, rec: Rec, sound: dict) -> tuple[list[dict], str]:
        return self.engine.ask("whisper", self.home / rec.paths[0], lang=sound["lang"])["lines"], MADE["whisper"]

    def parakeet(self, rec: Rec, sound: dict) -> tuple[list[dict], str]:
        said = terms(rec)
        return self.engine.ask("parakeet", self.home / rec.paths[0], terms=said)["lines"], f"{MADE['parakeet']}, слів коду {len(said)}"

    def openai(self, rec: Rec, sound: dict) -> tuple[list[dict], str]:
        import cloud
        video = self.home / rec.paths[0]
        return cloud.lines(video, self.engine.ask("pieces", video)["pieces"], sound["lang"], terms(rec)), cloud.MODEL
