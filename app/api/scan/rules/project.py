"""The project around the code: the entry point, keys on every platform, property tests."""
import ast

from scan.rules.pyast import FUNCS, dotted, modules_of, parents, up
from scan.tree import Tree, ref
from scan.types import Part, rule

MANUAL = {"exe-build": "Збірку exe й реліз на GitHub сайт у коді не бачить: покажи команду збірки, реліз і запис запуску."}
DOUBT = {"property-tests": "Тест генерує поля генератором гри й на кожному перевіряє щонайменше дві властивості генератора (розвʼязність, підказки, єдиність)."}


def starts_game(func: ast.AST, funcs: set, classes: set, objects: set) -> bool:
    """main(), input(), Game().run(), game.run() of an object made at the top."""
    if isinstance(func, ast.Name):
        return func.id in funcs or func.id == "input"
    if isinstance(func, ast.Attribute):
        head = func.value
        return isinstance(head, ast.Call) and dotted(head.func) in classes or isinstance(head, ast.Name) and head.id in objects
    return False


@rule("main-guard")
def main_guard(tree: Tree) -> list[Part]:
    funcs = {n.name for _, n in tree.walk(*FUNCS)}
    classes = {n.name for _, n in tree.walk(ast.ClassDef)}
    guards, starts = [], []
    for f in tree.files:
        if f.test:
            continue
        objects = {t.id for a in f.ast.body if isinstance(a, ast.Assign) and isinstance(a.value, ast.Call) and dotted(a.value.func) in classes
                   for t in a.targets if isinstance(t, ast.Name)}  # game = Game() at the top
        for n in f.ast.body:
            if isinstance(n, ast.If) and isinstance(n.test, ast.Compare) and dotted(n.test.left) == "__name__":
                guards.append(ref(f, n))
            elif f.path.endswith("__main__.py"):
                continue  # python -m runs it, nobody imports it
            elif isinstance(n, ast.While) or isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and starts_game(n.value.func, funcs, classes, objects):
                starts.append(ref(f, n))  # Tile.register(…) at the top sets up, it does not start
    return [Part("if __name__ == '__main__'", guards),
            Part("import модуля не стартує гру", starts, ok=bool(guards) and not starts, got=f"{len(starts)} рядків поза if" if starts else "")]


@rule("cross-platform-run")
def cross_platform(tree: Tree) -> list[Part]:
    """A window game is cross-platform by itself and reads no keys this way: it finds nothing here."""
    win, unix, lib, choice = [], [], [], []
    for f in tree.files:
        if f.test:
            continue
        par = parents(f)
        asks = any(dotted(n) in ("os.name", "sys.platform", "platform.system") for n in ast.walk(f.ast) if isinstance(n, ast.Attribute))
        for n in ast.walk(f.ast):
            if not isinstance(n, (ast.Import, ast.ImportFrom)):
                continue
            mods = modules_of(n)
            if mods & {"readchar", "blessed", "getkey", "sshkeyboard", "pynput"}:
                lib.append(ref(f, n))
            if "msvcrt" in mods:
                win.append(ref(f, n))
                outer = list(up(n, par))
                if any(isinstance(p, (ast.Try, ast.If)) for p in outer) or asks and any(isinstance(p, FUNCS) for p in outer):
                    choice.append(ref(f, n))
            if mods & {"termios", "tty"}:
                unix.append(ref(f, n))
    return [Part("Windows: msvcrt", win or lib), Part("macOS і Linux: termios / tty", unix or lib),
            Part("вибір за платформою", choice if win and unix else lib)]


@rule("property-tests")
def property_tests(tree: Tree) -> list[Part]:
    tests = []  # test functions that generate many cases: @given, or a loop over 100+ seeds
    for f, fn in tree.walk(*FUNCS, tests=True):
        if not f.test:
            continue
        given = any(dotted(d.func if isinstance(d, ast.Call) else d).split(".")[-1] == "given" for d in fn.decorator_list)
        loop = any(isinstance(n, ast.For) and isinstance(n.iter, ast.Call) and dotted(n.iter.func) == "range" and n.iter.args
                   and isinstance(n.iter.args[-1], ast.Constant) and isinstance(n.iter.args[-1].value, int) and n.iter.args[-1].value >= 100 for n in ast.walk(fn))
        if given or loop:
            tests.append((f, fn, sum(isinstance(n, ast.Assert) for n in ast.walk(fn))))
    asserts = sum(a for _, _, a in tests)
    return [Part("hypothesis чи цикл по 100+ seed", [ref(f, fn) for f, fn, _ in tests]),
            Part("дві властивості", [ref(f, n) for f, fn, _ in tests for n in ast.walk(fn) if isinstance(n, ast.Assert)], ok=asserts >= 2, got=f"{asserts} з 2")]
