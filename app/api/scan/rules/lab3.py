"""Helpers of the lab 3–4 rules (lab3*.py, lab4*.py): an index of the game's own classes, built once per tree.

Rules here only read the game's code; test files are walked on request, as in Tree.walk."""
import ast
import re
from collections import defaultdict

from scan.tree import File, Tree
from scan.types import Ref

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef)
SCOPES = (*DEFS, ast.Lambda, ast.ClassDef)
COMPS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
EXC = re.compile(r"(Error|Exception|Warning)$|^(BaseException|Exception|KeyboardInterrupt|StopIteration|GeneratorExit)$")
PLAIN = {"object", "ABC", "Generic", "Protocol", "ABCMeta", "Enum", "IntEnum", "StrEnum"}


def name_of(node) -> str:
    """The last name of a callee, base or decorator: x, a.b.x, x(…), x[…] → "x"."""
    while isinstance(node, (ast.Call, ast.Subscript)):
        node = node.func if isinstance(node, ast.Call) else node.value
    return node.attr if isinstance(node, ast.Attribute) else node.id if isinstance(node, ast.Name) else ""


def subject(node, deep: bool = False) -> str:
    """Whose value this is: field → field, self.field → field; with deep, also through self.grid[y][x] → grid."""
    while deep and isinstance(node, ast.Subscript):
        node = node.value
    return node.attr if isinstance(node, ast.Attribute) else node.id if isinstance(node, ast.Name) else ""


def own_scope(node):
    """Nodes of a function's own body: not into nested defs, lambdas, classes."""
    stack = list(ast.iter_child_nodes(node))
    while stack:
        n = stack.pop()
        yield n
        if not isinstance(n, SCOPES):
            stack.extend(ast.iter_child_nodes(n))


def methods(cls: ast.ClassDef) -> dict:
    return {n.name: n for n in cls.body if isinstance(n, DEFS)}


def dunder(name: str) -> bool:
    return name.startswith("__") and name.endswith("__")


def inside(node, outer) -> bool:
    return outer.lineno <= getattr(node, "lineno", 0) <= outer.end_lineno


def file_ref(path: str, text: str = "") -> Ref:
    return Ref(path, 1, 1, text or path)


def uniq(refs: list[Ref]) -> list[Ref]:
    """One ref per line: a comprehension on one line gives the same line twice."""
    seen = set()
    return [r for r in refs if (r.file, r.line) not in seen and not seen.add((r.file, r.line))]


def super_init(fn) -> ast.Call | None:
    return next((n for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "__init__"
                 and isinstance(n.func.value, ast.Call) and name_of(n.func.value.func) == "super"), None)


def stateful(c: ast.ClassDef) -> bool:
    """State in attributes: self.x = … (or self.x, self.y = …) in a method, or annotated fields of a dataclass."""
    return any(isinstance(n, ast.AnnAssign) for n in c.body) or any(
        isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store) and subject(n.value) == "self" for m in methods(c).values() for n in ast.walk(m))


class Index:
    """Every node once with its parent; the game's own classes, and what its code reads and calls by name (test files aside)."""

    def __init__(self, tree: Tree):
        self.tree = tree
        self.nodes: list[tuple[File, ast.AST]] = []  # every node once, tests included: ast.walk is the slow part of a scan
        self.parents: dict[int, ast.AST] = {}
        self.reads, self.called = defaultdict(list), defaultdict(list)  # name → [(file, node)] in the game's code
        for f in tree.files:
            for n in ast.walk(f.ast):
                self.nodes.append((f, n))
                for ch in ast.iter_child_nodes(n):
                    self.parents[id(ch)] = n
                if f.test:
                    continue
                if isinstance(n, (ast.Name, ast.Attribute)) and isinstance(n.ctx, ast.Load):
                    self.reads[subject(n)].append((f, n))
                elif isinstance(n, ast.Call) and not isinstance(n.func, (ast.Call, ast.Subscript)):
                    self.called[name_of(n.func)].append((f, n))
        self.classes: dict[str, tuple[File, ast.ClassDef]] = {}  # the first of duplicates (ver2.py, a copy in lab2/)
        for f, c in self.walk(ast.ClassDef):
            self.classes.setdefault(c.name, (f, c))
        self.bases = {k: [name_of(b) for b in c.bases] for k, (_, c) in self.classes.items()}
        self.exceptions = {k for k in self.classes if self._exc(k, set())}

    def under(self, node, outer) -> bool:
        """The node is somewhere inside outer — by the tree, not by line numbers (those repeat across files)."""
        while node is not None and node is not outer:
            node = self.parents.get(id(node))
        return node is outer

    def walk(self, *types, tests: bool = False):
        """As Tree.walk, from the nodes gathered once."""
        return ((f, n) for f, n in self.nodes if isinstance(n, types) and (tests or not f.test))

    def _exc(self, name: str, seen: set) -> bool:
        seen.add(name)
        return any(EXC.search(b) and b not in self.classes or b in self.classes and b not in seen and self._exc(b, seen)
                   for b in self.bases.get(name, []))

    def external(self, name: str, seen: frozenset = frozenset()) -> bool:
        """Somewhere above it stands a class from a library: arcade.View, pygame.sprite.Sprite."""
        return any(b not in PLAIN and (b not in self.classes or b not in seen and self.external(b, seen | {name}))
                   for b in self.bases.get(name, []))

    def heirs(self, name: str) -> list[str]:
        """Own classes below this one, at any depth."""
        out, todo = [], [name]
        while todo:
            kids = [k for k, bs in self.bases.items() if todo[0] in bs and k not in out and k != name]
            out += kids
            todo = todo[1:] + kids
        return out

    def used(self, name: str, outside=None) -> list[tuple[File, ast.AST]]:
        """Reads of a name in the game's code (x, a.x), but not inside the node given."""
        return [(f, n) for f, n in self.reads.get(name, []) if not (outside is not None and f is outside[0] and inside(n, outside[1]))]

    def calls(self, name: str) -> list[tuple[File, ast.Call]]:
        """name(…) and a.name(…) in the game's code."""
        return self.called.get(name, [])

    def scope(self, node):
        """The function a name is bound in; None at module level."""
        while (node := self.parents.get(id(node))) is not None:
            if isinstance(node, (*DEFS, ast.Lambda)):
                return node
        return None


_last: tuple = (None, None)


def index(tree: Tree) -> Index:
    """One index per tree: run() hands the same tree to every rule in turn. Swapping one tuple keeps threads apart."""
    global _last
    seen, ix = _last
    if seen is not tree:
        ix = Index(tree)
        _last = (tree, ix)
    return ix
