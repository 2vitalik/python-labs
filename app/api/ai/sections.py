"""The outline's Markdown by its sections (T392): a «## Уточни» section cut out — the questions live apart; for step 2 also
the «— не сказано» lines and the headings left with nothing under them."""
import re

HEAD = re.compile(r"^(#+)\s*(.*?)\s*$")
UNSAID = "— не сказано"


def parts(md: str) -> list[list[str]]:
    """A heading with the lines under it; the first part — what stands before any heading."""
    out = [[]]
    for line in md.strip().splitlines():
        if HEAD.match(line):
            out.append([])
        out[-1].append(line)
    return [p for p in out if p]


def depth(part: list[str]) -> int:
    m = HEAD.match(part[0])
    return len(m[1]) if m else 0


def nested(ps: list[list[str]], i: int) -> list[list[str]]:
    """Part i with the parts under its heading: the deeper headings that follow it."""
    j = i + 1
    while depth(ps[i]) and j < len(ps) and depth(ps[j]) > depth(ps[i]):
        j += 1
    return ps[i:j]


def clean(md: str, unsaid: bool = False) -> str:
    """Without a «## Уточни» section; `unsaid` — also without the «— не сказано» lines and the headings left empty."""
    ps = parts(md)
    if unsaid:
        ps = [p for p in ([x for x in p if HEAD.match(x) or UNSAID not in x] for p in ps) if p]
    out, i = [], 0
    while i < len(ps):
        group = nested(ps, i)
        if depth(ps[i]) and HEAD.match(ps[i][0])[2].lower().startswith("уточни"):
            i += len(group)
            continue
        if not unsaid or not depth(ps[i]) or any(x.strip() and not HEAD.match(x) for p in group for x in p):
            out += ps[i]
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
