"""Who holds the objects of the game's classes: field = Field(…), self.grid[y][x] = Wall(), for cell in row — by name, without types."""
import ast
from collections import defaultdict

from scan.rules.lab3 import COMPS, Index, inside, name_of, subject
from scan.tree import File


class Holds:
    """Who holds the objects: an attribute anywhere (self.field, game.field), a plain name only within its function."""

    def __init__(self):
        self.attrs: set[str] = set()
        self.names: dict[str, list] = defaultdict(list)  # name → [(file, function or None)]

    def add(self, f: File, target, scope):
        while isinstance(target, ast.Subscript):
            target = target.value
        if isinstance(target, ast.Attribute):
            self.attrs.add(target.attr)
        elif isinstance(target, ast.Name):
            self.names[target.id].append((f, scope))

    def __call__(self, f: File, expr, deep: bool = False) -> bool:
        while deep and isinstance(expr, ast.Subscript):
            expr = expr.value
        if isinstance(expr, ast.Attribute):
            return expr.attr in self.attrs
        return isinstance(expr, ast.Name) and any(g is f and (s is None or inside(expr, s)) for g, s in self.names.get(expr.id, []))

    def __or__(self, other: "Holds") -> "Holds":
        out = Holds()
        out.attrs = self.attrs | other.attrs
        for k, v in [*self.names.items(), *other.names.items()]:
            out.names[k] += v
        return out


def instances(ix: Index, names: set[str], holders: bool = False) -> "Holds":
    """Who holds an object of these classes: x = Field(…), self.field = Field.load(…), field: Field.
    With holders, also lists and dicts of them: self.grid[y][x] = Wall(), CELLS = {"#": Wall()}."""
    def makes(v) -> bool:
        if isinstance(v, ast.Call):
            f = v.func
            return name_of(f) in names and isinstance(f, (ast.Name, ast.Attribute)) or isinstance(f, ast.Attribute) and subject(f.value) in names
        return holders and isinstance(v, (ast.List, ast.Tuple, ast.Dict, ast.Set, *COMPS)) and any(makes(x) for x in ast.walk(v) if x is not v)

    def says(a) -> bool:
        if isinstance(a, ast.Constant) and isinstance(a.value, str):
            return a.value.strip("'\" ") in names
        if isinstance(a, ast.BinOp):
            return says(a.left) or says(a.right)
        if isinstance(a, ast.Subscript):
            inner = a.slice.elts if isinstance(a.slice, ast.Tuple) else [a.slice]
            return (name_of(a.value) in ("Optional", "Union") or holders) and any(says(e) for e in inner)
        return isinstance(a, (ast.Name, ast.Attribute)) and subject(a) in names

    out = Holds()
    for f, n in ix.walk(ast.Assign, ast.AnnAssign, ast.arg, ast.Call):
        if isinstance(n, ast.Assign) and makes(n.value):
            for t in n.targets:
                out.add(f, t, ix.scope(n))
        elif isinstance(n, ast.AnnAssign) and (says(n.annotation) or n.value is not None and makes(n.value)):
            out.add(f, n.target, ix.scope(n))
        elif isinstance(n, ast.arg) and n.annotation is not None and says(n.annotation):
            out.add(f, ast.Name(n.arg), ix.scope(n))
        elif holders and isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("append", "add", "insert") \
                and any(makes(a) for a in n.args):
            out.add(f, n.func.value, ix.scope(n))
    return out


def elements(ix: Index, held: "Holds") -> "Holds":
    """What a for takes out of those holders: for cell in self.cells."""
    out = Holds()
    for f, n in ix.walk(ast.For, ast.comprehension):
        if isinstance(n.target, ast.Name) and held(f, n.iter, deep=True):
            out.add(f, n.target, ix.scope(n.target))
    return out
