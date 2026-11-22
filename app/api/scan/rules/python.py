"""Python features past the labs, the shapes of code: ABC / Protocol, dataclass, Enum, docstrings, match, collections."""
import ast
import re

from scan.rules.pyast import FUNCS, calls, dotted, imports, qual, used
from scan.tree import Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {"docstrings": "Докстрінги пояснюють, що функція чи клас робить, що приймає й повертає, а не переказують імʼя чи пункт лаби.",
         "abc-protocol": "Абстрактний клас чи Protocol описує базову сутність гри (клітинку, фігуру, двіжок), а не службову чи мережеву річ."}

ENUMS = {"enum.Enum", "enum.IntEnum", "enum.StrEnum", "enum.Flag", "enum.IntFlag"}
DOC_SHARE = 0.7
LAB_DOC = re.compile(r"^\W*(лаб\w*|lab\w*|лр|lb|завдання|пункт|task|таск)\W*\d", re.IGNORECASE)


def methods(c: ast.ClassDef) -> dict[str, ast.AST]:
    return {m.name: m for m in c.body if isinstance(m, FUNCS)}


@rule("abc-protocol")
def abc_protocol(tree: Tree) -> list[Part]:
    classes = [(f, c, imports(f)) for f, c in tree.walk(ast.ClassDef)]
    bases = {}  # name → (ref, the methods it asks for, protocol?)
    for f, c, names in classes:
        kinds = {qual(b, names) for b in c.bases} | {qual(k.value, names) for k in c.keywords if k.arg == "metaclass"}
        if kinds & {"abc.ABC", "abc.ABCMeta"}:
            want = {n for n, m in methods(c).items() if any(qual(d, names).endswith("abstractmethod") for d in m.decorator_list)}
            if want:
                bases[c.name] = (ref(f, c), want, False)
        elif kinds & {"typing.Protocol", "typing_extensions.Protocol"} and methods(c):
            bases[c.name] = (ref(f, c), set(methods(c)), True)
    names, kids = used(tree), []
    for f, c, _ in classes:
        if c.name in bases or c.name not in names:
            continue
        mine, parents = set(methods(c)), {dotted(b).split(".")[-1] for b in c.bases}
        if any(b in parents and mine & want or proto and want <= mine for b, (_, want, proto) in bases.items()):
            kids.append(ref(f, c))
    return [Part("ABC з @abstractmethod чи Protocol", [r for r, _, _ in bases.values()]), Part("нащадок реалізує метод", kids)]


@rule("dataclass-entities")
def dataclass_entities(tree: Tree) -> list[Part]:
    found = {}
    for f, c in tree.walk(ast.ClassDef):
        names = imports(f)
        if any(qual(d.func if isinstance(d, ast.Call) else d, names) == "dataclasses.dataclass" for d in c.decorator_list):
            found[c.name] = ref(f, c)
    made = {}
    for f, call, name in calls(tree):
        if name.split(".")[-1] in found:
            made.setdefault(name.split(".")[-1], ref(f, call))
    return [Part("два класи @dataclass", list(found.values()), ok=len(found) >= 2, got=f"{len(found)} з 2"),
            Part("гра створює обʼєкти", list(made.values()), ok=len(made) >= 2, got=f"{len(made)} з 2")]


def substantive(doc: str) -> bool:
    return len(doc.split()) >= 3 and not LAB_DOC.match(doc)


def doc_ref(f, doc: ast.Expr) -> Ref:
    """The docstring's first line with words, not the bare opening quotes."""
    line = next((i for i in range(doc.lineno, doc.end_lineno + 1) if f.lines[i - 1].strip().strip("\"'rRuU")), doc.lineno)
    return Ref(f.path, line, line, f.lines[line - 1].strip()[:120])


