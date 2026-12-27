"""The hint of a card: a light per criterion and one for the three — ok · late N days · no · look (cannot tell); the flags
worth a look — cardflags.py. Nothing here is applied by itself: the last word is the teacher's (lab_marks.met)."""
from cardflags import flags
from course import slipped

ALMOST = {"almost": True}  # the flag 🧩 goes with it


def light(kind: str, days: int | None = None, by: str = "fact", **more) -> dict:
    return {"light": kind, "days": days, "by": by, **more}


def almost(words: list[str]) -> bool:
    """Three of the four required done and the fourth begun: a doubt, settled for the student (T502 Q4, the teacher's word)."""
    return len(words) == 4 and words.count("done") == 3 and "none" not in words


def code(c: dict, l: dict, agent: dict | None, due: str) -> dict:
    """The agent's review of the same cut, when there is one; the rules' answer goes along as `rules`."""
    rules = by_rules(c, l)
    if not agent or not agent["same"]:
        return rules
    late = agent["late"]
    if agent["verdict"] == "done" or late == 0 or slipped((agent["ready"] or {}).get("at"), due):
        mine = light("ok", 0, "review")
    elif almost(agent["required"]):
        mine = light("ok", 0, "review", **ALMOST)
    elif late:
        mine = light("late", late, "review")
    elif almost(agent["head_required"]):  # three of four came after the deadline: when — the review does not say
        mine = light("look", None, "review", **ALMOST)
    else:
        mine = light("no", None, "review")
    return mine | {"rules": rules.get("guess") or {"light": rules["light"], "days": rules["days"]}}


def by_rules(c: dict, l: dict) -> dict:
    """By the rules alone «all found» is as good as read (T500, the calibration); «not all found» is wrong too often to call
    it a miss — such a card waits for the agent's review, the rules' own answer goes along as a guess."""
    if not c.get("clone"):
        return light("no" if c.get("why") in ("norepo", "empty") else "look")
    if c.get("error"):
        return light("look")
    if c["k"] == len(c["rules"]):
        return light("ok", 0, "rules")
    guess = ("late", l["late"]) if l.get("ready") else ("no", None)
    if not c["cut"]:  # nothing on GitHub by the deadline: late or never, not «on time»
        return light(*guess, "rules")
    return light("look", None, "rules", guess={"light": guess[0], "days": guess[1]})


def demo(d: dict, l: dict, due: str) -> dict:
    if l["need"] == "skip" or d["on_time"] or slipped(l["first"], due):  # the teacher's «не треба» stands for the video
        return light("ok", 0)
    return light("late", l["late"]) if l["first"] else light("no")


def wood(l: dict, own: str) -> dict:
    p = l["plans"][own]
    return light("ok", 0) if p["on_due"] else light("late", p["late"]) if p["day"] else light("no")


def of(card: dict) -> dict:
    a, l = card["at_due"], card["later"]
    own, due = l["defense"]["own"], card["due"]["own"]
    three = {"code": code(a["code"], l["code"], card.get("agent"), due), "demo": demo(a["demo"], l["demo"], due), "wood": wood(l["wood"], own)}
    kinds = [v["light"] for v in three.values()]
    total = next(k for k in ("no", "look", "late", "ok") if k in kinds)
    days = max(v["days"] for v in three.values() if v["light"] == "late") if total == "late" else None
    return {**three, "all": total, "days": days, "own": own, "flags": flags(card, three)}
