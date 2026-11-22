"""Lab 2, the field as a grid: built as a list of lists, a cell read and changed by [y][x]."""
import ast

from scan.rules.lab12util import DEFS, called, method, name_of, own, scopes, sorted_refs
from scan.tree import Tree, ref
from scan.types import Part, rule

FIELDISH = ("grid", "field", "board", "map", "level", "cells", "matrix", "tiles", "world", "maze")


def is_row(e: ast.AST) -> bool:
    """One row as a list: [...], [c for c in line], list(line), line.split(), ['.'] * w."""
    return (isinstance(e, (ast.List, ast.ListComp)) or called(e, "list") or method(e, "split")
            or isinstance(e, ast.BinOp) and isinstance(e.op, ast.Mult) and isinstance(e.left, ast.List))


def builds(v: ast.AST | None) -> str:
    """'list' for a list of lists, 'dict' for {(x, y): cell} read off the rows, '' for anything else — a list of strings too."""
    if isinstance(v, ast.List) and sum(is_row(e) for e in v.elts) >= 2 or isinstance(v, ast.ListComp) and is_row(v.elt):
        return "list"
    if called(v, "list") and v.args and called(v.args[0], "map") and v.args[0].args and name_of(v.args[0].args[0]) == "list":
        return "list"
    if isinstance(v, ast.DictComp) and isinstance(v.key, ast.Tuple) and len(v.key.elts) == 2 and any(
            called(g.iter, "enumerate") for g in v.generators):
        return "dict"
    return ""


def label(n: ast.AST | None) -> str:
    """What a value is called wherever it lives: `grid`, `self.grid`, `state["grid"]` are all «grid»."""
    if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
        return n.slice.value
    return name_of(n) if n is not None else ""


def by_xy(n: ast.AST) -> tuple[str, str]:
    """(kind, label) of `grid[y][x]` or `cells[(x, y)]` — indexes that are not constants: levels[0][1] is no cell."""
    if not isinstance(n, ast.Subscript):
        return "", ""
    free = lambda s: not isinstance(s, (ast.Constant, ast.Slice))
    if isinstance(n.value, ast.Subscript) and free(n.slice) and free(n.value.slice):
        return "list", label(n.value.value)
    if isinstance(n.slice, ast.Tuple) and len(n.slice.elts) == 2 and all(free(e) for e in n.slice.elts):
        return "dict", label(n.value)
    return "", ""


@rule("lab2-grid-matrix")
def grid_matrix(tree: Tree) -> list[Part]:
    grids, built = {}, {}  # label → 'list' | 'dict'; label → where it is built; «load()» — a function that returns one

    def found(name, kind, r):
        if name:
            grids[name] = kind
            built.setdefault(name, []).append(r)

    for f, scope in scopes(tree):
        body = list(own(scope))
        rows = {name_of(t) for n in body if isinstance(n, (ast.Assign, ast.AnnAssign)) and is_row(n.value)
                for t in (n.targets if isinstance(n, ast.Assign) else [n.target])} - {""}
        for n in body:
            if isinstance(n, (ast.Assign, ast.AnnAssign)) and (k := builds(n.value)):
                for t in n.targets if isinstance(n, ast.Assign) else [n.target]:
                    found(label(t), k, ref(f, n))
            elif isinstance(n, ast.Return) and isinstance(scope, DEFS) and (k := builds(n.value)):
                found(scope.name + "()", k, ref(f, n))
            elif isinstance(n, ast.Return) and isinstance(scope, DEFS) and isinstance(n.value, ast.Tuple):  # return title, [list(r) …]
                for i, e in enumerate(n.value.elts):
                    if k := builds(e):
                        found(f"{scope.name}()[{i}]", k, ref(f, e))
            elif isinstance(n, ast.Dict):  # {"field": [list(row) for row in rows]}
                for key, v in zip(n.keys, n.values):
                    if isinstance(key, ast.Constant) and isinstance(key.value, str) and (k := builds(v)):
                        found(key.value, k, ref(f, v))
            elif method(n, "append") and n.args and (is_row(n.args[0]) or name_of(n.args[0]) in rows):
                found(label(n.func.value), "list", ref(f, n))
            elif isinstance(n, ast.For) and called(n.iter, "enumerate"):  # cells[(x, y)] = ch while reading the rows
                for s in ast.walk(n):
                    if isinstance(s, ast.Subscript) and isinstance(s.ctx, ast.Store) and by_xy(s)[0] == "dict":
                        found(by_xy(s)[1], "dict", ref(f, s))
    link(tree, grids, built)
    read, write = [], []
    for f, n in tree.walk(ast.Subscript, ast.Call):
        kind, name = by_xy(n)
        if kind and grids.get(name) == kind:
            (write if isinstance(n.ctx, (ast.Store, ast.Del)) else read).append((name, ref(f, n)))
        elif method(n, "get") and n.args and isinstance(n.args[0], ast.Tuple) and grids.get(label(n.func.value)) == "dict":
            read.append((label(n.func.value), ref(f, n)))
    # the list of lists the game reads by [y][x] — not pairs = [s.split("=") …]; nothing read yet — one that is called a field
    used = {name for name, _ in read + write} or {name for name in built if "(" not in name and any(w in name.lower() for w in FIELDISH)}
    first = lambda refs: sorted(sorted_refs(refs), key=lambda r: not any(w in r.text.lower() for w in FIELDISH))
    return [Part("поле — список списків", first([r for name in used for r in built.get(name, [])])),
            Part("читання field[y][x]", first([r for _, r in read])), Part("зміна field[y][x]", first([r for _, r in write]))]


