"""Lab 2, levels out of files: a level file beside the code and the code that reads it."""
import ast
from pathlib import PurePosixPath

from scan.rules.lab2d import HINT, constants, level, locals_of, mode, said
from scan.rules.lab12util import (
    DEFS,
    method,
    modules,
    name_of,
    own,
    scopes,
    sorted_refs,
    text,
)
from scan.tree import Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {"level-from-txt": "Поле гри будується з цього файлу рівня (символьна мапа чи JSON), а не лишилось захардкоженим у коді."}
LEVEL_EXT = {".txt", ".json", ".lvl", ".map", ".csv", ".level", ".tmx", ".yaml", ".yml", ".dat"}
NOT_LEVEL = ("requirements", "readme", "record", "score", "save", "setting", "config", "result", "log")


@rule("level-from-txt")
def level_from_txt(tree: Tree) -> list[Part]:
    files = [p for p in tree.names if PurePosixPath(p).suffix.lower() in LEVEL_EXT and any(h in p.lower() for h in HINT)
             and not any(w in PurePosixPath(p).name.lower() for w in NOT_LEVEL)]
    names = {PurePosixPath(p).name.lower() for p in files}
    levelish = lambda s: level(s) or any(nm in s.lower() for nm in names)
    mods, consts = modules(tree), constants(tree)
    callers = {}  # def name → the strings its callers pass: load_level("levels/1.txt")
    for _, n in tree.walk(ast.Call):
        callers[name_of(n.func)] = callers.get(name_of(n.func), "") + " " + " ".join(said(a, consts) for a in n.args)
    read = []
    for f, scope in scopes(tree):
        body = list(own(scope))
        named = isinstance(scope, DEFS) and any(levelish(s) for s in (scope.name, callers.get(scope.name, ""), text(scope.args)))  # path="level1.txt"
        for n in body:
            if is_read(n, mods) and (named or levelish(said(n, consts | locals_of(body)))):
                read.append(ref(f, n))
    shown = [Ref(p, 0, 0, p) for p in sorted(files, key=lambda p: "index" in p.lower())]  # a level before the list of levels
    return [Part("файл рівня поруч із кодом", shown), Part("гра читає рівень з файлу", sorted_refs(read))]


def is_read(n: ast.AST, mods: set[str]) -> bool:
    """A text file read: open(p), open(p, 'r'), path.read_text(), json.load(…), arcade.load_tilemap(…) of a Tiled map."""
    m = mode(n, mods)
    return (m is not None and "b" not in m and not set(m) & set("wax") or method(n, "read_text", "load_tilemap", "load_pygame")
            or method(n, "load") and name_of(n.func.value) == "json")
