"""A card as one flat row: what the ledger keeps, the numbers count and the site's columns show."""
from datetime import datetime

from course import PLANS, day


def kyiv(stamp: str | None) -> str | None:
    return day(datetime.fromisoformat(stamp)).isoformat() if stamp else None


def relit(old: dict | None, new: dict) -> list[str]:
    """The lights a fresh card changes in the one kept: «code look→ok» — what a review, a later commit or a video did."""
    was, now = (old or {}).get("hint") or {}, new["hint"]
    return [f"{k} {was[k]['light']}→{now[k]['light']}" for k in ("code", "demo", "wood") if k in was and k in now and was[k]["light"] != now[k]["light"]]


def row(card: dict) -> dict:
    due, hint = card["due"], card["hint"]
    out = {"nick": card["nick"], "group": card["group"], "lab": card["lab"], "due": due["day"], "extended": due["extended"], "all": hint["all"]}
    if card["at_due"] is None:
        return out
    a, l = card["at_due"], card["later"]
    c, lc, w, lw = a["code"], l["code"], a["wood"], l["wood"]
    said, guess = hint["code"]["by"] == "review", hint["code"].get("guess") or {}
    ready = card["agent"]["ready"] if said else lc.get("ready")  # the review's own first ready commit, when it lights the code
    return out | {
        "days": hint["days"], "flags": hint["flags"], "drift": bool(card.get("drift")),
        "code": hint["code"]["light"], "code_days": hint["code"]["days"], "code_by": hint["code"]["by"],
        "guess": guess.get("light"), "guess_days": guess.get("days"), "rules": (hint["code"].get("rules") or {}).get("light"),
        "rules_days": (hint["code"].get("rules") or {}).get("days"), "clone": c.get("clone", False), "why": c.get("why", ""),
        "k": c.get("k"), "of": len(c["rules"]) if "rules" in c else None, "cut": bool(c.get("cut")), "before": c.get("before"),
        "done": card["agent"]["required"].count("done") if said else None,  # the required tasks the review found done on the cut
        "window": c.get("window"), "after": lc.get("after"), "ready": kyiv((ready or {}).get("at")), "head_k": (lc.get("head") or {}).get("k"),
        "demo": hint["demo"]["light"], "demo_days": hint["demo"]["days"], "demo_day": kyiv(l["demo"]["first"]),
        "wood": hint["wood"]["light"], "wood_days": hint["wood"]["days"], "wood_due": w["wood"], "level": w["level"], "game": w["game"],
        "own": hint["own"], "plan_due": w["plan"], "plan_now": l["plan"], "wood_now": lw["now"],
        **{f"reach_{p}": lw["plans"][p]["day"] for p in PLANS},
        "claims_ok": (a["claims"] or {}).get("ok"), "claims_of": (a["claims"] or {}).get("of"),
        "word": (card.get("word") or {}).get("met"),
    }