def link(tree: Tree, grids: dict, built: dict):
    """The same grid under other names: self.grid = grid · grid = load_level(…) · deepcopy(LEVEL) · {"grid": grid} · draw(grid) → draw(field)
    · Board(grid) and cls(grid) → Board.__init__(self, grid)."""
    defs = {d.name: d for _, d in tree.walk(*DEFS)}
    inits = {c.name: d for _, c in tree.walk(ast.ClassDef) for d in c.body if isinstance(d, DEFS) and d.name == "__init__"}
    owner = {id(n): c.name for _, c in tree.walk(ast.ClassDef) for n in ast.walk(c) if isinstance(n, ast.Call)}  # whose `cls` it is

    def alias(dst: str, src: str):
        if dst and src in grids and dst not in grids:
            grids[dst], built[dst] = grids[src], built[src]

    for _ in range(3):
        for f, n in tree.walk(ast.Assign, ast.Dict, ast.Call, *DEFS):
            if isinstance(n, DEFS):
                for r in own(n):
                    if isinstance(r, ast.Return) and isinstance(r.value, ast.Tuple):  # return grid, start
                        for i, e in enumerate(r.value.elts):
                            alias(f"{n.name}()[{i}]", source(e))
                    elif isinstance(r, ast.Return):
                        alias(n.name + "()", source(r.value))
            elif isinstance(n, ast.Assign):
                for t in n.targets:
                    alias(label(t), source(n.value))
                    for i, e in enumerate(t.elts if isinstance(t, ast.Tuple) and isinstance(n.value, ast.Call) else []):
                        alias(label(e), f"{source(n.value)}[{i}]")  # grid, start = load_level(…)
            elif isinstance(n, ast.Dict):
                for k, v in zip(n.keys, n.values):
                    alias(k.value if isinstance(k, ast.Constant) and isinstance(k.value, str) else "", source(v))
            else:
                fn = n.func
                name = fn.id if isinstance(fn, ast.Name) else fn.attr if isinstance(fn, ast.Attribute) and name_of(fn.value) == "self" else ""
                d = inits.get(owner.get(id(n)) if name == "cls" else name) or defs.get(name)
                params = [a.arg for a in d.args.posonlyargs + d.args.args] if d else []
                params = params[1:] if params[:1] == ["self"] and (isinstance(fn, ast.Attribute) or d.name == "__init__") else params
                for p, a in zip(params, n.args):
                    alias(p, source(a))


def source(v: ast.AST | None) -> str:
    """Where a value comes from: `grid` of grid, «load()» of load(…), `LEVEL` of deepcopy(LEVEL) and of [row[:] for row in LEVEL]."""
    if isinstance(v, ast.ListComp) and len(v.generators) == 1 and (
            isinstance(v.elt, ast.Subscript) and isinstance(v.elt.slice, ast.Slice) or method(v.elt, "copy")):
        return label(v.generators[0].iter)
    if isinstance(v, ast.Call):
        return label(v.args[0]) if (called(v, "deepcopy") or method(v, "deepcopy")) and v.args else name_of(v.func) + "()"
    return label(v)
