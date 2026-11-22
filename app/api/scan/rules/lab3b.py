"""Lab 3: classes of the main entities, a base class with heirs, __init__ and __str__ / __repr__."""
import ast

from scan.rules.lab3 import (
    Index,
    dunder,
    index,
    inside,
    methods,
    name_of,
    stateful,
    subject,
)
from scan.rules.lab3a import elements, instances
from scan.tree import File, Tree, ref
from scan.types import Part, rule

DOUBT = {
    "lab3-classes": "серед класів є гра чи поле і гравець чи елемент клітинки — головні сутності гри, а не лише допоміжні (кнопка, меню, екран)",
    "lab3-base-class": "базовий клас — елемент поля (клітинка, предмет, ворог), а не екран, віджет чи мережевий пакет; знайдений виклик іде саме на обʼєкт цієї ієрархії",
}


@rule("lab3-classes")
def classes(tree: Tree) -> list[Part]:
    ix = index(tree)
    good = sorted(((f, c) for k, (f, c) in ix.classes.items() if k not in ix.exceptions and stateful(c)
                   and any(not dunder(m) for m in methods(c))), key=lambda fc: -len(methods(fc[1])))
    names = {c.name for _, c in good}
    made = {}
    for f, n in ix.walk(ast.Call):
        k = name_of(n.func)
        if k in names and isinstance(n.func, (ast.Name, ast.Attribute)) and not ix.under(n, ix.classes[k][1]):
            made.setdefault(k, ref(f, n))
    return [Part("класи зі станом і методами", [ref(f, c) for f, c in good], ok=len(good) >= 2, got=f"{len(good)} з 2"),
            Part("створення обʼєктів", list(made.values()), ok=len(made) >= 2, got=f"{len(made)} з 2")]


def type_checks(ix: Index, kinds: set[str]) -> list[tuple[File, ast.AST]]:
    """isinstance(x, Wall), type(x) is Wall, x.__class__.__name__ == "Wall": the game asking which type it is."""
    out = []
    for f, n in ix.walk(ast.Call, ast.Compare):
        if isinstance(n, ast.Call) and name_of(n.func) == "isinstance" and len(n.args) == 2:
            hit = {subject(x) for x in ast.walk(n.args[1])} & kinds
        elif isinstance(n, ast.Compare):
            sides = [n.left, *n.comparators]
            typed = any(isinstance(s, ast.Call) and name_of(s.func) == "type" or "__class__" in ast.unparse(s) for s in sides)
            hit = typed and ({subject(s) for s in sides} | {s.value for s in sides if isinstance(s, ast.Constant)}) & kinds
        else:
            hit = None
        if hit:
            out.append((f, n))
    return out


@rule("lab3-base-class")
def base_class(tree: Tree) -> list[Part]:
    ix = index(tree)
    best = (False, False, 0, 0, None, None, [])  # two overriders, own root, overriders, heirs, base, method, [(file, def)]
    for k, (f, c) in ix.classes.items():
        kin = ix.heirs(k)
        if k in ix.exceptions or len(kin) < 2:
            continue
        own = not ix.external(k)  # a cell's base is the game's own; arcade.View's heirs are screens
        for m in [m for m in methods(c) if not dunder(m)] or [None]:
            over = [(ix.classes[h][0], methods(ix.classes[h][1])[m]) for h in kin if m in methods(ix.classes[h][1])]
            best = max(best, (len(over) >= 2, own, len(over), len(kin), k, m, over), key=lambda b: b[:4])
    *_, base, m, over = best
    if not base:
        return [Part("базовий клас"), Part("два нащадки перевизначають метод"), Part("виклик методу без isinstance")]
    bf, bc = ix.classes[base]
    defs = [d for _, d in over] + [methods(bc)[m]] if over else []
    calls = [(f, n) for f, n in ix.calls(m) if isinstance(n.func, ast.Attribute) and name_of(n.func.value) != "super"
             and not any(ix.under(n, d) for d in defs)] if len(over) >= 2 else []
    calls.sort(key=lambda fn: subject(fn[1].func.value) in ("self", "cls"))  # the game's call before the class's own
    asks = type_checks(ix, {ix.parents[id(d)].name for _, d in over})  # isinstance(x, Floor) for a free cell is not a dispatch
    return [Part("базовий клас", [ref(bf, bc)]),
            Part("два нащадки перевизначають метод", [ref(f, d) for f, d in over], ok=len(over) >= 2, got=f"{len(over)} з 2"),
            Part("виклик методу без isinstance", [ref(f, n) for f, n in asks or calls], ok=bool(calls) and not asks,
                 got="гра питає тип" if asks and calls else "")]


@rule("lab3-init-str")
def init_str(tree: Tree) -> list[Part]:
    ix = index(tree)
    own = [(f, c) for k, (f, c) in ix.classes.items() if k not in ix.exceptions]
    inits = [(f, methods(c)["__init__"]) for f, c in own if "__init__" in methods(c) and stateful(c)]
    shown = [(f, c, d) for f, c in own for k, d in methods(c).items() if k in ("__str__", "__repr__")]
    kinds = {c.name for _, c, _ in shown}
    held = instances(ix, kinds, holders=True)
    direct = instances(ix, kinds) | elements(ix, held)
    lows = tuple(k.lower() for k in kinds) or ("\0",)

    def shows(f, n, a) -> bool:
        if isinstance(a, ast.Subscript):
            return held(f, a, deep=True)
        if subject(a) == "self" and isinstance(a, ast.Name):  # str(self) in another method of that class
            return any(g is f and inside(n, c) for g, c, _ in shown) and not any(g is f and inside(n, d) for g, _, d in shown)
        # str(tile) on a grid a factory filled: the name is all there is to go by, so only in a call, not in an f-string
        named = isinstance(a, ast.Name) and isinstance(n, ast.Call) and a.id.lower().endswith(lows)
        return direct(f, a) or named

    printed = []
    for f, n in ix.walk(ast.Call, ast.FormattedValue):
        if isinstance(n, ast.FormattedValue):
            args = [n.value]
        elif name_of(n.func) in ("print", "str", "repr", "format") and isinstance(n.func, ast.Name):
            args = n.args
        else:
            args = [n.func.value] if isinstance(n.func, ast.Attribute) and n.func.attr in ("__str__", "__repr__") else []
        if any(shows(f, n, a) for a in args):
            printed.append((f, n))
    printed.sort(key=lambda fn: not (isinstance(fn[1], ast.Call) and name_of(fn[1].func) == "print"))
    return [Part("__init__", [ref(f, d) for f, d in inits]),
            Part("__str__ чи __repr__", [ref(f, d) for f, _, d in shown]),
            Part("друк обʼєкта", [ref(f, n) for f, n in printed] if shown else [])]
