"""A fellow student's game as another student reads it (T409 Q4 «b», T423). The description and the cards claimed are
samples to learn from; the teacher's word, the proofs, the wallet, the videos and the plan of defense are the owner's and
the teacher's — a test student on another's page is a reader too."""
from passport import coins_of

PROOFS = {"link": "", "code": {}, "shots": [], "status": "claimed", "verdict": ""}
PRIVATE = {"accepted", "coins", "coins_asked", "coins_accepted", "wood_claimed", "wood_accepted", "waiting", "asked", "videos", "defense"}


def game(p: dict) -> dict:
    """The passport without what is not a reader's: every claim plainly claimed and bare of proofs, an empty wallet."""
    return p | {"claims": [c | PROOFS for c in p["claims"]], "coins": coins_of([], []),
                "game": {k: v for k, v in p["game"].items() if k not in PRIVATE}}


def summary(row: dict) -> dict:
    """A row of the students' list: the counts and the cover stay; the coins, the teacher's word and the videos go."""
    return {k: v for k, v in row.items() if k not in PRIVATE}
