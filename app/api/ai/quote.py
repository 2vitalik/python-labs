"""Are these the student's own words (T392)? The model tidies what it quotes — case, punctuation, a filler word dropped —
so a quote is looked for by its words in their order, not byte for byte."""
import math
import re
from difflib import SequenceMatcher

WORD = re.compile(r"[\w'’ʼ]+")
SHARE = 0.7  # of the quote's words must stand in one stretch of the source, in the same order


def words(s: str) -> list[str]:
    return [w.replace("’", "'").replace("ʼ", "'") for w in WORD.findall(str(s).lower())]


def found(quote: str, source: str) -> bool:
    q, src = words(quote), words(source)
    if not q:
        return False
    need, span = math.ceil(len(q) * SHARE), len(q) + len(q) // 2 + 1
    for i in range(max(1, len(src) - len(q) + 1)):
        if src[i] not in q:  # a stretch starts at one of the quote's words
            continue
        blocks = SequenceMatcher(None, q, src[i:i + span], autojunk=False).get_matching_blocks()
        if sum(b.size for b in blocks) >= need:
            return True
    return False
