"""What the panel «У твоєму коді» gets (T401 §5): a row per card the rules read, the cards they cannot, a link per line."""
import re

from core.models.user import User

import scan
from models.game import Claim, Game
from models.scan import Scan
from models.task import Task
from scan.gate import gate
from scan.rules import LLM, MANUAL
from zones import ZONES

LAB = re.compile(r"^lab(\d+)$")


def lab_of(task: Task) -> int:
    """The lab a card belongs to: its family, else its tag; 0 — none."""
    m = LAB.match(task.parent) or next(filter(None, map(LAB.match, task.tags)), None)
    return int(m[1]) if m else 0


def place(task: Task) -> tuple:
    """Labs in order, the cards of no lab after them; within one — the catalog's order."""
    zones = list(ZONES)
    subs = list(ZONES.get(task.zone, {}).get("subzones", {}))
    return (lab_of(task) or 99, zones.index(task.zone) if task.zone in zones else 99,
            subs.index(task.subzone) if task.subzone in subs else 99, task.order, task.slug)


def url(repo: str, sha: str, ref: dict) -> str:
    """A line on the commit its finding stands on; a commit ref — the commit itself."""
    if not repo:
        return ""
    if ref.get("sha"):
        return f"{repo}/commit/{ref['sha']}"
    end = f"-L{ref['end']}" if ref.get("end", 0) > ref["line"] else ""
    line = f"#L{ref['line']}{end}" if ref["line"] else ""  # line 0 = the whole file: a level's .txt
    return f"{repo}/blob/{sha}/{ref['file']}{line}" if ref.get("file") else ""


def card(task: Task) -> dict:
    return {"task": task.slug, "title": task.title, "coin": task.coin, "amount": task.amount, "lab": lab_of(task), "core": task.core}


def row(s: Scan, f: dict, task: Task, claim: Claim | None) -> dict:
    sha = f.get("sha") or s.head.get("sha", "")
    parts = [p | {"refs": [r | {"url": url(s.repo, sha, r)} for r in p.get("refs", [])]} for p in f.get("parts", [])]
    return card(task) | {"state": f.get("state", ""), "how": f.get("how", "ast"), "note": f.get("note", ""), "since": f.get("since", ""),
                         "sha": sha, "parts": parts, "doubt": bool(f.get("doubt")),
                         "claim": str(claim.id) if claim else None, "claim_status": claim.status if claim else ""}


async def view(user, owner: str, game: Game | None) -> dict:
    """`owner` — whose repository (email); `game` — whose claims stand next to the rows."""
    student = await User.find_one(User.email == owner)
    out = await gate(user, owner, game) | {"github": bool(student and student.github)}
    if not out["see"]:
        return out
    s = await Scan.find_one(Scan.user == owner)
    if not s:
        return out | {"scan": None, "rows": [], "blind": []}
    found = {f["task"]: f for f in s.findings}
    tasks = sorted(await Task.find({"slug": {"$in": [*found, *LLM, *MANUAL]}, "status": "active"}).to_list(), key=place)
    claims = {c.task: c for c in await Claim.find(Claim.game == game.id).to_list()} if game else {}
    rows = [row(s, found[t.slug], t, claims.get(t.slug)) for t in tasks if t.slug in found]
    blind = [card(t) | {"why": MANUAL.get(t.slug) or LLM[t.slug], "kind": "manual" if t.slug in MANUAL else "llm"}
             for t in tasks if t.slug not in found]
    head = {"repo": s.repo, "head": s.head, "made_at": s.made_at.isoformat(), "stale": s.engine != scan.ENGINE, "stats": s.stats}
    return out | {"scan": head, "rows": rows, "blind": blind}
