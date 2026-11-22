"""Lab 4, tests, extra: parametrize with a pytest fixture; a level from a file played to the end."""
import ast
from collections import Counter
from pathlib import PurePosixPath

from scan.rules.lab3 import DEFS, file_ref, index, name_of
from scan.rules.lab4b import GREEN, asserts, moves, pytest_fixtures, tests
from scan.tree import Tree, ref
from scan.types import Part, rule

DOUBT = {
    "lab4-parametrize": "parametrize перебирає випадки одного правила гри, а фікстура дає маленьке поле" + GREEN,
    "fixture-level-tests": "тест грає ходи на рівні з файла до кінця й звіряє виграш, позицію чи рахунок" + GREEN,
}
LEVEL = {".txt", ".json", ".lvl", ".map", ".csv", ".yaml", ".yml", ".dat", ".level", ".lev"}


@rule("lab4-parametrize")
def parametrize(tree: Tree) -> list[Part]:
    ix, found = index(tree), tests(tree)
    cases = []
    for f, n in found:
        for d in n.decorator_list:
            if isinstance(d, ast.Call) and name_of(d) == "parametrize" and len(d.args) >= 2:
                vals = d.args[1]
                cases.append((not isinstance(vals, (ast.List, ast.Tuple)) or len(vals.elts) >= 2, ref(f, d)))
    fixtures = pytest_fixtures(ix)
    used = [(fixtures[a.arg], ref(f, n)) for f, n in found for a in n.args.args if a.arg in fixtures]
    return [Part("parametrize на кілька випадків", [r for ok, r in sorted(cases, key=lambda c: not c[0])], ok=any(ok for ok, _ in cases)),
            Part("pytest-фікстура в тесті", [ref(*used[0][0]), used[0][1]] if used else [])]


def _strings(node) -> set[str]:
    return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)}


@rule("fixture-level-tests")
def level_tests(tree: Tree) -> list[Part]:
    ix = index(tree)
    said = set().union(*(_strings(f.ast) for f in tree.files if f.test)) if tree.files else set()
    game = set().union(*(_strings(f.ast) for f in tree.files if not f.test)) if tree.files else set()
    levels = []
    for p in tree.names:
        pp = PurePosixPath(p)
        in_tests = bool({"tests", "test"} & set(pp.parts[:-1]))
        only_tests = pp.parent.name in said and pp.parent.name not in game  # fixtures/ beside root test files
        if pp.suffix in LEVEL and not pp.name.startswith(("requirements", "README")) and (in_tests or only_tests):
            levels.append(p)
    words = {w for p in levels for w in (PurePosixPath(p).name, PurePosixPath(p).stem)}

    def says(node) -> bool:
        return any(s in words or PurePosixPath(s).name in words for s in _strings(node))

    fixtures, helpers = pytest_fixtures(ix), {n.name: n for f in tree.files if f.test for n in f.ast.body if isinstance(n, DEFS)}
    loaders, played = [], []
    for f, t in tests(tree):
        cls = ix.parents.get(id(t))
        around = [t, *(m for m in getattr(cls, "body", []) if isinstance(m, DEFS) and m.name in ("setUp", "setUpClass"))]
        around += [fixtures[a.arg][1] for a in t.args.args if a.arg in fixtures]
        around += [helpers[name_of(c.func)] for n in list(around) for c in ast.walk(n) if isinstance(c, ast.Call) and name_of(c.func) in helpers]
        if levels and any(says(n) for n in around):
            loaders.append(ref(f, t))
            steps = Counter(name_of(c.func) for c in ast.walk(t) if isinstance(c, ast.Call) and moves(name_of(c.func)))
            looped = any(isinstance(n, (ast.For, ast.While)) and any(isinstance(c, ast.Call) and moves(name_of(c.func)) for c in ast.walk(n))
                         for n in ast.walk(t))
            if asserts(t) and (looped or steps and steps.most_common(1)[0][1] >= 3):
                played.append(ref(f, t))
    return [Part("файл рівня для тестів", [file_ref(p) for p in levels]), Part("тест бере рівень із файла", loaders),
            Part("ходи до кінця і перевірка", played)]
