"""Lab 2, the syntax its tasks name: string methods, slices and comprehensions, unpacking, sets, dicts."""
import ast

from scan.rules.lab12util import (
    DEFS,
    called,
    method,
    modules,
    name_of,
    outside,
    root,
    sorted_refs,
    uses,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

SET_OPS = (ast.BitOr, ast.BitAnd, ast.Sub, ast.BitXor)


@rule("lab2-string-methods")
def string_methods(tree: Tree) -> list[Part]:
    """os.path.join, re.split, thread.join() are not a string's: a module's call or join without an argument is skipped."""
    mods, got = modules(tree), {k: [] for k in ("split", "strip", "join", "f")}
    for f, n in tree.walk(ast.Call, ast.JoinedStr):
        if isinstance(n, ast.JoinedStr):
            got["f"] += [ref(f, n)] if any(isinstance(v, ast.FormattedValue) for v in n.values) else []
        elif isinstance(n.func, ast.Attribute) and not module_call(n.func, mods):
            for k, names in (("split", ("split", "rsplit", "splitlines")), ("strip", ("strip", "lstrip", "rstrip")), ("join", ("join",))):
                if n.func.attr in names and (k != "join" or len(n.args) == 1):
                    got[k].append(ref(f, n))
    shown = sorted(sorted_refs(got["f"]), key=lambda r: not any(w in r.text for w in ("print(", "write(", "blit(", "draw", "text")))
    return [Part("split", sorted_refs(got["split"])), Part("strip", sorted_refs(got["strip"])), Part("join", sorted_refs(got["join"])),
            Part("f-рядок", shown)]  # an f-string the player reads before one in a raise


def module_call(func: ast.Attribute, mods: set[str]) -> bool:
    """re.split, os.path.join — a module's own; Path(p).read_text().splitlines() splits the string a call gave back."""
    v = func.value
    while isinstance(v, ast.Attribute):
        v = v.value
    return isinstance(v, ast.Name) and v.id in mods


@rule("lab2-slices-comprehensions")
def slices_comprehensions(tree: Tree) -> list[Part]:
    got = {k: [] for k in ("comp", "slice", "enumerate", "zip")}
    for f, n in tree.walk(ast.ListComp, ast.Subscript, ast.Call):
        if isinstance(n, ast.ListComp):
            got["comp"].append(ref(f, n))
        elif isinstance(n, ast.Subscript) and any(isinstance(s, ast.Slice) for s in ast.walk(n.slice)):
            got["slice"].append(ref(f, n))
        elif called(n, "enumerate", "zip"):
            got[n.func.id].append(ref(f, n))
    return [Part("спискове включення", sorted_refs(got["comp"])), Part("зріз", sorted_refs(got["slice"])),
            Part("enumerate", sorted_refs(got["enumerate"])), Part("zip", sorted_refs(got["zip"]))]


@rule("lab2-unpacking")
def unpacking(tree: Tree) -> list[Part]:
    """x, y = pos unpacks a value; `x, y = 0, 0` only packs and unpacks a literal, so it does not count."""
    pair, rest, loop = [], [], []
    for f, n in tree.walk(ast.Assign, ast.For, ast.comprehension):
        targets = n.targets if isinstance(n, ast.Assign) else [n.target]
        for t in targets:
            if not isinstance(t, (ast.Tuple, ast.List)):
                continue
            if any(isinstance(e, ast.Starred) for e in t.elts):
                rest.append(ref(f, t))
            elif isinstance(n, ast.Assign) and not isinstance(n.value, (ast.Tuple, ast.List)):
                pair.append(ref(f, n))
            elif not isinstance(n, ast.Assign):
                loop.append(ref(f, t))
    used = uses(tree, modules(tree))
    star = [(f, d) for f, d in tree.walk(*DEFS)
            if (d.args.vararg or d.args.kwarg) and (d.name == "__init__" or outside(used.get(d.name, []), [(f, d)]))]
    return [Part("x, y = pos", sorted_refs(pair) + sorted_refs(loop)), Part("first, *rest", sorted_refs(rest)),
            Part("*args чи **kwargs", sorted_refs(star))]


@rule("lab2-sets")
def sets(tree: Tree) -> list[Part]:
    """Only what a set is: a name given set(), {…} or a set comprehension — `a | b` of two flags or numbers is not a set's."""
    names = {name_of(t) for f, n in tree.walk(ast.Assign, ast.AnnAssign) if is_set(n.value) or is_set_hint(n)
             for t in (n.targets if isinstance(n, ast.Assign) else [n.target])} - {""}
    setish = lambda e: is_set(e) or name_of(e) in names
    add, has, ops = [], [], []
    for f, n in tree.walk(ast.Call, ast.Compare, ast.BinOp, ast.AugAssign):
        if method(n, "add", "update") and name_of(n.func.value) in names:
            add.append(ref(f, n))
        elif method(n, "union", "intersection", "difference", "symmetric_difference") and setish(n.func.value):
            ops.append(ref(f, n))
        elif isinstance(n, ast.Compare) and any(isinstance(o, (ast.In, ast.NotIn)) and setish(c) for o, c in zip(n.ops, n.comparators)):
            has.append(ref(f, n))
        elif isinstance(n, ast.BinOp) and isinstance(n.op, SET_OPS) and (setish(n.left) or setish(n.right)):
            ops.append(ref(f, n))
        elif isinstance(n, ast.AugAssign) and isinstance(n.op, SET_OPS) and name_of(n.target) in names:
            ops.append(ref(f, n))
            add += [ref(f, n)] if isinstance(n.op, ast.BitOr) else []
    return [Part("додавання в множину", sorted_refs(add)), Part("перевірка in", sorted_refs(has)), Part("|, & чи -", sorted_refs(ops))]


def is_set(v: ast.AST | None) -> bool:
    return isinstance(v, (ast.Set, ast.SetComp)) or called(v, "set", "frozenset")


def is_set_hint(n: ast.AST) -> bool:
    """visited: set[tuple] = …"""
    return isinstance(n, ast.AnnAssign) and any(name_of(e) in ("set", "Set", "frozenset") for e in ast.walk(n.annotation))


@rule("lab2-dict-tricks")
def dict_tricks(tree: Tree) -> list[Part]:
    """requests.get(url, …), os.environ.get(…) are a module's: get counts on a dict the game holds."""
    mods, comp, get, nested = modules(tree), [], [], []
    for f, n in tree.walk(ast.DictComp, ast.Call, ast.Dict):
        if isinstance(n, ast.DictComp):
            comp.append(ref(f, n))
            nested += [ref(f, n)] if isinstance(n.value, (ast.Dict, ast.DictComp)) else []
        elif method(n, "get") and len(n.args) == 2 and root(n.func.value) not in mods and not tk_text(n):
            get.append(ref(f, n))
        elif isinstance(n, ast.Dict) and sum(isinstance(v, ast.Dict) or called(v, "dict") for v in n.values) >= 2:
            nested.append(ref(f, n))
    return [Part("словникове включення", sorted_refs(comp)), Part("get зі значенням за замовчуванням", sorted_refs(get)),
            Part("словник словників", sorted_refs(nested))]


def tk_text(n: ast.Call) -> bool:
    """text.get("1.0", tk.END) reads a tkinter widget, not a dict."""
    return any(name_of(a) == "END" or isinstance(a, ast.Constant) and a.value in ("end", "1.0") for a in n.args)
