"""Is the text a model gave back still the student's own: the same paragraphs, nothing left out, nothing put in."""
import keyword
import re
from difflib import SequenceMatcher

from agree import plain
from names import spoken
from prose import clock, paragraphs, text, words

LIKE, LENGTH = 0.8, (0.9, 1.1)  # of the main voice's words kept; of its length
HEAD = re.compile(r"^\[(\d+:\d\d)\] ", re.MULTILINE)


def check(final: str, main: list[dict], said: dict[str, list[dict]], code: dict[str, list[str]]) -> tuple[str, str]:
    """(why it is not taken, what to look at)"""
    times, asked = HEAD.findall(final), [clock(p[0][0]) for p in paragraphs(main)]
    if times != asked:
        odd = next((f"[{a}] замість [{b}]" for a, b in zip(times, asked) if a != b), "не всі")
        return f"абзаци не ті: {len(times)} замість {len(asked)}, {odd}", ""
    new, old = plain(HEAD.sub("", final).replace("[?]", "")), plain(text(words(main)))
    if not LENGTH[0] <= len(new) / len(old) <= LENGTH[1]:
        return f"слів {len(new)} замість {len(old)}", ""
    if (like := SequenceMatcher(None, new, old, autojunk=False).ratio()) < LIKE:
        return f"від основного голосу лишилось {like:.0%} слів", ""
    listed = {n.lower() for some in code.values() for n in some}
    known = listed | {x for n in listed for x in spoken(n).split()} | {x for v in said.values() for x in plain(text(words(v)))} | set(keyword.kwlist)
    odd = sorted(set(new) - known)
    quoted = {q.lower().strip("()@.") for q in re.findall(r"`([^`]+)`", final)}
    return "", (f"слова основного голосу {like:.0%} · [?] {final.count('[?]')} · назв із коду {len(quoted & listed)}, інших у лапках {len(quoted - listed)} · "
                f"слів, яких нема ні в голосах, ні в коді, {len(odd)}: {', '.join(odd[:25])}")
