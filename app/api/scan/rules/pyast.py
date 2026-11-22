"""What R3's rules share: a name in code as its import says it, the repo's own names, nodes with their parents."""
import ast
import sys

from scan.tree import File, Tree

GUI = {"pygame", "tkinter", "arcade", "pyxel", "turtle", "PyQt5", "PyQt6", "PySide6", "kivy", "pyglet", "customtkinter"}
SERVER = {"fastapi", "flask", "starlette", "django"}
FUNCS = (ast.FunctionDef, ast.AsyncFunctionDef)


def dotted(node: ast.AST) -> str:
    """a.b.c of a Name / Attribute chain; '' for anything else."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if not isinstance(node, ast.Name):
        return ""
    parts.append(node.id)
    return ".".join(reversed(parts))


def imports(f: File) -> dict[str, str]:
    """Local name → what it imports: {'np': 'numpy', 'Path': 'pathlib.Path'}."""
    out = {}
    for n in ast.walk(f.ast):
        if isinstance(n, ast.Import):
            for a in n.names:
                out[a.asname or a.name.split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
        elif isinstance(n, ast.ImportFrom):
            for a in n.names:
                out[a.asname or a.name] = f"{n.module or ''}.{a.name}".lstrip(".")
    return out


def qual(node: ast.AST, names: dict[str, str]) -> str:
    """The full name of a Name / Attribute, imports resolved: Random → random.Random, rng.choice stays as is."""
    head, _, rest = dotted(node).partition(".")
    return names.get(head, head) + ("." + rest if rest else "") if head else ""


def modules(f: File) -> set[str]:
    """Top packages the file imports: {'pygame', 'json'}."""
    return {v.split(".")[0] for v in imports(f).values()}


def modules_of(n: ast.Import | ast.ImportFrom) -> set[str]:
    """Top packages one import line brings; a relative import brings none."""
    if isinstance(n, ast.Import):
        return {a.name.split(".")[0] for a in n.names}
    return set() if n.level else {(n.module or "").split(".")[0]}


def calls(tree: Tree, tests: bool = False):
    """(file, call, full name) for every call; a method call keeps its receiver: 'session.add'."""
    for f in tree.files:
        if f.test and not tests:
            continue
        names = imports(f)
        for n in ast.walk(f.ast):
            if isinstance(n, ast.Call):
                yield f, n, qual(n.func, names)


def parents(f: File) -> dict[ast.AST, ast.AST]:
    return {c: p for p in ast.walk(f.ast) for c in ast.iter_child_nodes(p)}


def up(node: ast.AST, par: dict):
    """The node's ancestors, nearest first."""
    while node in par:
        node = par[node]
        yield node


def handles(t: ast.Try, *errors: str) -> bool:
    """The try catches one of these errors by name (a bare except and Exception count)."""
    for h in t.handlers:
        types = h.type.elts if isinstance(h.type, ast.Tuple) else [h.type]
        if any(x is None or dotted(x).split(".")[-1] in {*errors, "Exception", "BaseException"} for x in types):
            return True
    return False


def guarded(node: ast.AST, par: dict, *errors: str) -> bool:
    """The node sits in the body of a try that catches one of these errors."""
    child = node
    for p in up(node, par):
        if isinstance(p, ast.Try) and child in p.body and handles(p, *errors):
            return True
        child = p
    return False


def used(tree: Tree, tests: bool = False) -> set[str]:
    """Every name the code reads: bare names and attributes."""
    out = set()
    for _, n in tree.walk(ast.Name, ast.Attribute, tests=tests):
        out.add(n.id if isinstance(n, ast.Name) else n.attr)
    return out


def own_modules(tree: Tree) -> set[str]:
    """Module and package names of the repo itself — never a third-party import."""
    return {p for f in tree.files for p in f.path.removesuffix(".py").split("/")}


def third_party(tree: Tree) -> dict[str, tuple[File, ast.AST]]:
    """Top package → its first import, for what is neither stdlib nor the repo's own."""
    mine, out = own_modules(tree), {}
    for f, n in tree.walk(ast.Import, ast.ImportFrom):
        if isinstance(n, ast.ImportFrom) and n.level:
            continue
        for top in [a.name.split(".")[0] for a in n.names] if isinstance(n, ast.Import) else [(n.module or "").split(".")[0]]:
            if top and top not in sys.stdlib_module_names and top not in mine and top != "__future__":
                out.setdefault(top, (f, n))
    return out


def dedupe(refs: list) -> list:
    """One ref a line, the first kept."""
    return list({(r.file, r.line): r for r in refs}.values())


def text(node: ast.AST) -> str:
    """The string a Constant or an f-string spells, f-string holes as {}."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value if isinstance(v, ast.Constant) else "{}" for v in node.values)
    return ""
