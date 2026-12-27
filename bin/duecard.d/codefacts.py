"""The code by a deadline: the clone's log around it, the cut, the lab's required tasks as the scan's rules find them on the
cut — and the first later commit where all of them are there. No model: a rule may miss what is done and take what is not."""
from datetime import datetime

import gitcut
from core import repos as git
from course import REQUIRED, iso, late

from scan.judge_code import clone


def missing(user: dict, repo: dict | None) -> str:
    """Why there is nothing to read: no link · an empty repository · no access · no clone on this machine."""
    if not user.get("github"):
        return "norepo"
    if repo and repo.get("error") == git.EMPTY:
        return "empty"
    return "noaccess" if repo and not repo.get("ok") else "noclone"


def required(states: dict, lab: int) -> dict:
    mine = {t: states.get(t, ["none", ""]) for t in REQUIRED[lab]}
    return {"rules": {t: s for t, (s, _) in mine.items()}, "k": sum(s == "full" for s, _ in mine.values()),
            "notes": {t: n for t, (s, n) in mine.items() if s != "full" and n}}


def first_ready(ok, after: list[dict]) -> dict | None:
    """The first commit after the deadline where every required task is found. Code grows, so the log is halved, not walked:
    not there on the last commit — never; a find is walked back while the commit before it has it all too."""
    if not after or not ok(after[-1]):
        return None
    lo, hi = 0, len(after) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(after[mid]) else (mid + 1, hi)
    while hi and ok(after[hi - 1]):
        hi -= 1
    return after[hi]


def code(base, user: dict, lab: int, due: datetime, since: datetime | None, rules) -> tuple[dict, dict, dict | None]:
    """(by the deadline, later, every rule on the cut — what the claims are held against; None when nothing can be read)."""
    repo, home = base.repos.get(user["email"]), clone(user["nick"])
    log = gitcut.commits(home) if home else []
    if not log:
        return {"clone": False, "why": "empty" if home else missing(user, repo)}, {}, None
    seen = {c["sha"]: c.get("seen") for c in (repo or {}).get("commits", [])}  # when the site's pull first saw a commit

    def point(c: dict) -> dict:
        return {"sha": c["sha"], "at": iso(c["at"]), "seen": iso(seen.get(c["sha"]))}

    head = next(c for c in log if c["sha"] == git.head(home)[1])
    before = [c for c in log if c["at"] <= due]
    after = [c for c in log if c["at"] > due and c is not head] + ([head] if head["at"] > due else [])  # the tip closes the walk
    sha, n = git.cut(home, due.isoformat()), len(REQUIRED[lab])
    cut = next((c for c in before if c["sha"] == sha), None)
    found = rules.on(home, sha, whole=True) if cut else {}
    by_due = {"clone": True, "branch": git.head(home)[0], "before": len(before), "window": sum(1 for c in before if not since or c["at"] > since),
              "cut": point(cut) if cut else None, **required(found, lab), "broken": len(rules.broken(sha)) if cut else 0,
              "side": gitcut.side(home, due), "repo_seen": iso(min((t for t in seen.values() if t), default=None))}
    for b in by_due["side"]:  # what the rules find there by the deadline: is the other branch ahead of the default one
        b["k"] = required(rules.on(home, b["sha"]), lab)["k"]
    if lab == 4:
        by_due["first_test"] = found.get("first-test", ["none"])[0]
    ready = cut if by_due["k"] == n else first_ready(lambda c: required(rules.on(home, c["sha"]), lab)["k"] == n, after)
    last = required(rules.on(home, head["sha"]), lab)
    return by_due, {"after": len(after), "ready": point(ready) if ready else None, "late": late(ready["at"], due) if ready else None,
                    "head": point(head) | {"k": last["k"], "rules": last["rules"]}, "access": bool(repo and repo.get("ok"))}, found
