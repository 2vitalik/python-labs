"""What the lab 1–2 rules share: lines the ast drops, a function's own body, names a library owns."""
import ast
import re

from scan.tree import File, Tree, ref
from scan.types import Ref

SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef)
BUILTIN_METHODS = {m for t in (dict, list, str, bytes, set) for m in dir(t)}  # DIRS.get(key) is a dict's get, not the game's `get`


def line_ref(f: File, line: int) -> Ref:
    return Ref(f.path, line, line, f.lines[line - 1].strip()[:120])


def block_line(f: File, first: int, word: str) -> int:
    """The `else:` the ast keeps no line for: the nearest one at or above its block's first statement."""
    for n in range(first, 0, -1):
        if re.match(rf"{word}\b", f.lines[n - 1].strip()):
            return n
    return first


def sorted_refs(found: list[tuple[File, ast.AST]] | list[Ref]) -> list[Ref]:
    """One ref a line, in reading order."""
    refs = [r if isinstance(r, Ref) else ref(*r) for r in found]
    return sorted({(r.file, r.line): r for r in refs}.values(), key=lambda r: (r.file, r.line))


def own(node: ast.AST):
    """The nodes of this scope: a nested def, lambda or class is yielded, its body is not."""
    todo = list(ast.iter_child_nodes(node))
    while todo:
        n = todo.pop()
        yield n
        if not isinstance(n, SCOPES):
            todo.extend(ast.iter_child_nodes(n))


def scopes(tree: Tree):
    """(file, scope) for every module, class and function of the game's code."""
    for f in tree.files:
        if not f.test:
            yield f, f.ast
    yield from tree.walk(*DEFS, ast.ClassDef)


def name_of(node: ast.AST) -> str:
    """`grid` of `grid` and of `self.grid` — what a value is called wherever it lives."""
    return node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else ""


def root(node: ast.AST) -> str:
    """`os` of `os.path.join(…)`, `self` of `self.grid[y]`."""
    while isinstance(node, (ast.Attribute, ast.Subscript, ast.Call)):
        node = node.func if isinstance(node, ast.Call) else node.value
    return node.id if isinstance(node, ast.Name) else ""


def modules(tree: Tree) -> set[str]:
    """Names `import` binds: `x.join(…)` on one of them is a library's call, not a string's."""
    out = set()
    for _, n in tree.walk(ast.Import, ast.ImportFrom, tests=True):
        out |= {a.asname or a.name.split(".")[0] for a in n.names}
    return out


def method(node: ast.AST, *names: str) -> bool:
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in names


def called(node: ast.AST, *names: str) -> bool:
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in names


def text(node: ast.AST) -> str:
    """Every string constant inside a node, f-string pieces too, joined."""
    return " ".join(n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str))


def docstrings(tree: Tree) -> set[int]:
    """ids of the string constants that are docstrings, not data."""
    out = set()
    for f in tree.files:
        for n in ast.walk(f.ast):
            body = getattr(n, "body", None)
            if isinstance(body, list) and body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                out.add(id(body[0].value))
    return out


def uses(tree: Tree, mods: set[str]) -> dict[str, list[tuple[File, ast.AST]]]:
    """name → where the game's code calls or passes it: `f(…)`, `self.f(…)`, `command=self.f`, not `pygame.display.f()`."""
    out: dict[str, list] = {}
    for f, n in tree.walk(ast.Name, ast.Attribute):
        if isinstance(n.ctx, ast.Load) and not (isinstance(n, ast.Attribute) and root(n) in mods):
            out.setdefault(name_of(n), []).append((f, n))
    return out


def outside(found: list[tuple[File, ast.AST]], defs: list[tuple[File, ast.AST]]) -> list[tuple[File, ast.AST]]:
    """Those of `found` not inside any of these defs: a function calling itself does not use itself."""
    spans = [(f.path, d.lineno, d.end_lineno) for f, d in defs]
    return [(f, n) for f, n in found if not any(p == f.path and a <= n.lineno <= b for p, a, b in spans)]
