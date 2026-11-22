"""Lab 3, extra: underscores, comparison, the field as a container, @property with a setter."""
import ast
from collections import defaultdict

from scan.rules.lab3 import (
    DEFS,
    dunder,
    index,
    inside,
    methods,
    name_of,
    own_scope,
    subject,
    uniq,
)
from scan.rules.lab3a import instances
from scan.tree import Tree, ref
from scan.types import Part, rule

DOUBT = {
    "lab3-eq-hash": "__eq__, __hash__ і __lt__ справді працюють у грі: обʼєкти порівнюються ==, лежать у set чи ключем dict, сортуються без key",
}


@rule("lab3-underscores")
def underscores(tree: Tree) -> list[Part]:
    ix = index(tree)
    found = {"_": {}, "__": {}}  # name → (rank, ref): an attribute before a method
    for f, c in ix.classes.values():
        for n in ast.walk(c):
            if isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store) and subject(n.value) in ("self", "cls"):
                name, rank = n.attr, 0
            elif isinstance(n, DEFS) and ix.parents[id(n)] is c:
                name, rank = n.name, 1
            else:
                continue
            if name.startswith("_") and name != "_" and not dunder(name):
                found["__" if name.startswith("__") else "_"].setdefault(name, (rank, ref(f, n)))
    blank = [ref(f, n) for f, n in ix.walk(ast.Name, ast.arg) if (n.id if isinstance(n, ast.Name) else n.arg) == "_"
             and not isinstance(getattr(n, "ctx", ast.Store()), ast.Load)]
    pick = lambda d: [r for _, r in sorted(d.values(), key=lambda x: x[0])]
    return [Part("_x — внутрішній атрибут", pick(found["_"])), Part("__x — name mangling", pick(found["__"])), Part("_ для непотрібного", uniq(blank))]


@rule("lab3-eq-hash")
def eq_hash(tree: Tree) -> list[Part]:
    ix = index(tree)
    eq, hsh, lt = [], [], []
    for k, (f, c) in ix.classes.items():
        m = methods(c)
        if k in ix.exceptions or not ix.used(k, (f, c)):
            continue
        if "__eq__" in m:
            eq.append(ref(f, m["__eq__"]))
            if "__hash__" in m:
                hsh.append(ref(f, m["__hash__"]))
        lt += [ref(f, m[o]) for o in ("__lt__", "__le__", "__gt__", "__ge__") if o in m][:1]
    return [Part("__eq__", eq), Part("__hash__ поруч з __eq__", hsh), Part("__lt__", lt)]


def _len(n):
    return n.args[:1] if isinstance(n, ast.Call) and name_of(n.func) == "len" and isinstance(n.func, ast.Name) else []


def _item(n):
    return [n.value] if isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Load) and not isinstance(n.slice, ast.Slice) else []


def _iter(n):
    if isinstance(n, (ast.For, ast.comprehension)):
        return [n.iter]
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("list", "tuple", "set", "sorted", "enumerate", "sum", "any", "all"):
        return n.args[:1]
    return [n.value] if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple) or isinstance(n, ast.Starred) else []


def _in(n):
    return [x for op, x in zip(n.ops, n.comparators) if isinstance(op, (ast.In, ast.NotIn))] if isinstance(n, ast.Compare) else []


@rule("lab3-container-methods")
def container(tree: Tree) -> list[Part]:
    ix = index(tree)
    parts = []
    for dn, label, pick in [("__len__", "__len__ і len(поле)", _len), ("__getitem__", "__getitem__ і поле[…]", _item),
                            ("__iter__", "__iter__ і for", _iter), ("__contains__", "__contains__ і in", _in)]:
        best = (False, [], [])  # used, [def], [uses] — the class whose objects the game uses goes first
        for f, c in [(f, c) for f, c in ix.classes.values() if dn in methods(c)]:
            held, uses = instances(ix, {c.name}), []
            for g, n in ix.walk(ast.Call, ast.Subscript, ast.Compare, ast.For, ast.comprehension, ast.Assign, ast.Starred):
                for x in pick(n):
                    mine = isinstance(x, ast.Name) and x.id == "self" and g is f and inside(x, c) and not inside(x, methods(c)[dn])
                    if mine or held(g, x):
                        uses.append(ref(g, x if isinstance(n, ast.comprehension) else n))
            best = max(best, (bool(uses), [ref(f, methods(c)[dn])], uses), key=lambda b: (b[0], bool(b[1]), len(b[2])))
        used, defs, uses = best
        parts.append(Part(label, defs + uses[:2], ok=used, got="не вжито" if defs and not used else ""))
    return parts


def _computed(fn) -> bool:
    """Returns a value it works out: not just self._hp, not a Protocol's «...»."""
    return any(isinstance(n, ast.Return) and n.value is not None and not isinstance(n.value, (ast.Attribute, ast.Name, ast.Constant))
               for n in own_scope(fn)) or sum(not isinstance(n, (ast.Expr, ast.Pass)) for n in fn.body) > 1


def _checks(fn, cls, depth: int = 2) -> bool:
    """A guard in the setter, or in the method of its class it hands the value to (self._validate(v))."""
    own = methods(cls) if isinstance(cls, ast.ClassDef) else {}
    return any(isinstance(n, (ast.If, ast.IfExp, ast.Raise, ast.Assert)) or isinstance(n, ast.Call) and (
        name_of(n.func) in ("max", "min") or depth and name_of(n.func) in own and own[name_of(n.func)] is not fn
        and _checks(own[name_of(n.func)], cls, depth - 1)) for n in own_scope(fn))


@rule("lab3-property")
def properties(tree: Tree) -> list[Part]:
    ix = index(tree)
    getters = [(f, n) for f, n in ix.walk(*DEFS) if {"property", "cached_property"} & {name_of(d) for d in n.decorator_list}]
    setters = [(f, n) for f, n in ix.walk(*DEFS) if any(isinstance(d, ast.Attribute) and d.attr == "setter" for d in n.decorator_list)]
    computed = [(f, g) for f, g in getters if _computed(g)]
    checked = [(f, s) for f, s in setters if _checks(s, ix.parents[id(s)])]
    names, defs = {g.name for _, g in getters}, getters + setters
    owners = defaultdict(set)  # property → the classes that have it, heirs included
    for _, g in getters:
        if isinstance(c := ix.parents[id(g)], ast.ClassDef):
            owners[g.name] |= {c.name, *ix.heirs(c.name)}
    held = {k: instances(ix, ks) for k, ks in owners.items()}
    sure = {g.name for _, g in computed}

    def rank(f, n):  # player.is_alive on an object of that class first, a bare name match last
        mine = n.attr in held and (held[n.attr](f, n.value) or subject(n.value) == "self"
                                   and any(ix.under(n, ix.classes[k][1]) for k in owners[n.attr] if k in ix.classes))
        return (not mine, n.attr not in sure)
    reads = [(f, n) for f, n in ix.walk(ast.Attribute) if n.attr in names and not any(g is f and inside(n, d) for g, d in defs)
             and not (isinstance(p := ix.parents[id(n)], ast.Call) and p.func is n)]
    reads.sort(key=lambda fn: rank(*fn))
    return [Part("обчислювана @property", [ref(f, g) for f, g in computed or getters], ok=bool(computed),
                 got="лише повертає атрибут" if getters and not computed else ""),
            Part("setter з перевіркою", [ref(f, s) for f, s in checked or setters], ok=bool(checked),
                 got="без перевірки" if setters and not checked else ""),
            Part("звернення без дужок", [ref(f, n) for f, n in reads])]
