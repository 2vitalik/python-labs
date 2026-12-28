"""The words of a voice → paragraphs to read, each with the time it starts at."""

PAUSE = 2.0  # seconds of silence that end a paragraph
FULL, LONG = 30, 50  # seconds: past the first it ends with a sentence, past the second — anywhere


def clock(t: float) -> str:
    return f"{int(t) // 60}:{int(t) % 60:02}"


def words(lines: list[dict]) -> list[list]:
    return [w for x in lines for w in x["words"]]


def paragraphs(lines: list[dict]) -> list[list[list]]:
    out = []
    for w in words(lines):
        now = out[-1] if out else None
        last = now and w[0] - now[0][0]
        if not now or w[0] - now[-1][1] > PAUSE or last > LONG or (last > FULL and now[-1][2][-1] in ".!?…"):
            out.append([])
        out[-1].append(w)
    return out


def text(some: list[list]) -> str:
    return " ".join(w[2] for w in some)


def doubtful(p: list[list], low: list[int]) -> bool:
    return any(int(p[0][0] // 60) <= m <= int(p[-1][0] // 60) for m in low)


def prose(lines: list[dict], low: list[int]) -> str:
    """⚠️ — the voices part in this minute: listen."""
    return "\n\n".join(f"[{clock(p[0][0])}]{' ⚠️' if doubtful(p, low) else ''} {text(p)}" for p in paragraphs(lines)) + "\n"
