"""A clone by its log: the commits of the default branch, and what other branches held by a deadline. Git alone."""
from datetime import datetime
from pathlib import Path

from core import repos as git

SEP = "\x1f"
HEADS = "refs/remotes/origin/"
LOCAL = "refs/heads/"  # what the clone itself keeps: a default branch replaced on GitHub lives on here


def commits(home: Path) -> list[dict]:
    """Every commit of the default branch, oldest first, by the committer's clock — as `git.cut` reads it."""
    lines = git.git("log", "origin/HEAD", f"--format=%H{SEP}%cI", cwd=home).stdout.splitlines()
    out = [{"sha": sha, "at": datetime.fromisoformat(at)} for sha, at in (x.split(SEP) for x in lines)]
    return sorted(out, key=lambda c: c["at"])


def side(home: Path, due: datetime) -> list[dict]:
    """The branches whose commits made by the deadline the default branch does not have: work never merged, or a history
    that was replaced after it."""
    default = git.git("symbolic-ref", "-q", f"{HEADS}HEAD", cwd=home).stdout.strip()
    out = {}
    for ref in git.git("for-each-ref", "--format=%(refname)", HEADS, LOCAL, cwd=home).stdout.split():
        if ref in (default, f"{HEADS}HEAD"):
            continue
        shas = git.git("rev-list", f"--before={due.isoformat()}", ref, "^origin/HEAD", cwd=home).stdout.split()
        if shas:
            out[ref.removeprefix(HEADS).removeprefix(LOCAL)] = (len(shas), shas[0])  # the same branch here and on GitHub — once
    return [{"branch": b, "commits": n, "sha": sha} for b, (n, sha) in sorted(out.items())]
