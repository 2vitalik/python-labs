"""Python features past the labs, the game's own logic: one seeded generator, input that cannot crash it, named constants."""
import ast

from scan.rules.pyast import (
    FUNCS,
    calls,
    dedupe,
    dotted,
    guarded,
    parents,
    text,
    up,
    used,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

DOUBT = {"input-robust": "Невідома клавіша чи команда не обриває гру: її пропускають або перепитують.",
         "named-constants": "Розмір поля, символи клітинок, клавіші, швидкість — константи, і ці значення не стоять голими посеред логіки."}

RANDOM_FNS = {"random", "randint", "choice", "choices", "shuffle", "randrange", "sample", "uniform", "gauss"}


def int_arg(call: ast.Call) -> bool:
    return any(isinstance(a, ast.Constant) and type(a.value) is int for a in call.args)


@rule("random-seed")
def random_seed(tree: Tree) -> list[Part]:
    gens, passed, bare, fixed, rngs, instance = [], [], [], [], set(), False
    for _, a in tree.walk(ast.Assign):
        if isinstance(a.value, ast.Call) and dotted(a.value.func).split(".")[-1] == "Random":
            rngs |= {dotted(t) for t in a.targets}
    for f, fn in tree.walk(*FUNCS):  # Random(seed) of a parameter: the engine gets the seed and owns the generator
        params = {a.arg for a in fn.args.args + fn.args.kwonlyargs}
        passed += [ref(f, c) for c in ast.walk(fn) if isinstance(c, ast.Call) and dotted(c.func).split(".")[-1] == "Random"
                   and c.args and dotted(c.args[0]).split(".")[-1] in params]
    pars = {f.path: parents(f) for f in tree.files if not f.test}
    for f, call, name in calls(tree, tests=True):
        par = pars.get(f.path, {})
        if name in ("random.Random", "random.seed") and call.args:
            if not f.test:
                gens.append(ref(f, call))
                instance |= name == "random.Random"
            if int_arg(call):
                fixed.append(ref(f, call))
        elif any(k.arg == "seed" and isinstance(k.value, ast.Constant) and type(k.value.value) is int for k in call.keywords) \
                or name.endswith(".add_argument") and any(text(a) == "--seed" for a in call.args):
            fixed.append(ref(f, call))
        if f.test:
            continue
        args = [*call.args, *(k.value for k in call.keywords)]
        if any(dotted(a) in rngs or isinstance(a, ast.Call) and dotted(a.func).split(".")[-1] == "Random" for a in args):
            passed.append(ref(f, call))
        stmt = next((p for p in up(call, par) if isinstance(p, ast.stmt)), None)
        if name.startswith("random.") and name[7:] in RANDOM_FNS and not (isinstance(stmt, ast.Assign) and "seed" in dotted(stmt.targets[0]).lower()):
            bare.append(ref(f, call))  # drawing the seed itself is fine
    return [Part("random.Random(seed)", gens), Part("генератор передається двіжку", dedupe(passed)),
            Part("уся випадковість через нього", bare if instance else [], ok=bool(gens) and not (instance and bare),
                 got=f"{len(bare)} викликів random.* повз нього" if instance and bare else ""),
            Part("фіксований seed у тесті чи запуску", fixed)]


@rule("input-robust")
def input_robust(tree: Tree) -> list[Part]:
    ctrl_c, fine, loose = [], [], []
    for f, h in tree.walk(ast.ExceptHandler):
        types = h.type.elts if isinstance(h.type, ast.Tuple) else [h.type]
        if any(t is not None and dotted(t).endswith("KeyboardInterrupt") for t in types):
            ctrl_c.append(ref(f, h))
    for f in tree.files:
        if f.test:
            continue
        par = parents(f)
        for fn in [f.ast, *(n for n in ast.walk(f.ast) if isinstance(n, FUNCS))]:
            asked = {t.id for a in ast.walk(fn) if isinstance(a, ast.Assign) and any(isinstance(c, ast.Call) and dotted(c.func) == "input" for c in ast.walk(a.value))
                     for t in a.targets if isinstance(t, ast.Name)}
            checked = {dotted(c.func.value) for c in ast.walk(fn) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
                       and c.func.attr in {"isdigit", "isnumeric", "isdecimal"}}
            for c in ast.walk(fn):
                if not (isinstance(c, ast.Call) and dotted(c.func) in ("int", "float") and c.args):
                    continue
                a = c.args[0]
                if any(isinstance(x, ast.Call) and dotted(x.func) == "input" for x in ast.walk(a)) or dotted(a) in asked:
                    (fine if guarded(c, par, "ValueError") or dotted(a) in checked else loose).append(ref(f, c))
    fine, loose = dedupe(fine), dedupe(loose)
    return [Part("Ctrl+C: except KeyboardInterrupt", ctrl_c),
            Part("текст замість числа: except ValueError", loose or fine, ok=not loose,
                 got=f"{len(loose)} з {len(fine) + len(loose)} без перевірки" if loose else "" if fine else "гра не питає чисел")]


def upper(name: str) -> bool:
    return name.isupper() and name.replace("_", "").isalnum() and not name.startswith("_")


def distinctive(v) -> bool:
    """A value that, met bare in logic, is surely the constant: a size or speed past 10, a cell symbol or a key."""
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return abs(v) >= 10
    if isinstance(v, float):
        return v not in (0.0, 0.5, 1.0, 2.0)
    return isinstance(v, str) and 0 < len(v.strip()) <= 2


def scalar(v: ast.AST | None):
    """What the card names — a size, a speed, a colour, a cell symbol, a key; None for a title, a path, a table, a call."""
    try:
        v = ast.literal_eval(v) if v is not None else None
    except (ValueError, TypeError, SyntaxError, RecursionError):
        return None
    if isinstance(v, str):
        s = v.strip()
        return v if s and (len(s) <= 3 or s.startswith("\x1b")) else None  # a symbol, a key, a terminal colour
    number = isinstance(v, (int, float)) and not isinstance(v, bool)
    return v if number or isinstance(v, tuple) and v and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v) else None


