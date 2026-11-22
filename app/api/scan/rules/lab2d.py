"""Lab 2, files: the result into a text file, the state into a binary one; a record — for the model."""
import ast

from scan.rules.lab12util import (
    DEFS,
    called,
    method,
    modules,
    name_of,
    own,
    root,
    scopes,
    sorted_refs,
    text,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

LLM = {"score-records": "Гра памʼятає найкращий результат (очки, час чи ходи) — на всю гру чи на рівень, — показує його поруч"
                        " із поточним і окремо каже гравцеві, коли рекорд побито."}
DOUBT = {"lab2-save-text": "У текстовий файл пишеться результат партії (кроки, бали, зібране) чи стан гри, а не лог, налаштування чи сам рівень."}
HINT = ("level", "lvl", "map", "stage", "maze", "world", "room", "рів", "мап", "карт", "лабірин")  # a path or a name that means a level
RESULT =("result", "score", "record", "stat", "save", "best", "high", "рекорд", "результ")  # the result's write before a log's


def mode(n: ast.AST, mods: set[str]) -> str | None:
    """open(p, 'w') → 'w', open(p) → 'r', path.open('a') → 'a'; None when the call opens nothing: Image.open(…) is a module's."""
    if called(n, "open"):
        args = n.args[1:2]
    elif method(n, "open") and root(n.func.value) in mods - {"io", "codecs"}:
        return None
    elif method(n, "open"):
        args = n.args[1:2] if root(n.func.value) in ("io", "codecs") else n.args[:1]
    else:
        return None
    m = next((k.value for k in n.keywords if k.arg == "mode"), args[0] if args else None)
    m = "r" if m is None else m.value if isinstance(m, ast.Constant) and isinstance(m.value, str) else ""
    return m if m and set(m) <= set("rwxabt+") else None


def writes(m: str | None, binary: bool) -> bool:
    return m is not None and bool(set(m) & set("wax")) and ("b" in m) == binary


@rule("lab2-save-text")
def save_text(tree: Tree) -> list[Part]:
    """A text file the game writes — not a level file it saves from an editor: open("level1.txt", "w") is no result of a game."""
    mods, consts, opened, wrote = modules(tree), constants(tree), [], []
    for f, scope in scopes(tree):
        if isinstance(scope, DEFS) and level(scope.name):  # ensure_level(path) writes a default level, not a result
            continue
        body, files = list(own(scope)), set()
        names = consts | locals_of(body)
        out = lambda c: (writes(mode(c, mods), False) or method(c, "write_text")) and not level(said(target(c), names))
        for n in body:
            if isinstance(n, ast.withitem) and out(n.context_expr) and n.optional_vars is not None:
                files.add(name_of(n.optional_vars))
            elif isinstance(n, ast.Assign) and out(n.value):
                files |= {name_of(t) for t in n.targets}
        files -= {""}
        scored = any(out(n) and any(w in said(target(n), names).lower() for w in RESULT) for n in body)  # a results file, not a log
        for n in body:
            if out(n):
                opened.append((not scored, ref(f, n)))
            if method(n, "write", "writelines") and (name_of(n.func.value) in files or out(n.func.value)) \
                    or method(n, "write_text") and out(n) or isinstance(n, ast.Call) and into(n, files):
                wrote.append((not scored, ref(f, n)))
    first = lambda found: [r for _, r in sorted(found, key=lambda x: (x[0], x[1].file, x[1].line))]
    return [Part("open(…) у режимі 'w' чи 'a'", first(opened)), Part("запис у файл", first(wrote))]


def target(c: ast.AST) -> ast.AST:
    """The path a call opens: open(PATH, …) · PATH.open(…) · PATH.write_text(…)."""
    return c.args[0] if called(c, "open") and c.args else c.func.value if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) else c


def level(s: str) -> bool:
    return any(h in s.lower() for h in HINT)


def constants(tree: Tree) -> dict[str, str]:
    """Module-level names → the strings they were given: LEVELS_DIR = "levels"."""
    return {t.id: text(n.value) for f in tree.files for n in f.ast.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}


def locals_of(body: list[ast.AST]) -> dict[str, str]:
    return {t.id: text(n.value) for n in body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}


def into(n: ast.Call, files: set[str]) -> bool:
    """print(…, file=f) · json.dump(x, f) · csv.writer(f)"""
    if called(n, "print"):
        return any(k.arg == "file" and name_of(k.value) in files for k in n.keywords)
    return (method(n, "dump") and len(n.args) > 1 and name_of(n.args[1]) in files
            or method(n, "writer", "DictWriter") and bool(n.args) and name_of(n.args[0]) in files)


@rule("lab2-binary-save")
def binary_save(tree: Tree) -> list[Part]:
    """pickle.dump writes a file by itself; dumps and struct.pack only make bytes — they count in a module that opens a file 'wb' or 'rb',
    not in one that packs bytes for a socket."""
    mods, alias = modules(tree), {}  # local name → 'pickle.dump'
    for _, n in tree.walk(ast.Import, ast.ImportFrom):
        for a in n.names:
            full = f"{n.module}.{a.name}" if isinstance(n, ast.ImportFrom) else a.name
            alias[a.asname or a.name.split(".")[0] if isinstance(n, ast.Import) else a.asname or a.name] = full
    dump, load = [], []
    for f in tree.files:
        if f.test:
            continue
        binary = any("b" in (mode(n, mods) or "") or method(n, "read_bytes", "write_bytes") for n in ast.walk(f.ast))
        for n in ast.walk(f.ast):
            what = lib(n, alias)
            if what == "pickle.dump" or binary and what in ("pickle.dumps", "struct.pack", "struct.pack_into"):
                dump.append(ref(f, n))
            elif what == "pickle.load" or binary and what in ("pickle.loads", "struct.unpack", "struct.unpack_from", "struct.iter_unpack"):
                load.append(ref(f, n))
    return [Part("запис: pickle.dump чи struct.pack", sorted_refs(dump)), Part("читання: pickle.load чи struct.unpack", sorted_refs(load))]


def lib(n: ast.AST, alias: dict[str, str]) -> str:
    """'pickle.dump' for pickle.dump(…), pk.dump(…) after `import pickle as pk`, dump(…) after `from pickle import dump`."""
    if not isinstance(n, ast.Call):
        return ""
    if isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id in alias:
        return f"{alias[n.func.value.id]}.{n.func.attr}"
    return alias.get(n.func.id, "") if isinstance(n.func, ast.Name) else ""


def said(n: ast.AST, consts: dict[str, str]) -> str:
    """The strings a node holds, with what its names were given: open(LEVELS_DIR + name) → «levels»."""
    return " ".join([text(n)] + [consts.get(x.id, "") for x in ast.walk(n) if isinstance(x, ast.Name)])
