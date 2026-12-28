"""The names in a student's code — what an unclear word of their video may turn out to be. data/repos/<група>/<нік>/ is a
clone bin/repos keeps; the words of a name are taken as they are said: log_action → log action."""
import ast
import re
import warnings
from collections import Counter, defaultdict
from pathlib import Path

ALIEN = {".git", ".venv", "venv", "env", "node_modules", "site-packages", "__pycache__", "dist", "build", ".idea"}
KINDS = {"class": "класи", "def": "функції й методи", "call": "чужі виклики й імпорти", "var": "змінні, атрибути, параметри", "file": "файли"}
MOST = {"class": 150, "def": 300, "call": 200, "var": 250, "file": 100}  # the commonest: a packet is read whole


def sources(repo: Path) -> list[Path]:
    return [f for f in sorted(repo.rglob("*.py")) if not ALIEN & set(f.relative_to(repo).parts)]


def walk(tree: ast.AST, out: dict[str, Counter]) -> None:
    for x in ast.walk(tree):
        if isinstance(x, ast.ClassDef):
            out["class"][x.name] += 1
        elif isinstance(x, ast.FunctionDef | ast.AsyncFunctionDef):
            out["def"][x.name] += 1
        elif isinstance(x, ast.arg):
            out["var"][x.arg] += 1
        elif isinstance(x, ast.Import | ast.ImportFrom):
            out["call"].update(p for a in x.names for p in a.name.split("."))
        elif isinstance(x, ast.Call):
            out["call"][x.func.attr if isinstance(x.func, ast.Attribute) else getattr(x.func, "id", "")] += 1
        elif isinstance(x, ast.Attribute):
            out["var"][x.attr] += 1
        elif isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
            out["var"][x.id] += 1


def names(repo: Path) -> dict[str, list[str]]:
    """Kind → names, the commonest first; a name stands under the first kind that has it."""
    out, seen = defaultdict(Counter), set()
    for f in sources(repo):
        out["file"][f.stem] += 1
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # an odd escape in a student's string
            try:
                walk(ast.parse(f.read_text("utf-8", "replace")), out)
            except (SyntaxError, ValueError):
                continue
    got = {}
    for kind in KINDS:
        fresh = [n for n, _ in out[kind].most_common() if len(n) > 1 and not n.startswith("__") and n not in seen]
        got[kind] = fresh[:MOST[kind]]
        seen |= set(got[kind])
    return got


def spoken(name: str) -> str:
    return " ".join(re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name).replace("_", " ").split()).lower()
