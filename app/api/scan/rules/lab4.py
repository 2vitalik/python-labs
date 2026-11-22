"""Lab 4, extra: a closure — a factory of functions; an own decorator. The two are told apart by the @."""
import ast

from scan.rules.lab3 import DEFS, index, name_of, own_scope, subject, uniq
from scan.tree import File, Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {"lab4-decorator": "Декоратор має внутрішню функцію-обгортку (wrapper), яка викликає обгорнуту функцію;"
                            " реєстратор, що лише записує функцію й повертає її, картці не відповідає."}


def _params(fn) -> set[str]:
    a = fn.args
    return {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs + [a.vararg, a.kwarg] if x}


def _bound(fn) -> set[str]:
    """Names a function binds itself: parameters and assignments in its own body (nonlocal ones belong to the outer)."""
    outer = {x for n in own_scope(fn) if isinstance(n, ast.Nonlocal) for x in n.names}
    return (_params(fn) | {n.id for n in own_scope(fn) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}) - outer


def _remembers(inner, outer) -> bool:
    """The inner function reads a variable of the outer one — not just self (a lambda calling self.move is no closure)."""
    free = {n.id for n in ast.walk(inner) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)} - _bound(inner)
    free |= {x for n in ast.walk(inner) if isinstance(n, ast.Nonlocal) for x in n.names}  # nonlocal left; left -= 1 reads nothing
    return bool(free & _bound(outer) - {"self", "cls"})


def _returned(fn) -> list:
    """What a function hands back: return f, return lambda …, return start, tick, get, return {"w": up}."""
    out = []
    for n in own_scope(fn):
        if isinstance(n, ast.Return) and n.value is not None:
            v = n.value
            out += v.elts if isinstance(v, (ast.Tuple, ast.List)) else [x for x in v.values if x] if isinstance(v, ast.Dict) else [v]
    return out


def _decorators(tree: Tree) -> set[str]:
    return {name_of(d) for _, n in index(tree).walk(*DEFS, ast.ClassDef, tests=True) for d in n.decorator_list}


@rule("lab4-closures")
def closures(tree: Tree) -> list[Part]:
    ix, used_as_at = index(tree), _decorators(tree)
    factories = []
    for f, fn in ix.walk(*DEFS):
        up = ix.scope(fn)
        if fn.name in used_as_at or up is not None and getattr(up, "name", "") in used_as_at:  # a decorator has its own card
            continue
        inner = {n.name: n for n in fn.body if isinstance(n, DEFS)}
        made = [inner[x.id] if isinstance(x, ast.Name) and x.id in inner else x for x in _returned(fn)]
        if any(isinstance(m, (*DEFS, ast.Lambda)) and _remembers(m, fn) for m in made):
            factories.append((f, fn))
    calls = []
    for f, fn in factories:
        for g, c in ix.calls(fn.name):
            if not ix.under(c, fn) and (at := _call_site(ix, g, c)):
                calls.append(at)
    return [Part("фабрика повертає функцію", [ref(f, fn) for f, fn in factories]), Part("виклик створеної функції", uniq(calls))]


def _source(n) -> str:
    """Whose value a call or a read takes: h → h, handlers[k] → handlers, handlers.get(k) → handlers."""
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "get":
        n = n.func.value
    return subject(n, True)


def _call_site(ix, f: File, c: ast.Call) -> Ref | None:
    """Where what the factory made gets called: make(d)(), h = make(d); h(), {k: make(k)}[key](), tile["action"](…),
    or handed on as a callback."""
    child, p, key = c, ix.parents[id(c)], None
    if isinstance(p, ast.Call):
        return ref(f, p)
    while isinstance(p, (ast.Dict, ast.List, ast.Tuple, ast.Set, ast.DictComp, ast.ListComp)):
        if isinstance(p, ast.Dict) and child in p.values and key is None:
            key = p.keys[p.values.index(child)]
        child, p = p, ix.parents[id(p)]
    if isinstance(p, ast.keyword):
        return ref(f, ix.parents[id(p)])
    names = set()
    if isinstance(p, (ast.Assign, ast.AnnAssign)):
        targets = p.targets if isinstance(p, ast.Assign) else [p.target]
        names = ({subject(t, True) for t in targets} | {subject(e) for t in targets if isinstance(t, ast.Tuple) for e in t.elts}) - {""}
        # "" of a tuple target must not match a lambda's "" here: is_wall = lambda … is no handler (audit T401)
        names |= {subject(t) for g, a in ix.walk(ast.Assign) if g is f and _source(a.value) in names for t in a.targets}  # h = handlers.get(k)
    names -= {""}
    word = key.value if isinstance(key, ast.Constant) else None
    for g, n in ix.walk(ast.Call):
        if n is not c and (g is f and _source(n.func) in names or word and isinstance(n.func, ast.Subscript)
                           and isinstance(n.func.slice, ast.Constant) and n.func.slice.value == word):
            return ref(g, n)
    return None


def _shape(fn) -> str:
    """wrapper: def d(f): def w(*a): … f(*a) …; return w · factory: def d(arg): def deco(f): …; return deco · plain: returns its parameter."""
    params = _params(fn) - {"self", "cls"}
    inner = {n.name: n for n in fn.body if isinstance(n, DEFS)}
    for x in _returned(fn):
        w = inner.get(x.id) if isinstance(x, ast.Name) else None
        if w and any(isinstance(n, ast.Call) and subject(n.func) in params for n in ast.walk(w)):
            return "wrapper"
        if w and _shape(w):
            return "factory"
        if isinstance(x, ast.Name) and x.id in params and len(params) == 1:
            return "plain"
    return ""


@rule("lab4-decorator")
def decorator(tree: Tree) -> list[Part]:
    ix = index(tree)
    own = {}
    for f, fn in ix.walk(*DEFS):
        if (s := _shape(fn)) and fn.name not in own:
            own[fn.name] = (s, f, fn)
    uses = [(f, d) for f, n in ix.walk(*DEFS) for d in n.decorator_list if name_of(d) in own]
    names = {name_of(d) for _, d in uses}
    defs = sorted((v for k, v in own.items() if k in names), key=lambda v: v[0] != "wrapper")
    return [Part("свій декоратор", [ref(f, fn) for _, f, fn in defs]),
            Part("два місця з @", [ref(f, d) for f, d in uses], ok=len(uses) >= 2, got=f"{len(uses)} з 2")]
