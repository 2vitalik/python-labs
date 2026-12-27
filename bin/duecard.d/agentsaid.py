"""What the agent's review of the lab (data/reviews/<нік>/lab<N>.md, T501) says of the same cut — the required tasks read by
a model: with it the code's light is the review's; the rules' answer stays beside it, to count where the two part."""
import json
from datetime import UTC, datetime
from pathlib import Path

from course import iso, late

HOME = Path(__file__).resolve().parents[2] / "data" / "reviews"


def read(nick: str, lab: int) -> tuple[dict, dict] | None:
    """(the header between the --- lines, the profile beside the report)."""
    file = HOME / nick / f"lab{lab}.md"
    text = file.read_text() if file.is_file() else ""
    if not text.startswith("---\n"):
        return None
    head = {k.strip(): v.strip().strip('"') for k, _, v in (line.partition(":") for line in text[4:].partition("\n---\n")[0].splitlines())}
    profile = file.with_suffix(".profile.json")
    return head, json.loads(profile.read_text()) if profile.is_file() else {}


def said(nick: str, lab: int, cut: dict | None, due: datetime) -> dict | None:
    """`same` — the review read the very commit the card cut; `ready` — the first later commit with all the required done."""
    if not (found := read(nick, lab)):
        return None
    head, profile = found
    done = profile.get("done_at") or {}
    at = datetime.fromisoformat(done["at"]) if done.get("at") else None
    at = at.replace(tzinfo=UTC) if at and not at.tzinfo else at
    return {"same": head.get("commit", "") == (cut or {}).get("sha", ""), "commit": head.get("commit", ""), "verdict": head.get("verdict", ""),
            "required": head.get("required", "").split(), "head_required": profile.get("head_required") or [],
            "kind": head.get("kind", ""), "head_verdict": head.get("head_verdict", ""),
            "ready": {"sha": done.get("sha", ""), "at": iso(at)} if at else None, "late": late(at, due) if at else None,
            "confidence": profile.get("confidence", ""), "dates": (profile.get("process") or {}).get("dates", "")}
