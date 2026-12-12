"""Claims from code on this machine (T401): the rules of app/api/scan over a student's clone — HEAD and the cut of every lab
whose deadline passed, each unpacked aside (the clone stays as it is) — merged into the one scan the site keeps.
Standard library only, nothing of the student's runs: bin/repos scan."""
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from siteapi import ROOT

for _p in (ROOT / "core" / "api", ROOT / "app" / "api"):
    if str(_p) not in sys.path:
        sys.path.append(str(_p))
from core import repos as git

import scan
from scan.rules import DOUBT
from scan.run import scan as rules
from scan.tree import load

SEP = "\x1f"
WEB = "noreply@github.com"  # the committer of what was typed on the GitHub site


def utc(at: str) -> str:
    return datetime.fromisoformat(at).astimezone(UTC).isoformat()


def journal(home: Path, sha: str) -> dict:
    """What the git cards read: the commits up to this one, newest first, the tags on them, how many merges."""
    lines = git.git("log", sha, f"--format=%H{SEP}%cI{SEP}%ce{SEP}%s", cwd=home).stdout.splitlines()
    commits = [{"sha": c, "at": at, "msg": msg, "web": email == WEB} for c, at, email, msg in (x.split(SEP, 3) for x in lines)]
    lines = git.git("tag", "--merged", sha, "--format=%(refname:short)%1f%(objectname)%1f%(*objectname)", cwd=home).stdout.splitlines()
    tags = [{"name": name, "sha": deref or obj} for name, obj, deref in (x.split(SEP) for x in lines)]  # an annotated tag → its commit
    merges = int(git.git("rev-list", "--merges", "--count", sha, cwd=home).stdout.strip() or 0)
    return {"commits": commits, "tags": tags, "merges": merges}


def read(home: Path, sha: str, head: bool) -> tuple[list[dict], dict]:
    """The findings on one commit's tree; for HEAD — how big the code is, too."""
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.run(["git", "archive", sha], cwd=home, capture_output=True, check=True, env=git.env(home)).stdout
        subprocess.run(["tar", "-x", "-C", tmp], input=archive, check=True)
        found = [f.api() for f in rules(Path(tmp), git=journal(home, sha))]
        tree = load(Path(tmp)) if head else None
    stats = {"files": len(tree.files), "lines": sum(len(f.lines) for f in tree.files), "broken": tree.broken} if tree else {}
    return found, stats


def merge(reads: list[tuple[dict, list[dict]]]) -> list[dict]:
    """Oldest commit first. A card's finding — from the newest commit where it is whole, else HEAD's; `since` — the oldest such
    commit: what was there by a deadline stays, though removed later (T401 §3)."""
    out: dict[str, dict] = {}
    for commit, found in reads:
        for f in found:
            was = out.get(f["task"])
            if f["state"] == "full":
                out[f["task"]] = f | {"sha": commit["sha"], "since": was["since"] if was and was["since"] else commit["at"]}
            elif not was or not was["since"]:
                out[f["task"]] = f | {"sha": commit["sha"], "since": ""}
    return list(out.values())


def one(home: Path, repo: str, dues: list[str]) -> dict:
    """The scan of one clone: `dues` — the deadlines that passed (ISO), each cut the way `bin/repos cut` does."""
    head = git.head(home)[1]
    shas = {git.cut(home, due) for due in dues} - {"", head}
    at = {sha: utc(git.git("show", "-s", "--format=%cI", sha, cwd=home).stdout.strip()) for sha in shas | {head}}
    reads, stats = [], {}
    for sha in sorted(shas, key=at.get) + [head]:
        found, more = read(home, sha, sha == head)
        reads.append(({"sha": sha, "at": at[sha]}, found))
        stats = more or stats
    m = git.GITHUB.match(repo.strip())
    return {"repo": f"https://github.com/{m[1]}/{m[2]}" if m else "", "head": {"sha": head, "at": at[head]},
            "findings": [doubt(f) for f in merge(reads)], "stats": stats, "engine": scan.ENGINE}


def doubt(f: dict) -> dict:
    """A card whose rule may find what the card does not mean: the student's own line until a model confirms it (§6а).
    Only a whole one: a partial card is not added in one click anyway."""
    return f | {"doubt": True, "ask": DOUBT[f["task"]]} if f["task"] in DOUBT and f["state"] == "full" else f


def passed(labs: dict) -> dict[str, list[str]]:
    """nick → the deadlines already behind (ISO), from the site's `GET /api/labs` — the student's own, moved by the teacher's word."""
    now = datetime.now(UTC)
    return {row["nick"]: [c["due"] for c in row["cells"].values() if c["due"] and datetime.fromisoformat(c["due"]) <= now]
            for row in labs["rows"]}


def line(nick: str, body: dict) -> str:
    n, s = Counter(f["state"] for f in body["findings"]), body["stats"]
    broken = f" · не читаються {len(s['broken'])}" if s["broken"] else ""
    return f"{nick:24} py {s['files']:3} · рядків {s['lines']:5} · ✓ {n['full']:2} ◐ {n['part']:2} · {n['none']:2}{broken}"
