"""What the judge reads (T401): a student's code on one commit, every line numbered. The clone stays as it is — the commit is
unpacked aside, like bin/repos scan does."""
import re
import subprocess
import tempfile
from pathlib import Path

from scan.tree import load

ROOT = Path(__file__).resolve().parents[3]
REPOS = ROOT / "data" / "repos"
TEXT = re.compile(r"(^|/)(readme[^/]*|requirements[^/]*\.txt|pyproject\.toml)$", re.IGNORECASE)  # the run command, the libraries
NOTE = 8000  # a README longer than this is cut: the cards are about the code
MAX = 600_000  # characters of one request's code (~250K tokens): a repository bigger than this is not sent
NAMES = 200  # the files not shown, by name: enough to see levels/ and assets/


def clone(nick: str) -> Path | None:
    """data/repos/<група>/<нік>/ — the group is not in the scan, the folder tells it."""
    return next((p for p in REPOS.glob(f"*/{nick}") if not p.parent.name.startswith(".") and (p / ".git").exists()), None)


def lines(raw: bytes, name: str) -> list[str]:
    text = raw.decode("utf-8-sig", errors="replace")
    if not name.endswith(".py") and len(text) > NOTE:
        text = text[:NOTE] + "\n… (далі обрізано)"
    return text.splitlines()


def at(home: Path, sha: str) -> tuple[dict[str, list[str]], list[str]]:
    """{path: lines} of the commit's .py files (tests and the unparsable too), README, requirements, pyproject; the other
    files by name — a level file or a picture the code opens is there, though not shown."""
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.run(["git", "archive", sha], cwd=home, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", tmp], input=archive, check=True)
        root, names = Path(tmp), load(Path(tmp)).names
        shown = [n for n in names if n.endswith(".py") or TEXT.search(n)]
        return {n: lines((root / n).read_bytes(), n) for n in shown}, [n for n in names if n not in shown]


def old(home: Path, sha: str, path: str) -> list[str] | None:
    """One file on an older commit — a lab's cut, where a doubtful finding stands — or None when it is not there."""
    r = subprocess.run(["git", "show", f"{sha}:{path}"], cwd=home, capture_output=True, check=False)
    return lines(r.stdout, path) if r.returncode == 0 else None


def code(home: Path, head: str, findings: list[dict]) -> tuple[dict[str, list[str]], list[str]]:
    """HEAD's files and, for a finding that stands on another commit, its files there as «path@abc1234»; the rest by name."""
    files, rest = at(home, head)
    for f in findings:
        for r in (r for p in f["parts"] for r in p["refs"] if r["file"] and f["sha"] != head):
            name = f"{r['file']}@{f['sha'][:7]}"
            if name not in files and (got := old(home, f["sha"], r["file"])) is not None:
                files[name] = got
    return files, rest


def render(files: dict[str, list[str]], rest: list[str]) -> str:
    out = []
    for name in sorted(files):
        body = "\n".join(f"{i:>4}| {line}" for i, line in enumerate(files[name], 1)) or "   (порожній файл)"
        out.append(f"=== {name} ===\n{body}")
    more = f", … ще {len(rest) - NAMES}" if len(rest) > NAMES else ""
    return "\n\n".join(out + ([f"Інші файли репозиторію, вміст не показано ({len(rest)}): {', '.join(rest[:NAMES])}{more}"] if rest else []))
