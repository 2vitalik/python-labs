"""The demo of a lab: the first link counts (videos.py) — a later version does not undo it; the teacher's «не треба» stands
for it. And the defense a student went to, as a fact (T499 Q2): the level whose ☘️ the deadlines want of them."""
from course import iso, late

LIVE = {"online", "live"}  # face to face: 🟢
TAPES = ("defense1", "defense2")  # an async defense is its video: 🔵
WRONG = {3: ("demo4", *TAPES), 4: TAPES}  # the rows a lab's demo may have been put in by mistake; an older demo is not one


def first(v: dict | None):
    return v["versions"][0]["at"] if v and v.get("versions") else None


def demo(videos: dict, lab: int, due) -> tuple[dict, dict]:
    """(by the deadline, later). `other` — the game's other video rows that had a link by then: a demo put in a wrong row."""
    v = videos.get(f"demo{lab}")
    at = first(v)
    on_time = bool(at and at <= due)
    other = sorted(s for s in WRONG[lab] if (t := first(videos.get(s))) and t <= due)
    return ({"on_time": on_time, "at": iso(at) if on_time else None, "other": [] if on_time else other},
            {"first": iso(at), "late": late(at, due) if at else None, "need": (v or {}).get("need", ""), "why": (v or {}).get("why", "")})


def defended(defenses: list[dict], videos: dict) -> dict:
    """The highest defense held: online or at a lesson — online, a video — async, none — a demo alone."""
    live = [d for d in defenses if d.get("kind") in LIVE]
    tapes = [s for s in TAPES if first(videos.get(s))] + [d for d in defenses if d.get("kind") == "video"]
    return {"own": "online" if live else "async" if tapes else "demo", "live": len(live), "tapes": len(tapes)}
