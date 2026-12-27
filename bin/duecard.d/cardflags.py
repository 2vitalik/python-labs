"""What on a card is worth the teacher's look before the hint is believed: each flag — one doubt, named in sitefields.FLAG."""
from datetime import datetime, timedelta

from course import PLANS

SLOW = timedelta(hours=24)  # a cut the site first saw this long after the deadline: pushed late, or dated back
SLIP = timedelta(hours=1)  # as core/due_case.py: a clock or a slow push


def differ(c: dict, l: dict, agent: dict, light: dict) -> bool:
    """The rules and the review part where it matters: done by the review on a cut where the rules see next to nothing
    (code in an archive, in a folder they skip) — or all found by the rules on a commit earlier than the review's."""
    if light["by"] != "review":
        return False
    if light["light"] == "ok":
        return c.get("k") is not None and c["k"] <= 1
    mine, theirs = l.get("late"), agent.get("late")
    return mine is not None and (theirs is None or mine < theirs)


def flags(card: dict, three: dict) -> list[str]:
    due, a, l, agent = card["due"], card["at_due"], card["later"], card.get("agent") or {}
    c, w, lw, at = a["code"], a["wood"], l["wood"], datetime.fromisoformat(card["due"]["own"])
    seen, repo = ((datetime.fromisoformat(x) if x else None) for x in ((c.get("cut") or {}).get("seen"), c.get("repo_seen")))
    aim = max(w["plan"] or "demo", l["plan"] or "demo", key=PLANS.index)  # the highest defense the student ever meant
    ready = (agent.get("ready") if three["code"]["by"] == "review" else l["code"].get("ready")) or {}
    came = [x for k, x in (("code", ready.get("at")), ("demo", l["demo"]["first"])) if three[k]["light"] == "late" and x]
    ahead = any(b["k"] > c.get("k", 0) for b in c.get("side") or [])  # another branch held more of the lab by the deadline
    return [f for f, on in (
        ("slip", any(datetime.fromisoformat(x) - at <= SLIP for x in came)),  # within the hour after: the site's «на хвилини пізніше»
        ("price", lw["now"] is not None and lw["now_level"] != w["level"]),  # today's prices give another level than the page did
        ("aim", PLANS.index(aim) > PLANS.index(l["defense"]["own"]) and not lw["plans"][aim]["on_due"]),  # going higher would miss it
        ("side", ahead and three["code"]["light"] != "ok"),
        ("differ", differ(c, l["code"], agent, three["code"])),
        ("repo_late", bool(repo and repo > at)),  # the site saw the repository only after the deadline
        ("seen", bool(seen and seen - at > SLOW and not (repo and repo > at))),
        ("ext_late", bool(due["extended"] and due["ext"]["late"])),  # the extension was written down after the common deadline
        ("stale", bool(c.get("clone")) and not l["code"].get("access", True)),  # no access now: read off an older clone
        ("video", bool(a["demo"]["other"])),  # no demo by the deadline, but another video row had a link
        ("broken", bool(c.get("broken"))),  # files of the cut that do not parse: the rules see nothing in them
        ("recut", bool(agent) and not agent["same"]),  # the review read another commit than the card's cut
        ("dates", agent.get("dates") == "suspect"),  # the review: the commits' dates look set by hand
        ("unsure", agent.get("confidence") == "low"),
        ("error", bool(c.get("error"))),
    ) if on]
