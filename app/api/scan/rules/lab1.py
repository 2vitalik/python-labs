"""Lab 1, the syntax its extra tasks name: conditions, loops, scope, data types."""
import ast
import re

from scan.rules.lab12util import (
    DEFS,
    block_line,
    called,
    docstrings,
    line_ref,
    own,
    sorted_refs,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

ORDER = (ast.Lt, ast.LtE, ast.Gt, ast.GtE)
KEEP = (ast.Assign, ast.AnnAssign, ast.Return)  # not a keyword: print(…, flush=True) keeps no «гра триває»


@rule("lab1-conditions")
def conditions(tree: Tree) -> list[Part]:
    got = {k: [] for k in ("elif", "else", "and", "or", "not", "a < b < c")}
    for f, n in tree.walk(ast.If, ast.BoolOp, ast.UnaryOp, ast.Compare):
        if isinstance(n, ast.If) and n.orelse:
            first = n.orelse[0]
            if len(n.orelse) == 1 and isinstance(first, ast.If) and re.match(r"elif\b", f.lines[first.lineno - 1].strip()):
                got["elif"].append(ref(f, first))
            else:
                got["else"].append(line_ref(f, block_line(f, first.lineno, "else")))
        elif isinstance(n, ast.BoolOp):
            got["and" if isinstance(n.op, ast.And) else "or"].append(ref(f, n))
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
            got["not"].append(ref(f, n))
        elif isinstance(n, ast.Compare) and len(n.ops) > 1 and all(isinstance(o, ORDER) for o in n.ops):
            got["a < b < c"].append(ref(f, n))
    return [Part(k, sorted_refs(v)) for k, v in got.items()]


@rule("lab1-loops")
def loops(tree: Tree) -> list[Part]:
    got = {k: [] for k in ("for з range", "while", "continue", "break", "else у циклу")}
    for f, n in tree.walk(ast.For, ast.While, ast.Continue, ast.Break):
        if isinstance(n, ast.For) and called(n.iter, "range"):
            got["for з range"].append(ref(f, n))
        if isinstance(n, (ast.For, ast.While)) and n.orelse:
            got["else у циклу"].append(line_ref(f, block_line(f, n.orelse[0].lineno, "else")))
        for t, k in ((ast.While, "while"), (ast.Continue, "continue"), (ast.Break, "break")):
            if isinstance(n, t):
                got[k].append(ref(f, n))
    return [Part(k, sorted_refs(v)) for k, v in got.items()]


@rule("lab1-scope")
def scope(tree: Tree) -> list[Part]:
    """A declaration counts where the function then assigns the name: `global x` only to read x changes nothing."""
    found = {ast.Global: [], ast.Nonlocal: []}
    for f, fn in tree.walk(*DEFS):
        body = list(own(fn))
        stored = {n.id for n in body if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del))}
        for n in body:
            if isinstance(n, (ast.Global, ast.Nonlocal)) and set(n.names) & stored:
                found[type(n)].append(ref(f, n))
    return [Part("global", sorted_refs(found[ast.Global])), Part("nonlocal у вкладеній функції", sorted_refs(found[ast.Nonlocal]))]


@rule("lab1-data-types")
def data_types(tree: Tree) -> list[Part]:
    """A type counts where a value of it is kept — assigned, returned, a default; `while True` is no «гра триває»."""
    docs, kept, loose = docstrings(tree), {}, {}
    for f, n in tree.walk(ast.Constant, ast.Call, ast.arguments, ast.Compare, *KEEP):
        if isinstance(n, ast.Constant) and id(n) not in docs:
            loose.setdefault(kind(n), []).append(ref(f, n))
        elif called(n, "float"):
            loose.setdefault("float", []).append(ref(f, n))
        for v in kept_values(n):
            kept.setdefault(kind(v), []).append(ref(f, v))
    return [Part(k, sorted_refs(kept.get(k) or ([] if k == "bool" else loose.get(k, [])))) for k in ("str", "int", "float", "bool", "None")]


def kept_values(n: ast.AST) -> list[ast.AST]:
    """What a statement keeps: the value assigned or returned, a default, what `is` compares with."""
    if isinstance(n, ast.arguments):
        vs = n.defaults + [d for d in n.kw_defaults if d]
    elif isinstance(n, ast.Compare):
        vs = n.comparators if any(isinstance(o, (ast.Is, ast.IsNot)) for o in n.ops) else []
    elif isinstance(n, KEEP):
        vs = list(data(n.value))
    else:
        vs = []
    return [v for v in vs if isinstance(v, ast.Constant) or isinstance(v, ast.Compare) and isinstance(n, ast.Assign)]  # alive = hp > 0


def data(v: ast.AST | None):
    """The value and what its literals hold: {'#': {'pass': False}} keeps a bool, foo(True) does not."""
    yield v
    for e in v.values if isinstance(v, ast.Dict) else v.elts if isinstance(v, (ast.Tuple, ast.List, ast.Set)) else []:
        yield from data(e)


def kind(n: ast.AST) -> str:
    if isinstance(n, ast.Compare):
        return "bool"
    v = n.value
    return "bool" if isinstance(v, bool) else "None" if v is None else type(v).__name__
