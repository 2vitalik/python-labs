"""The outline's Markdown by its sections (T392): a «## Уточни» section is cut out — the questions live apart. The «— не
сказано» lines stay: such a line often carries what the student did say, step 2 proposes it and leaves the gap."""
import re

HEAD = re.compile(r"^(#+)\s*(.*?)\s*$")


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


def clean(md: str) -> str:
    """Without a «## Уточни» section and the deeper headings under it."""
    out, cut = [], 0  # cut — the depth of the «Уточни» heading being skipped; 0 — none
    for p in parts(md):
        if cut and depth(p) > cut:
            continue
        cut = depth(p) if depth(p) and HEAD.match(p[0])[2].lower().startswith("уточни") else 0
        if not cut:
            out += p
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
