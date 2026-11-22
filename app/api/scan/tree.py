"""A student's repository as parsed files — what every rule reads."""
import ast
from dataclasses import dataclass, field
from pathlib import Path

from scan.types import Ref

SKIP = {".git", "venv", ".venv", "env", "site-packages", "__pycache__", "node_modules", ".idea", ".vscode", "build", "dist",
        ".mypy_cache", ".pytest_cache", ".ruff_cache", ".tox"}


@dataclass
class File:
    path: str  # from the repo root, posix
    lines: list[str]
    ast: ast.Module
    test: bool  # tests/, test_*.py, *_test.py, conftest.py — most cards want the game's own code


@dataclass
class Tree:
    files: list[File] = field(default_factory=list)  # every .py that parses
    broken: list[str] = field(default_factory=list)  # «path:line» of those that do not
    names: list[str] = field(default_factory=list)  # every file of the repo, .py or not
    junk: list[str] = field(default_factory=list)  # folders of SKIP that are committed: «.venv», «game/__pycache__»
    git: dict = field(default_factory=dict)  # {commits: [{sha, at, msg, web}], tags: [{name, sha}], merges: n}; empty when the caller has no log
    root: Path = Path(".")

    def text(self, name: str) -> str:
        """A file that is not Python — README, requirements, a template — as text; "" when it is not there."""
        if name not in self.names or not (p := self.root / name).is_file():
            return ""
        raw = p.read_bytes()[:400_000]  # PowerShell's `pip freeze >` writes UTF-16
        return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", errors="replace")

    def walk(self, *types, tests: bool = False):
        """(file, node) for every node of these ast types; test files only on request."""
        for f in self.files:
            if f.test and not tests:
                continue
            for node in ast.walk(f.ast):
                if isinstance(node, types):
                    yield f, node


def ref(f: File, node: ast.AST, whole: bool = False) -> Ref:
    line = node.lineno
    return Ref(f.path, line, (getattr(node, "end_lineno", None) or line) if whole else line, f.lines[line - 1].strip()[:120])


def is_test(path: Path) -> bool:
    return "tests" in path.parts or "test" in path.parts or path.name == "conftest.py" or path.stem.startswith("test_") or path.stem.endswith("_test")


def load(root: Path, git: dict | None = None) -> Tree:
    tree = Tree(git=git or {}, root=root)
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if not p.is_file():
            continue
        if hit := [i for i, part in enumerate(rel.parts) if part in SKIP]:
            folder = "/".join(rel.parts[:hit[0] + 1])
            if rel.parts[hit[0]] != ".git" and folder not in tree.junk:
                tree.junk.append(folder)
            continue
        tree.names.append(rel.as_posix())
        if p.suffix != ".py":
            continue
        try:
            src = p.read_text(encoding="utf-8-sig", errors="replace")
            tree.files.append(File(rel.as_posix(), src.splitlines() or [""], ast.parse(src), is_test(rel)))
        except (SyntaxError, ValueError) as e:
            tree.broken.append(f"{rel.as_posix()}:{getattr(e, 'lineno', 0) or 0}")
    return tree
