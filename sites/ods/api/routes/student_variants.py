"""The site's part of a student's row in /students and /table (T352, T354): the card of each lab, the answers, the notebook,
the defence and its day, the recording, the grade hint and the teacher's points; how the last version came, how late (T455)."""
from core.models.user import User
from core.routes import students
from lab_late import lateness
from models.lab import LabVariant

KEYS = ("vid", "ok", "total", "attempts", "checked_at", "line_at", "notebook", "points", "note", "assigned_at", "way", "defended", "defended_at",
        "stars", "files", "video")


def via(file: dict | None) -> str | None:
    """How the last version came: brought over from Telegram by the teacher, or handed in on the site."""
    return file and ("telegram" if file.get("via") == "telegram" else "site")


async def variants(users: list[User]) -> dict:
    """Lab n → the student's card as the teacher's table reads it (LabVariant.row); {} — no card taken yet."""
    out = {u.email: {"variants": {}} for u in users}
    cards = await LabVariant.find({"student": {"$in": list(out)}}).to_list()
    late = await lateness(users, cards)
    for v in cards:
        row = v.row()
        own = ((row["count"] or {}).get("stars") or [None])[0]  # the stars that count: the teacher's word, else the file's
        out[v.student]["variants"][str(v.lab)] = {k: row[k] for k in KEYS} | late[(v.student, v.lab)] | {
            "file_at": (row["file"] or {}).get("at"), "via": via(row["file"]), "work": row["grade"]["work"], "hint": row["grade"]["hint"],
            "stars": own if v.stars is None else v.stars, "stars_file": v.stars is None and own is not None}
    return out


students.TEACHER.append(variants)  # points, the teacher's note, the notebook and the hint are not for fellow students
