"""Coins → a grade, as the page «Бали» announces it (grading T395). Coins double from kind to kind, so a wallet is one
number in the cheapest of them — ☘️. The scale is bands: within a band a grade point costs one coin of the band's kind
(50–60 — 🌳 … 96–100 — 👑), so every next band is twice as dear. Who sees the grade is the site's `GRADE_SCALE`."""
WOOD = {"wood": 1, "tin": 2, "bronze": 4, "silver": 8, "gold": 16, "crown": 32}
BANDS = [(50, "tin"), (60, "bronze"), (75, "silver"), (90, "gold"), (96, "crown")]  # from this grade on a point costs one such coin
TOP = 100
GOLD = {"over": 85, "cards": 4}  # the part of a grade over 85 counts by the gold cards: none — nothing of it, four — all
LABS = 4  # the labs the term's coins are spread over: by the deadline of lab k a wallet «in pace» holds k/4 of them (pace.py)
SINCE = 3  # the pace is measured from this lab's deadline on: the cards came to the site before it, not earlier (T398)
# how the student defends → the band of grades it opens, the page «Бали» #defense; a deadline wants k/4 of the band's floor (T423)
DEFENSE = {"demo": (60, 69), "async": (70, 79), "online": (80, TOP)}


def points() -> list[tuple[int, int]]:
    """The scale as (☘️, grade) points, straight lines between them."""
    out, w = [], 0
    for (g, coin), g1 in zip(BANDS, [g for g, _ in BANDS[1:]] + [TOP]):
        out.append((w, g))
        w += (g1 - g) * WOOD[coin]
    return out + [(w, TOP)]


SCALE = points()  # (0, 50) · (20, 60) · (80, 75) · (200, 90) · (296, 96) · (424, 100)


def wood(coins: dict) -> float:
    """A wallet {coin: amount} in ☘️."""
    return round(sum(n * WOOD.get(c, 0) for c, n in coins.items()), 1)


def gold(coins: dict) -> int:
    """How many gold cards a wallet holds: what opens the part of a grade over 85."""
    return int(coins.get("gold", 0) + coins.get("crown", 0))


def grade(w: float, golden: int = GOLD["cards"]) -> float:
    """What ☘️ give by the scale; under 60 it is not a grade yet."""
    g = next((g0 + (g1 - g0) * (w - w0) / (w1 - w0) for (w0, g0), (w1, g1) in zip(SCALE, SCALE[1:]) if w < w1), TOP)
    over = GOLD["over"]
    return g if g <= over else over + (g - over) * min(golden, GOLD["cards"]) / GOLD["cards"]
