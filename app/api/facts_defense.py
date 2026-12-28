"""A student's defense as facts for the teacher's table (T459): how the last one went — online, at a lesson, by a video or
none yet — when, how many and how long; the turn still in the queue; the way in one word: the fact, else what the queue or the plan
says (`fact: False`). The words are both sites' (T453): online · live · record · none."""
from collections import defaultdict

from core.labs import DEFENSE
from core.models.deadline import LabMark
from core.models.history import when
from core.models.user import User

import defense_queue
from defenses import minutes
from models.defense import Defense
from models.game import Game
from models.queue import QueueDay, QueueTurn
from models.video import Video

KIND = {"online": "online", "live": "live", "video": "record"}  # Defense.kind → the word
PLAN = {"online": "online", "async": "record", "demo": "none"}  # Game.defense → the word; "" — no plan
TALKS = ("online", "live")  # a video defense is a recording watched: its minutes are no talk with the student
SLOTS = ("defense1", "defense2")  # the async defenses: a video with a link is one held (videos.FIXED)


def own_due(mark: LabMark | None) -> dict | None:
    """The async defense moved for this student, or only asked for (/due a, T512); None — the teacher said nothing."""
    return mark and {"until": when(mark.until), "open": mark.open, "asked": mark.asked, "asked_for": mark.asked_for, "reason": mark.reason}


def talks(ended: list[Defense]) -> list[dict]:
    """The defenses that were a talk and have both ends, the oldest first: {at, end, min}."""
    timed = sorted((d for d in ended if d.kind in TALKS and minutes(d) is not None), key=lambda d: d.started_at)
    return [{"at": when(d.started_at), "end": when(d.ended_at), "min": minutes(d)} for d in timed]


def facts(ended: list[Defense], videos: list[Video], turn: dict | None, plan: str) -> dict:
    held = [(d.started_at or d.ended_at, KIND.get(d.kind, d.kind)) for d in ended] + [(v.versions[0]["at"], "record") for v in videos]
    at, kind = max(held, key=lambda h: h[0]) if held else (None, "none")
    tapes = sum(d.kind == "video" for d in ended)  # the teacher's page of a video defense and the video itself are one defense
    way = ({"word": kind, "fact": True, "from": "def"} if held
           else {"word": "online", "fact": False, "from": "queue"} if turn and turn["state"] != "missed"  # a day missed: the plan says
           else {"word": PLAN[plan], "fact": False, "from": "plan"} if plan in PLAN
           else {"word": "none", "fact": False, "from": ""})
    owed = turn if not (held and turn and turn["state"] == "missed") else None  # a day missed is a debt only while no defense is held
    times = talks(ended)
    return {"def": {"kind": kind, "at": when(at), "n": len(ended) - tapes + max(tapes, len(videos)),
                    "time": sum(t["min"] for t in times) if times else None, "times": times}, "queue": owed, "way": way}


async def queued(emails: list[str]) -> dict[str, dict]:
    """email → the student's turn still in the queue — the nearest day ahead, else a day missed: {day, state: waits · goes · missed, at}."""
    turns = await QueueTurn.find({"student": {"$in": emails}}).to_list()
    left = await defense_queue.standing(turns)
    days = {d.id: d.date for d in await QueueDay.find({"_id": {"$in": list({t.day for t in turns})}}).to_list()}
    today, out = defense_queue.today(), {}
    for t in sorted((t for t in turns if t.id in left and t.day in days), key=lambda t: (days[t.day] < today, days[t.day])):
        goes = left[t.id] is not None and left[t.id].started_at is not None
        state = "goes" if goes else "missed" if days[t.day] < today else "waits"
        out.setdefault(t.student, {"day": days[t.day], "state": state, "at": t.at})
    return out


async def of(users: list[User]) -> dict[str, dict]:
    """email → {def: {kind, at, n, time, times}, queue, way: {word, fact, from}} for every student given."""
    emails = [u.email for u in users]
    ended: dict[str, list[Defense]] = defaultdict(list)
    for d in await Defense.find({"student": {"$in": emails}, "ended_at": {"$ne": None}}).to_list():
        ended[d.student].append(d)
    games = {g.owner: g for g in await Game.find({"owner": {"$in": emails}}).to_list()}
    owner = {g.id: g.owner for g in games.values()}
    videos: dict[str, list[Video]] = defaultdict(list)
    for v in await Video.find({"game": {"$in": list(owner)}, "slot": {"$in": SLOTS}, "versions.0": {"$exists": True},
                                "status": {"$ne": "returned"}}).to_list():  # the teacher returned it: no defense, as in scan/gate.py
        videos[owner[v.game]].append(v)
    turns = await queued(emails)
    marks = {m.user: m for m in await LabMark.find({"user": {"$in": emails}, "lab": DEFENSE}).to_list()}
    return {e: facts(ended[e], videos[e], turns.get(e), games[e].defense if e in games else "") | {"defdue": own_due(marks.get(e))} for e in emails}
