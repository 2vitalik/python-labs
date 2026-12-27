"""A student's own deadline of a lab — the common one or the teacher's extension, the later of the two (core/labs.py) — and
what is known of the extension: when it was written down, before the common deadline or after it."""
from datetime import UTC, datetime

from core.labs import due_for, effective
from course import day, iso


def moment(x) -> datetime | None:
    """A date of a history row: Mongo's own, or the text an older row kept."""
    t = datetime.fromisoformat(x) if isinstance(x, str) else x
    return t.replace(tzinfo=UTC) if t and not t.tzinfo else t


def extension(base, mark, common) -> dict | None:
    if not (mark and (mark.until or mark.open or mark.asked)):
        return None
    rows = base.moved.get(mark.id, [])
    given = next((h["at"] for h in reversed(rows) if moment(h["changes"]["until"].get("new")) == mark.until), None)
    first = rows[0]["at"] if rows else None
    return {"until": iso(mark.until), "open": bool(mark.open), "asked": bool(mark.asked), "asked_for": mark.asked_for or "",
            "first_at": iso(first), "given_at": iso(given),
            "late": bool(first and common and first > common.at),  # nothing was written down before the common deadline
            "retro": bool(given and mark.until and given > mark.until)}  # written down after its own date had passed


def own(base, user: dict, lab: int) -> dict:
    common, mark = due_for(base.deadlines, lab, user.get("group") or ""), base.marks.get((user["email"], lab))
    due = None if mark and mark.open else effective(mark, common)  # moved with no date — not passed yet
    return {"own": iso(due), "day": day(due).isoformat() if due else None, "common": iso(common.at) if common else None,
            "extended": bool(due and common and due > common.at), "ext": extension(base, mark, common)}
