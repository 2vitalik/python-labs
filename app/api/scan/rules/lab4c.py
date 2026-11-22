"""Lab 4, a real project: a package of modules, type hints (and mypy over them), one command to run it."""
import ast
import re
from pathlib import PurePosixPath

from scan.rules.lab3 import COMPS, DEFS, file_ref, index, methods, subject
from scan.tree import File, Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {
    "lab4-package": "модулі пакета розкладено за відповідальністю (двіжок, вивід, рівні), а не довільно",
    "lab4-type-hints": "анотації правдиві, і PyCharm не підкреслює типи — сайт перевіряє лише, що вони написані",
    "typing-mypy": "mypy --disallow-untyped-defs (чи pyright) по всьому коду проходить без помилок — сайт mypy не запускає, бачить лише анотації",
    "single-command-run": "команда з README запускає гру з кореня репозиторію — без правки шляхів і копіювання файлів",
}


@rule("lab4-package")
def package(tree: Tree) -> list[Part]:
    inits = [PurePosixPath(p).parent for p in tree.names if p.endswith("__init__.py")]
    best = []
    for d in inits:
        if {"tests", "test"} & set(d.parts):
            continue
        mods = [f for f in tree.files if not f.test and d in PurePosixPath(f.path).parents and PurePosixPath(f.path).stem not in ("__init__", "__main__")]
        best = max(best, [(d, mods)], key=lambda b: len(b[0][1]) if b else -1)
    if not best:
        return [Part("тека з __init__.py"), Part("три модулі в пакеті"), Part("модулі імпортують одне одного")]
    d, mods = best[0]
    pkg = d.as_posix()
    links = [ref(f, n) for f in mods for n in ast.walk(f.ast) if isinstance(n, ast.ImportFrom) and (n.level or _inside(n.module, d))
             or isinstance(n, ast.Import) and any(_inside(a.name, d) for a in n.names)]
    return [Part("тека з __init__.py", [file_ref(f"{pkg}/__init__.py")]),
            Part("три модулі в пакеті", [file_ref(f.path) for f in mods], ok=len(mods) >= 3, got=f"{len(mods)} з 3"),
            Part("модулі імпортують одне одного", links)]


def _inside(module: str | None, d: PurePosixPath) -> bool:
    """game.engine for the folder game/ (or src/game/: the import starts at the package's own name)."""
    return bool(module) and module.split(".")[0] == d.name and len(module.split(".")) > 1


def _defs(tree: Tree, public: bool):
    """Functions and methods of the game's code; public: top-level and in classes, no _private, no __dunder__."""
    ix = index(tree)
    for f, fn in ix.walk(*DEFS):
        up = ix.parents.get(id(fn))
        if public and (fn.name.startswith("_") or not isinstance(up, (ast.Module, ast.ClassDef))):
            continue
        method = isinstance(up, ast.ClassDef) and "staticmethod" not in {subject(d) for d in fn.decorator_list}
        a = fn.args
        params = (a.posonlyargs + a.args)[1 if method else 0:] + a.kwonlyargs + [x for x in (a.vararg, a.kwarg) if x]
        yield f, fn, params


@rule("lab4-type-hints")
def type_hints(tree: Tree) -> list[Part]:
    defs = list(_defs(tree, public=True))
    with_params = [(f, fn) for f, fn, ps in defs if ps]
    typed = [(f, fn) for f, fn, ps in defs if ps and all(p.annotation is not None for p in ps)]
    returns = [(f, fn) for f, fn, _ in defs if fn.returns is not None]
    both = [ref(f, fn) for f, fn in typed if fn.returns is not None]
    share = lambda part, whole: bool(whole) and len(part) >= 3 and len(part) >= 0.9 * len(whole)
    return [Part("анотації параметрів", both or [ref(f, fn) for f, fn in typed], ok=share(typed, with_params), got=f"{len(typed)} з {len(with_params)}"),
            Part("анотація результату", both or [ref(f, fn) for f, fn in returns], ok=share(returns, defs), got=f"{len(returns)} з {len(defs)}")]


