"""An answer line checked as an attempt (T200): pasted on «Моя лаба» or found in a handed-in notebook — the same rule."""
from datetime import datetime, timezone

from fastapi import HTTPException

from core.labs import utc
from labs_check import parse_line, verdict
from models.lab import LabVariant


def judge(v: LabVariant, line: str) -> tuple[dict, dict]:
    """({name: {ok, why}}, values) of a line of this very variant; anything else — 422 in the student's words."""
    try:
        n, vid, values = parse_line(line)
    except ValueError as e:
        raise HTTPException(422, str(e)) from None
    if (n, vid) != (v.lab, v.vid):
        raise HTTPException(422, f"Це рядок варіанта {vid} лаби {n}, а твій — {v.vid} лаби {v.lab}")
    return verdict(values, v.answers), values


def attempt(v: LabVariant, line: str, at: datetime | None = None) -> tuple[dict, str]:
    """The fields of one more attempt and the note for history: «9/13»; `at` — when the line was handed in, if not now: one
    older than the card's last line (a message brought over later) moves the first time, not what the card says."""
    got, values = judge(v, line)
    at = at or datetime.now(timezone.utc)
    fields = {"attempts": v.attempts + 1, "line_at": min(v.first_line() or at, at, key=utc)}
    if not v.checked_at or utc(at) >= utc(v.checked_at):
        fields |= {"line": line, "values": values, "verdict": got, "checked_at": at}
    return fields, f"{sum(x['ok'] for x in got.values())}/{len(v.answers)}"
