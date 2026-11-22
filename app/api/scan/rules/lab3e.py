"""Lab 3, extra: mixins with super() through the chain; class and static methods, a class attribute."""
import ast

from scan.rules.lab3 import (
    PLAIN,
    dunder,
    index,
    inside,
    methods,
    name_of,
    own_scope,
    subject,
    super_init,
)
from scan.tree import Tree, ref
from scan.types import Part, rule


@rule("lab3-mixins")
def mixins(tree: Tree) -> list[Part]:
    ix = index(tree)
    real = {k: [b for b in bs if b not in PLAIN] for k, bs in ix.bases.items()}
    sole = {bs[0] for bs in real.values() if len(bs) == 1}  # a base someone has alone is a main base, not a mixin
    multi = [k for k, bs in real.items() if len(bs) >= 2]

    def adds(b):  # a method (or a property) of the mixin the game uses from outside it
        f, c = ix.classes[b]
        return next((ref(f, m) for k, m in methods(c).items() if not dunder(k) and ix.used(k, (f, c))), None)

    mix = {b: adds(b) for k in multi for b in real[k] if b in ix.classes and (b.endswith("Mixin") or b not in sole)}
    mix = {b: r for b, r in mix.items() if r}
    hosts = sorted((k for k in multi if set(real[k]) & set(mix)), key=lambda k: -len(set(real[k]) & set(mix)))
    chain, broken = [], ""
    for k in hosts:
        f, c = ix.classes[k]
        if "__init__" in methods(c) and (call := super_init(methods(c)["__init__"])):
            gaps = [b for b in real[k] if b in mix and "__init__" in methods(ix.classes[b][1]) and not super_init(methods(ix.classes[b][1])["__init__"])]
            chain.append((not gaps, ref(f, call)))
            broken = broken or (f"рветься в {gaps[0]}" if gaps else "")
    chain.sort(key=lambda x: not x[0])
    return [Part("два міксини з методами", [ref(*ix.classes[b]) for b in mix], ok=len(mix) >= 2, got=f"{len(mix)} з 2"),
            Part("клас із двома батьками", [ref(*ix.classes[k]) for k in hosts]),
            Part("super().__init__() через увесь ланцюжок", [r for _, r in chain], ok=any(ok for ok, _ in chain), got="" if any(ok for ok, _ in chain) else broken)]


MAKERS = ("from_", "load", "create", "new", "make", "build", "parse", "random", "default", "empty")


def _builds(m, c) -> bool:
    """A second constructor: cls(…), Level(…), -> Level, or a from_… that returns what it made."""
    k = c.name
    if m.returns is not None and (subject(m.returns) in (k, "Self") or isinstance(m.returns, ast.Constant) and m.returns.value == k):
        return True
    return any(isinstance(n, ast.Call) and (isinstance(n.func, ast.Name) and n.func.id in ("cls", k)) for n in ast.walk(m)) \
        or m.name.startswith(MAKERS) and any(isinstance(n, ast.Return) and isinstance(n.value, ast.Call) for n in own_scope(m))


def _level(c) -> dict:
    """Attributes of the class itself; a dataclass's annotated lines are fields of the objects."""
    data = any(name_of(d) == "dataclass" for d in c.decorator_list)
    return {t.id: n for n in c.body if isinstance(n, ast.Assign) or isinstance(n, ast.AnnAssign) and n.value is not None and not data
            for t in (n.targets if isinstance(n, ast.Assign) else [n.target]) if isinstance(t, ast.Name) and not dunder(t.id)}


@rule("lab3-classmethods")
def class_static(tree: Tree) -> list[Part]:
    ix = index(tree)
    cms, sms, attrs = [], [], []
    for k, (f, c) in ix.classes.items():
        for m in methods(c).values():
            decos = {name_of(d) for d in m.decorator_list}
            used = any(not ix.under(n, m) for _, n in ix.calls(m.name))
            if "classmethod" in decos:
                builds = _builds(m, c)
                cms.append((not (builds and used), "не вжито" if builds else "не конструктор", ref(f, m)))
            if "staticmethod" in decos:
                sms.append((not used, "не вжито", ref(f, m)))
    levels = {k: _level(c) for k, (f, c) in ix.classes.items()}
    live = set()
    for g, n in ix.walk(ast.AugAssign, ast.Assign, ast.Call):  # Cls.count += 1, cls.registry[symbol] = cls, type(self).seen.add(…)
        t = n.target if isinstance(n, ast.AugAssign) else n.targets[0] if isinstance(n, ast.Assign) else \
            n.func.value if isinstance(n.func, ast.Attribute) and n.func.attr in ("append", "add", "update", "setdefault") else None
        sub = isinstance(t, ast.Subscript) or isinstance(n, ast.Call)
        t = t.value if isinstance(t, ast.Subscript) else t
        if not isinstance(t, ast.Attribute) or not (sub or isinstance(n, ast.AugAssign)):
            continue
        who = "type" if name_of(t.value) == "type" else subject(t.value)
        for k, level in levels.items():  # self.count += 1 makes an attribute of the object: not a counter
            f, c = ix.classes[k]
            if t.attr in level and (who == k or (who in ("cls", "type", "__class__") or who == "self" and sub) and g is f and inside(n, c)):
                live.add(k)
                attrs.append((False, "", ref(f, level[t.attr]), ref(g, n)))
    for k, level in levels.items():
        f = ix.classes[k][0]
        for n in level.values():  # a registry by symbol: {"#": Wall, "$": Prize}
            if isinstance(n.value, ast.Dict) and any(subject(v) in ix.classes for v in n.value.values if v is not None):
                live.add(k)
                attrs.append((False, "", ref(f, n)))
        if level and k not in live:
            attrs.append((True, "лише константи", ref(f, next(iter(level.values())))))

    def part(label, xs):
        good = [x for x in xs if not x[0]]
        return Part(label, [r for x in good or xs for r in x[2:]], ok=bool(good), got="" if good or not xs else xs[0][1])
    return [part("@classmethod — другий конструктор", cms), part("@staticmethod", sms), part("атрибут класу: лічильник чи реєстр", attrs)]