@rule("docstrings")
def docstrings(tree: Tree) -> list[Part]:
    classes, funcs = [], []
    for f in tree.files:
        if f.test:
            continue
        for n in f.ast.body:
            if isinstance(n, ast.ClassDef) and not n.name.startswith("_"):
                classes.append((f, n))
                funcs += [(f, m) for m in n.body if isinstance(m, FUNCS) and not m.name.startswith("_")]
            elif isinstance(n, FUNCS) and not n.name.startswith("_"):
                funcs.append((f, n))

    def part(label: str, nodes: list, none: str) -> Part:
        good = sorted((x for x in nodes if substantive(ast.get_docstring(x[1]) or "")), key=lambda x: -len(ast.get_docstring(x[1])))
        ok = len(good) >= DOC_SHARE * len(nodes) and len(good) >= min(3, len(nodes))
        return Part(label, [doc_ref(f, n.body[0]) for f, n in good], ok=ok if nodes else none == "", got=f"{len(good)} з {len(nodes)}" if nodes else none)
    pct = f"від {DOC_SHARE:.0%}".replace("%", " %")
    return [part(f"докстрінги класів ({pct})", classes, ""), part(f"докстрінги публічних функцій ({pct})", funcs, "функцій нема")]


@rule("enum-states")
def enum_states(tree: Tree) -> list[Part]:
    enums, values = {}, {}
    for f, c in tree.walk(ast.ClassDef):
        names = imports(f)
        if {qual(b, names) for b in c.bases} & ENUMS:
            enums[c.name] = ref(f, c)
            for a in c.body:
                if isinstance(a, ast.Assign) and isinstance(a.targets[0], ast.Name):
                    values[a.targets[0].id.lower()] = c.name
                    if isinstance(a.value, ast.Constant) and isinstance(a.value.value, str):
                        values[a.value.value.lower()] = c.name
    compared, strays = [], []
    for f, n in tree.walk(ast.Compare, ast.MatchValue):
        sides = [n.left, *n.comparators] if isinstance(n, ast.Compare) else [n.value]
        if any(isinstance(s, ast.Attribute) and dotted(s.value).split(".")[-1] in enums for s in sides):
            compared.append(ref(f, n))
        elif enums and any(isinstance(s, ast.Constant) and isinstance(s.value, str) and s.value.lower() in values for s in sides):
            strays.append(ref(f, n))
    return [Part("клас Enum", list(enums.values())), Part("порівняння з членом Enum", compared),
            Part("без рядків поруч із Enum", strays, ok=bool(enums) and not strays, got=f"{len(strays)} рядків" if strays else "")]


def wildcard(p: ast.pattern) -> bool:
    return isinstance(p, ast.MatchAs) and p.pattern is None and p.name is None


@rule("match-case-commands")
def match_case(tree: Tree) -> list[Part]:
    best = (-1, [], [], [])
    for f, m in tree.walk(ast.Match):
        ors = [ref(f, c.pattern) for c in m.cases if isinstance(c.pattern, ast.MatchOr)]
        rest = [ref(f, c.pattern) for c in m.cases if wildcard(c.pattern)]
        best = max(best, (bool(ors) + bool(rest), [ref(f, m)], ors, rest), key=lambda b: b[0])
    _, at, ors, rest = best
    return [Part("match", at), Part("кілька клавіш через |", ors), Part("case _ для решти", rest)]


COLLECTIONS = {"collections.deque", "collections.Counter", "collections.defaultdict", "collections.namedtuple",
               "heapq.heappush", "heapq.heappop", "heapq.heapify", "heapq.nlargest", "heapq.nsmallest", "heapq.heappushpop"}


@rule("std-collections")
def std_collections(tree: Tree) -> list[Part]:
    imported, uses = [], []
    queue_ops = {n.attr for _, n in tree.walk(ast.Attribute) if n.attr in {"popleft", "appendleft", "rotate"}}
    for f, n in tree.walk(ast.Import, ast.ImportFrom):
        mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
        if any(m.split(".")[0] in {"collections", "itertools", "heapq"} and m != "collections.abc" for m in mods):
            imported.append(ref(f, n))
    for f, call, name in calls(tree):
        deque_ok = name != "collections.deque" or queue_ops or any(k.arg == "maxlen" for k in call.keywords)
        if (name in COLLECTIONS or name.startswith("itertools.")) and deque_ok:
            uses.append(ref(f, call))
    return [Part("import collections / itertools / heapq", imported), Part("вжито за призначенням", uses)]
