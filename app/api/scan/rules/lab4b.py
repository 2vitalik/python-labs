"""Lab 4, tests: a first test, three on the engine's rules; the helpers that tell a test of the engine from the rest.

The site does not run pytest: «green» is the student's screenshot, the rules see only that the tests are there."""
import ast
import re
from pathlib import PurePosixPath

from scan.rules.lab3 import DEFS, index, name_of
from scan.rules.lab3c import UI
from scan.tree import File, Tree, ref
from scan.types import Part, rule

GREEN = "; зелений він чи ні — сайт pytest не запускає"
DOUBT = {
    "first-test": "тест перевіряє правило двіжка (гравець не проходить крізь стіну) без консолі" + GREEN,
    "unit-tests": "три тести справді про рух, зіткнення і виграш чи програш у двіжку, без консолі й графіки" + GREEN,
}
NOT_ENGINE = UI | {"fastapi", "starlette", "httpx", "requests", "flask"}
TOPICS = {  # a word of the test's name or docstring: (starts with one of these, or is one of those)
    "move": (("move", "moving", "step", "walk", "рух", "хід", "ходи", "direction", "push", "wasd"), {"go", "up", "down", "left", "right"}),
    "hit": (("wall", "block", "collid", "collision", "prize", "coin", "gem", "crystal", "collect", "pickup", "obstacle", "bump", "trap", "spike",
             "door", "enem", "guard", "ghost", "mine", "bound", "border", "стін", "приз", "монет", "зіткн"), {"key", "item", "items", "hit", "box"}),
    "end": (("wins", "winning", "winner", "victor", "lose", "loses", "lost", "gameover", "finish", "goal", "complet", "solved", "перемог",
             "виграш", "програш", "кінец", "кінц"), {"win", "won", "over", "end", "ends", "exit", "dead", "death", "die", "dies", "life", "lives",
                                                      "alive"}),
}


def pytest_file(path: str) -> bool:
    name = PurePosixPath(path).name
    return name.startswith("test_") and name.endswith(".py") or name.endswith("_test.py")


def imported(f: File) -> set[str]:
    out = set()
    for n in ast.walk(f.ast):
        if isinstance(n, ast.Import):
            out |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module:
            out.add(n.module.split(".")[0])
    return out


def _names_from(f: File, mods: set[str]) -> set[str]:
    """What the file calls the things it imports from these modules: TestClient, pygame."""
    out = set()
    for n in ast.walk(f.ast):
        if isinstance(n, ast.Import):
            out |= {a.asname or a.name.split(".")[0] for a in n.names if a.name.split(".")[0] in mods}
        elif isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] in mods:
            out |= {a.asname or a.name for a in n.names}
    return out


def own_modules(tree: Tree) -> set[str]:
    return {p for f in tree.files if not f.test for p in (*PurePosixPath(f.path).parent.parts, PurePosixPath(f.path).stem)} - {"__init__"}


def asserts(fn) -> bool:
    return any(isinstance(n, ast.Assert) or isinstance(n, ast.Call) and name_of(n.func).startswith(("assert", "raises")) for n in ast.walk(fn))


def _console(fn) -> bool:
    params = {a.arg for a in fn.args.args}
    return bool(params & {"capsys", "capfd"}) or any(isinstance(n, ast.Constant) and n.value in ("builtins.input", "builtins.print")
                                                     for n in ast.walk(fn))


def tests(tree: Tree) -> list[tuple[File, ast.FunctionDef]]:
    """pytest's tests of the game: test_… in test_*.py that import the game, assert something, and touch neither console nor web."""
    ix, mods = index(tree), own_modules(tree)
    shared = any(PurePosixPath(f.path).name == "conftest.py" and imported(f) & mods for f in tree.files)
    web = {k for k, (g, fx) in pytest_fixtures(ix).items() if {n.id for n in ast.walk(fx) if isinstance(n, ast.Name)} & _names_from(g, NOT_ENGINE)}
    out = []
    for f in tree.files:
        if not f.test or not pytest_file(f.path) or imported(f) & NOT_ENGINE or not (imported(f) & mods or shared):
            continue
        for n in ast.walk(f.ast):
            up = ix.parents.get(id(n))
            if isinstance(n, DEFS) and n.name.startswith("test") and (isinstance(up, ast.Module) or isinstance(up, ast.ClassDef)) \
                    and asserts(n) and not _console(n) and not {a.arg for a in n.args.args} & web:
                out.append((f, n))
    return out


def words(text: str) -> list[str]:
    return [w for w in re.split(r"[^\w]+|_", text.lower()) if w]


def topics(fn) -> set[str]:
    ws = words(fn.name + " " + (ast.get_docstring(fn) or ""))
    return {t for t, (starts, exact) in TOPICS.items() if any(w.startswith(starts) or w in exact for w in ws)}


def moves(name: str) -> bool:
    starts, exact = TOPICS["move"]
    return any(w.startswith(starts) or w in exact for w in words(name))


@rule("first-test")
def first_test(tree: Tree) -> list[Part]:
    found = sorted(tests(tree), key=lambda t: "hit" not in topics(t[1]))  # a wall or a prize first: the card's own example
    return [Part("pytest-тест на правило двіжка", [ref(f, n) for f, n in found])]


@rule("unit-tests")
def unit_tests(tree: Tree) -> list[Part]:
    found = tests(tree)
    by = {t: [ref(f, n) for f, n in found if t in topics(n)] for t in TOPICS}
    return [Part("три тести двіжка", [ref(f, n) for f, n in found], ok=len(found) >= 3, got=f"{len(found)} з 3"),
            Part("на рух", by["move"]), Part("на зіткнення", by["hit"]), Part("на виграш чи програш", by["end"])]


def pytest_fixtures(ix) -> dict[str, tuple[File, ast.FunctionDef]]:
    out = {}
    for f, n in ix.walk(*DEFS, tests=True):
        for d in n.decorator_list:
            if f.test and name_of(d) == "fixture":
                named = [k.value.value for k in getattr(d, "keywords", []) if k.arg == "name" and isinstance(k.value, ast.Constant)]
                out[(named or [n.name])[0]] = (f, n)
    return out
