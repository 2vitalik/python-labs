"""Lab 4: generators, slices in an own class, files only through with, own exceptions."""
import ast

from scan.rules.lab3 import (
    DEFS,
    index,
    inside,
    methods,
    name_of,
    own_scope,
    subject,
    uniq,
)
from scan.rules.lab3a import instances
from scan.tree import File, Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {
    "generators-iterators": "генератор віддає послідовність гри (клітинки, сусідів, хвилі ворогів), а не службове — як-от дві координати для розпаковки",
}
CONSUMERS = {"list", "tuple", "set", "sorted", "sum", "any", "all", "max", "min", "next", "enumerate", "zip", "dict", "map", "filter", "join"}
FRAMEWORK = {"contextmanager", "asynccontextmanager", "fixture", "hookimpl"}  # yield there is not a sequence


def _hands_out(ix, fn) -> bool:
    """One by one: a yield in a loop, or yield from — two yields of x and y for unpacking are not a sequence."""
    return any(isinstance(n, ast.YieldFrom) or isinstance(n, ast.Yield) and any(
        isinstance(a, (ast.For, ast.While, ast.comprehension)) for a in _ancestors(ix, n, fn)) for n in own_scope(fn))


def _ancestors(ix, n, top):
    while (n := ix.parents.get(id(n))) is not None and n is not top:
        yield n


@rule("generators-iterators")
def generators(tree: Tree) -> list[Part]:
    ix = index(tree)
    depends = {subject(a) for _, n in ix.walk(ast.Call) if name_of(n.func) == "Depends" for a in n.args}  # FastAPI's get_db
    gens = [(f, fn) for f, fn in ix.walk(*DEFS) if _hands_out(ix, fn) and not {name_of(d) for d in fn.decorator_list} & FRAMEWORK
            and fn.name not in depends]
    gens.sort(key=lambda g: g[1].name == "__iter__")  # a function handing out cells before a class's iteration
    eaten = []
    for f, fn in gens:
        if fn.name == "__iter__":
            cls = ix.parents[id(fn)]
            held = instances(ix, {cls.name}) if isinstance(cls, ast.ClassDef) else None
            eaten += [ref(g, n) for g, n in ix.walk(ast.For, ast.Call, ast.Assign) if held and (
                isinstance(n, ast.For) and held(g, n.iter) or isinstance(n, ast.Call) and name_of(n.func) in CONSUMERS and any(held(g, a) for a in n.args)
                or isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple) and held(g, n.value))]
            continue
        for g, c in ix.calls(fn.name):
            p = ix.parents[id(c)]
            if isinstance(p, (ast.For, ast.comprehension)) and p.iter is c or isinstance(p, ast.YieldFrom) \
                    or isinstance(p, ast.Call) and name_of(p.func) in CONSUMERS and c in p.args:
                eaten.append(ref(g, c))
    return [Part("функція з yield", [ref(f, fn) for f, fn in gens]), Part("де генератор споживається", uniq(eaten))]


def _mentions_slice(fn) -> bool:
    return any(isinstance(n, ast.Name) and n.id == "slice" or isinstance(n, ast.Attribute) and n.attr in ("start", "stop", "step", "indices")
               for n in ast.walk(fn))


def _passes_key(fn) -> bool:
    """return self._cells[key]: a list behind it takes a slice as is."""
    key = [a.arg for a in fn.args.args[1:2]]
    return any(isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Name) and n.slice.id in key for n in own_scope(fn))


@rule("lab4-sequence-slices")
def slices(tree: Tree) -> list[Part]:
    ix = index(tree)
    owners = [(f, c) for f, c in ix.classes.values() if "__getitem__" in methods(c)]
    held = instances(ix, {c.name for _, c in owners})
    cut = [ref(f, n) for f, n in ix.walk(ast.Subscript) if isinstance(n.slice, ast.Slice) and isinstance(n.ctx, ast.Load) and (
        held(f, n.value) or isinstance(n.value, ast.Name) and n.value.id == "self" and any(
            g is f and inside(n, c) and not inside(n, methods(c)["__getitem__"]) for g, c in owners))]
    sure = [ref(f, methods(c)["__getitem__"]) for f, c in owners if _mentions_slice(methods(c)["__getitem__"])]
    loose = [ref(f, methods(c)["__getitem__"]) for f, c in owners if _passes_key(methods(c)["__getitem__"])]
    return [Part("__getitem__ зі slice", sure or loose or [ref(f, methods(c)["__getitem__"]) for f, c in owners], ok=bool(sure or loose and cut),
                 got="" if sure or loose and cut else "без slice" if owners else ""),
            Part("зріз у грі", cut)]


def _opens(n) -> bool:
    """open(…), io.open(…), path.open(…) — not Image.open or webbrowser.open."""
    if not isinstance(n, ast.Call):
        return False
    f = n.func
    return isinstance(f, ast.Name) and f.id == "open" or isinstance(f, ast.Attribute) and f.attr == "open" and (
        subject(f.value) in ("io", "codecs") or isinstance(f.value, ast.Call) and name_of(f.value) == "Path"
        or any(w in subject(f.value).lower() for w in ("path", "file")))


@rule("lab4-with-files")
def with_files(tree: Tree) -> list[Part]:
    ix = index(tree)
    held = {id(i.context_expr) for _, w in ix.walk(ast.With, ast.AsyncWith) for i in w.items}
    # open in __enter__ of an own context manager, or before the yield of a @contextmanager, is closed by its exit
    managers = [fn for _, fn in ix.walk(*DEFS) if fn.name == "__enter__" or {name_of(d) for d in fn.decorator_list} & FRAMEWORK]
    inner = [(f, n) for f, n in ix.walk(ast.Call) if _opens(n) and id(n) in held]
    bare = [(f, n) for f, n in ix.walk(ast.Call) if _opens(n) and id(n) not in held and not any(ix.under(n, m) for m in managers)]
    return [Part("with open(…)", [ref(f, n) for f, n in inner]),
            Part("без open поза with", [ref(f, n) for f, n in bare], ok=bool(inner) and not bare, got=f"{len(bare)} без with" if bare else "")]


@rule("custom-exceptions")
def exceptions(tree: Tree) -> list[Part]:
    ix = index(tree)
    mine = ix.exceptions
    raised = [(f, n) for f, n in ix.walk(ast.Raise) if n.exc is not None and name_of(n.exc) in mine]
    names = {name_of(n.exc) for _, n in raised}
    caught = [(f, h) for f, h in ix.walk(ast.ExceptHandler) if h.type is not None and {subject(x) for x in ast.walk(h.type)} & mine]
    tries = sorted(ix.walk(ast.Try, ast.TryStar), key=lambda ft: not any(h in ft[1].handlers for _, h in caught))
    fin = [(f, t) for f, t in tries if t.finalbody]
    return [Part("власний клас помилки", [ref(*ix.classes[k]) for k in names] or [ref(*ix.classes[k]) for k in mine], ok=bool(names),
                 got="не кидається" if mine and not names else ""),
            Part("raise … from …", [ref(f, n) for f, n in raised if n.cause is not None and not isinstance(n.cause, ast.Constant)]),
            Part("except свого винятку", [ref(f, h) for f, h in caught]),
            Part("finally", [_finally(f, t) for f, t in fin])]


def _finally(f: File, t: ast.Try) -> Ref:
    line = t.finalbody[0].lineno - 1
    while line > t.lineno and not f.lines[line - 1].strip().startswith("finally"):
        line -= 1
    return Ref(f.path, line, line, f.lines[line - 1].strip()[:120])