@rule("typing-mypy")
def mypy(tree: Tree) -> list[Part]:
    ix = index(tree)
    defs = list(_defs(tree, public=False))
    # mypy --disallow-untyped-defs: every parameter and the result; __init__ with a typed parameter may skip «-> None»
    full = [(f, fn) for f, fn, ps in defs if all(p.annotation is not None for p in ps)
            and (fn.returns is not None or fn.name == "__init__" and any(p.annotation is not None for p in ps))]
    attrs, typed = {}, set()  # (class, attribute) → its first line; those mypy needs no help with
    for k, (f, c) in ix.classes.items():
        for n in c.body:
            if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                attrs.setdefault((k, n.target.id), ref(f, n))
                typed.add((k, n.target.id))
        for m in methods(c).values():
            for n in ast.walk(m):
                for t in [n.target] if isinstance(n, ast.AnnAssign) else n.targets if isinstance(n, ast.Assign) else []:
                    if isinstance(t, ast.Attribute) and subject(t.value) == "self" and (k, t.attr) not in attrs:
                        attrs[(k, t.attr)] = ref(f, n)
                        if isinstance(n, ast.AnnAssign) or _inferred(n.value):
                            typed.add((k, t.attr))
    bare = [r for key, r in attrs.items() if key not in typed]
    return [Part("кожна функція й метод з анотаціями", [ref(f, fn) for f, fn in full], ok=bool(defs) and len(full) == len(defs),
                 got=f"{len(full)} з {len(defs)}"),
            Part("атрибути класів з типами", bare or [r for key, r in attrs.items() if key in typed],
                 ok=not bare and (bool(attrs) or bool(defs) and len(full) == len(defs)),
                 got=f"без типу {len(bare)} з {len(attrs)}" if bare else "")]


def _inferred(v) -> bool:
    """mypy needs no annotation: a variable, a literal, a call; it does for [], {}, set() and None."""
    if isinstance(v, ast.Constant):
        return v.value is not None
    if isinstance(v, (ast.List, ast.Dict, ast.Set, ast.Tuple)):
        return bool(getattr(v, "elts", None) or getattr(v, "keys", None))
    if isinstance(v, ast.Call):
        return not (isinstance(v.func, ast.Name) and v.func.id in ("list", "dict", "set") and not v.args)
    return isinstance(v, (ast.Name, ast.BinOp, ast.Compare, ast.JoinedStr, ast.Attribute, ast.Subscript, *COMPS))


@rule("single-command-run")
def single_command(tree: Tree) -> list[Part]:
    ix = index(tree)
    entry = []  # (not main.py, what to type, ref)
    for f in tree.files:
        p = PurePosixPath(f.path)
        guard = next((n for n in f.ast.body if isinstance(n, ast.If) and "__name__" in ast.unparse(n.test)), None)
        if f.test:
            continue
        if len(p.parts) == 1 and guard:
            entry.append((p.name != "main.py", p.name, ref(f, guard)))
        elif len(p.parts) == 2 and p.name == "__main__.py":
            entry.append((False, f"-m {p.parts[0]}", file_ref(f.path, f"python -m {p.parts[0]}")))
    entry.sort(key=lambda e: e[0])
    hacks = [ref(f, n) for f, n in ix.walk(ast.Call) if isinstance(n.func, ast.Attribute) and (
        n.func.attr in ("append", "insert", "extend") and subject(n.func.value) == "path" and subject(getattr(n.func.value, "value", None)) == "sys"
        or n.func.attr == "chdir" and subject(n.func.value) == "os")]
    hacks += [r for f in tree.files if not f.test for r in _misplaced(f, tree.names)]
    return [Part("точка входу в корені", [r for *_, r in entry]),
            Part("без правки шляхів і копіювання файлів", hacks, ok=bool(entry) and not hacks, got="шляхи правлено" if hacks else ""),
            Part("команда в README", _told(tree, {cmd for _, cmd, _ in entry}))]


RUN = re.compile(r"\b(?:python3?|py)\s+(-m\s+[\w.]+|[\w./-]+\.py)\b")


def _told(tree: Tree, commands: set[str]) -> list[Ref]:
    """The README in the root names one of the entry points: python main.py, python3 -m game."""
    for name in [p for p in tree.names if "/" not in p and p.lower().startswith("readme")]:
        for i, line in enumerate(tree.text(name).splitlines(), 1):
            if any(re.sub(r"\s+", " ", m.lstrip("./")) in commands for m in RUN.findall(line)):
                return [Ref(name, i, i, line.strip()[:120])]
    return []


def _misplaced(f: File, names: list[str]):
    """open("levels/1.txt") that is not there from the root, but lies deeper: works only when started from that folder."""
    for n in ast.walk(f.ast):
        if isinstance(n, ast.Call) and subject(n.func) == "open" and n.args and isinstance(n.args[0], ast.Constant) \
                and isinstance(n.args[0].value, str):
            path, mode = n.args[0].value, n.args[1].value if len(n.args) > 1 and isinstance(n.args[1], ast.Constant) else "r"
            if "r" in str(mode) and not path.startswith("/") and path not in names and any(x.endswith("/" + path) for x in names):
                yield ref(f, n)