def in_logic(c: ast.Constant, par: dict) -> bool:
    """The value takes part in a decision or a computation: compared, counted with, indexed by, a loop bound — not a font size or a text."""
    p = par.get(c)
    if isinstance(p, ast.UnaryOp):
        c, p = p, par.get(p)
    if any(isinstance(x, ast.JoinedStr) or isinstance(x, ast.Call) and dotted(x.func) in ("print", "input") for x in up(c, par)):
        return False
    return isinstance(p, (ast.Compare, ast.BinOp, ast.MatchValue, ast.AugAssign)) or isinstance(p, ast.Subscript) and p.slice is c \
        or isinstance(p, ast.Call) and dotted(p.func) == "range"


@rule("named-constants")
def named_constants(tree: Tree) -> list[Part]:
    consts, names = {}, used(tree)
    for f in tree.files:
        if f.test:
            continue
        config = f.path.rsplit("/", 1)[-1].startswith(("config", "settings", "const"))
        for n in f.ast.body:
            if isinstance(n, (*FUNCS, ast.ClassDef)) and not config:
                break  # «на початку модуля»: before the first def or class
            target = n.targets[0] if isinstance(n, ast.Assign) and len(n.targets) == 1 else n.target if isinstance(n, ast.AnnAssign) else None
            v = scalar(getattr(n, "value", None))
            if isinstance(target, ast.Name) and upper(target.id) and target.id in names and v is not None:
                consts[target.id] = (ref(f, n), v)
    values = {(type(v), v) for _, v in consts.values() if distinctive(v)}
    bare = []
    for f in tree.files:
        if f.test:
            continue
        par = parents(f)
        for fn in (n for n in ast.walk(f.ast) if isinstance(n, FUNCS)):
            bare += [ref(f, c) for c in ast.walk(fn) if isinstance(c, ast.Constant) and (type(c.value), c.value) in values and in_logic(c, par)]
    bare = dedupe(bare)
    return [Part("чотири константи ВЕЛИКИМИ_ЛІТЕРАМИ", [r for r, _ in consts.values()], ok=len(consts) >= 4, got=f"{len(consts)} з 4"),
            Part("ці значення не стоять голими в логіці", bare, ok=len(consts) >= 4 and not bare, got=f"{len(bare)} голих" if bare else "")]
