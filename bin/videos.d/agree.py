"""Do two voices say the same: over all, and minute by minute — where they part, the words are to be listened to."""
import re
from collections import Counter
from difflib import SequenceMatcher

FILLERS = {"е", "ее", "м", "мм", "а", "ну", "э", "гм"}
FEW = 8  # words in a minute: fewer say nothing about it


def plain(text: str) -> list[str]:
    return [w for w in re.findall(r"[\w']+", re.sub(r"[ʼ’‘`ʹ]", "'", text.lower())) if w not in FILLERS]


def tokens(lines: list[dict]) -> list[tuple[str, int]]:
    """(word, its minute)"""
    return [(x, int(w[0] // 60)) for r in lines for w in r["words"] for x in plain(w[2])]


def agree(a: list[dict], b: list[dict]) -> tuple[float, dict[int, float]]:
    """The share of `b`'s words that `a` has too, in the same order; and by minute — of the longer of the two."""
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return 0.0, {}
    same = SequenceMatcher(None, [w for w, _ in ta], [w for w, _ in tb], autojunk=False).get_matching_blocks()
    na, nb = Counter(m for _, m in ta), Counter(m for _, m in tb)
    hits = Counter(ta[s.a + i][1] for s in same for i in range(s.size))
    minutes = {m: round(min(1.0, hits[m] / max(na[m], nb[m])), 2) for m in sorted(na | nb) if max(na[m], nb[m]) >= FEW}
    return round(sum(s.size for s in same) / len(tb), 3), minutes
