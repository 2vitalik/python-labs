"""Smoke: git stays inside a student's clone (T439). A clone whose .git lost its HEAD — Dropbox renamed it for 52 minutes on
2026-12-12 — is a transient error, and the repository around it is not touched; a healthy clone pulls as before.
No database, runs from anywhere: ~/.venvs/python-labs/bin/python <repo>/core/api/tests/smoke_repos.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core import repos  # noqa: E402

results = []


def check(name: str, ok: bool, got="") -> None:
    results.append(bool(ok))
    print("✅" if ok else "❌", name, "" if ok else f"— {got!r}")


def sh(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def commit(repo: Path, name: str) -> str:
    (repo / name).write_text("x = 1\n")
    sh(repo, "add", name)
    sh(repo, "commit", "-q", "-m", name)
    return sh(repo, "rev-parse", "HEAD")


def state(repo: Path) -> tuple:
    """Everything the stray checkout of 2026-12-12 changed in the repository around the clone."""
    return (sh(repo, "rev-parse", "HEAD"), sh(repo, "remote", "-v"), (repo / ".git/logs/HEAD").read_text(), sh(repo, "status", "--short"),
            sorted(p.name for p in repo.iterdir()))


with tempfile.TemporaryDirectory() as tmp:
    student, ours = Path(tmp).resolve() / "student", Path(tmp).resolve() / "ours"  # the student's GitHub · our repository, clones inside
    for repo in (student, ours):
        repo.mkdir()
        sh(repo, "init", "-q", "-b", "main")
    first = commit(student, "lab1.py")
    commit(ours, "ours.py")
    sh(ours, "remote", "add", "origin", "git@github.com:ours/ours.git")
    (ours / ".gitignore").write_text("data/\n")
    commit(ours, ".gitignore")
    clone = ours / "data" / "nick"
    clone.parent.mkdir()

    check("a new clone pulls", repos.pull(str(student), clone) == "" and repos.alive(clone) and repos.head(clone) == ("main", first), repos.head(clone))

    second, before = commit(student, "lab2.py"), state(ours)
    (clone / ".git/HEAD").rename(clone / ".git/HEAD (conflicted copy)")
    check("without HEAD the clone is not alive", not repos.alive(clone))
    check("pull says so, as this machine's trouble", repos.pull(str(student), clone) == repos.BROKEN and repos.BROKEN in repos.TRANSIENT)
    check("nothing is read from the repository above", repos.head(clone) == ("", "") and repos.log(clone) == [], (repos.head(clone), repos.log(clone)))
    for args in (("remote", "set-url", "origin", str(student)), ("fetch", "-q", "--prune", "origin"), ("checkout", "-q", "--force", "--detach", "HEAD~1")):
        r = repos.git(*args, cwd=clone)
        check(f"git {args[0]} there fails by itself", r.returncode != 0 and "not a git repository" in r.stderr, r.stderr)
    check("the repository around is untouched", state(ours) == before, state(ours))

    (clone / ".git/HEAD (conflicted copy)").rename(clone / ".git/HEAD")
    check("with HEAD back the clone pulls again", repos.pull(str(student), clone) == "" and repos.head(clone) == ("main", second), repos.head(clone))
    check("and still nothing changed around it", state(ours) == before, state(ours))

print(f"\n{sum(results)}/{len(results)}")
sys.exit(0 if all(results) else 1)
