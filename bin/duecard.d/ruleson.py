"""The scan's rules (app/api/scan) on one commit of a clone, unpacked aside: the clone stays as it is, nothing of the
student's runs. Kept by sha in data/due/.cache — a commit never changes, an engine does."""
import json
import subprocess
import tempfile
from pathlib import Path

import labscan
from core import repos as git
from course import REQUIRED

import scan
from scan.run import scan as run
from scan.tree import SKIP, load

WALK = {t for cards in REQUIRED.values() for t in cards} | {"first-test"}  # what a commit after the deadline is asked
MANY = 3000  # .py files: more than this is a committed venv — unpack it whole and let the scan skip it


def unpack(home: Path, sha: str, tmp: str, whole: bool) -> None:
    """The commit's tree; for the required tasks — its Python alone: they read nothing else, and a walk reads many commits."""
    paths = []
    if not whole:
        names = git.git("ls-tree", "-r", "--name-only", "-z", sha, cwd=home).stdout.split("\0")
        paths = [f":(literal){n}" for n in names if n.endswith(".py") and not set(n.split("/")) & SKIP]
        if not paths:
            return
    archive = subprocess.run(["git", "archive", sha, *(paths if len(paths) <= MANY else [])], cwd=home, capture_output=True, check=True,
                             env=git.env(home)).stdout
    subprocess.run(["tar", "-x", "-C", tmp], input=archive, check=True, capture_output=True)


class Rules:
    def __init__(self, folder: Path):
        self.file = folder / ".cache" / f"rules-{scan.ENGINE}.json"
        self.kept = {"all": {}, "walk": {}, "broken": {}} | (json.loads(self.file.read_text()) if self.file.exists() else {})
        self.new = self.saved = 0

    def on(self, home: Path, sha: str, whole: bool = False) -> dict[str, list[str]]:
        """{card: [state, note]} — of every rule (`whole`: the git cards too, for the cut) or of the required tasks alone."""
        if sha in self.kept["all"]:
            return self.kept["all"][sha]
        kind = "all" if whole else "walk"
        if sha not in self.kept[kind]:
            with tempfile.TemporaryDirectory() as tmp:
                unpack(home, sha, tmp, whole)
                found = run(Path(tmp), git=labscan.journal(home, sha) if whole else None, only=None if whole else WALK)
                if whole:
                    self.kept["broken"][sha] = load(Path(tmp)).broken  # files that do not parse: no rule sees into them
            self.kept[kind][sha] = {f.task: [f.state, f.note] for f in found}
            self.new += 1
        return self.kept[kind][sha]

    def broken(self, sha: str) -> list[str]:
        return self.kept["broken"].get(sha, [])

    def save(self) -> None:
        if self.new > self.saved:
            self.file.parent.mkdir(parents=True, exist_ok=True)
            self.file.write_text(json.dumps(self.kept))
            self.saved = self.new
