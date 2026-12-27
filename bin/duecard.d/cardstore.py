"""The cards on disk: data/due/<нік>/lab<N>.json and the ledger of them all (git-ignored: names). What a card says of «by the
deadline» is written once — a later run adds what came later and never changes what was."""
import json
from pathlib import Path

import lights
from cardrow import row

HOME = Path(__file__).resolve().parents[2] / "data" / "due"
LEDGER = HOME / "ledger.json"
FROZEN = ("due", "at_due")


def path(nick: str, lab: int) -> Path:
    return HOME / nick / f"lab{lab}.json"


def load(nick: str, lab: int) -> dict | None:
    p = path(nick, lab)
    return json.loads(p.read_text()) if p.exists() else None


def diff(old, new, at: str = "") -> list[str]:
    """Where two values differ: «path: old → new»."""
    if isinstance(old, dict) and isinstance(new, dict):
        return [line for k in sorted({*old, *new}) for line in diff(old.get(k), new.get(k), f"{at}.{k}" if at else k)]
    return [] if old == new else [f"{at}: {json.dumps(old, ensure_ascii=False)} → {json.dumps(new, ensure_ascii=False)}"]


def drift(old: dict | None, new: dict) -> list[str]:
    """What a fresh card would change in the frozen part of the one kept; a card that still waited has nothing frozen."""
    if not old or old.get("at_due") is None:
        return []
    return [line for k in FROZEN for line in diff(old.get(k), new.get(k), k)]


def keep(old: dict, new: dict, lines: list[str]) -> dict:
    """The fresh card with the kept «by the deadline»: the hint is counted anew, the difference stays written in the card."""
    card = new | {k: old[k] for k in FROZEN} | {"drift": lines}
    if agent := card.get("agent"):  # the review answers for the cut that is kept, not for the one a rewritten history leaves
        card["agent"] = agent | {"same": agent["commit"] == (old["at_due"]["code"].get("cut") or {}).get("sha", "")}
    return card | {"hint": lights.of(card)}


def save(card: dict) -> None:
    p = path(card["nick"], card["lab"])
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(card, ensure_ascii=False, indent=1) + "\n")


def ledger() -> dict:
    """Every card on disk as a row — a build of a few students leaves the rest of the ledger whole."""
    cards = [json.loads(p.read_text()) for p in sorted(HOME.glob("*/lab[0-9].json"))]
    src = max((c["src"] for c in cards if c.get("src")), key=lambda s: s["built_at"], default={})
    out = {"src": src, "rows": [row(c) for c in cards]}
    LEDGER.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out
