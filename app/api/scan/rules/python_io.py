"""Python features past the labs, the game meeting files and the shell: argparse, json, logging, pathlib."""
import ast

from scan.rules.pyast import (
    FUNCS,
    calls,
    dedupe,
    dotted,
    guarded,
    imports,
    parents,
    qual,
    text,
    up,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

OPENERS = {"open", "io.open", "os.path.exists", "os.path.isfile", "os.listdir", "os.path.getsize"}  # a path as the first argument


@rule("argparse-cli")
def argparse_cli(tree: Tree) -> list[Part]:
    parser, params, helped, parsed = [], [], [], False  # argparse prints --help itself; help= texts are the clearer proof
    for f, call, name in calls(tree):
        if name == "argparse.ArgumentParser":
            parser.append(ref(f, call))
        elif name.endswith(".add_argument"):
            params.append(ref(f, call))
            if any(k.arg == "help" and text(k.value).strip() for k in call.keywords):
                helped.append(ref(f, call))
        parsed |= name.endswith(".parse_args")
    if not parser:  # sys.argv with its own --help
        for f, n in tree.walk(ast.Attribute):
            strings = [c for c in ast.walk(f.ast) if isinstance(c, ast.Constant) and isinstance(c.value, str)]
            asks = [c for c in strings if c.value in ("--help", "-h")]
            if dotted(n) == "sys.argv" and asks:
                flags = {c.value: c for c in strings if c.value.startswith("--") and len(c.value) > 2 and c.value != "--help"}
                parser, params, helped, parsed = [ref(f, n)], [ref(f, c) for c in flags.values()], [ref(f, asks[0])], True
                break
    return [Part("argparse чи sys.argv", parser if parsed else []),
            Part("два параметри запуску", params, ok=len(params) >= 2, got=f"{len(params)} з 2"),
            Part("довідка --help", helped or parser, ok=bool(helped or parser) and parsed)]


def checks_exists(fn: ast.AST) -> bool:
    return any(isinstance(c, ast.Call) and dotted(c.func).split(".")[-1] in {"exists", "isfile", "is_file"} for c in ast.walk(fn))


@rule("json-files")
def json_files(tree: Tree) -> list[Part]:
    loads, dumps, safe = [], [], []
    for f in tree.files:
        if f.test:
            continue
        par, names = parents(f), imports(f)
        for call in (n for n in ast.walk(f.ast) if isinstance(n, ast.Call)):
            name, outer = qual(call.func, names), par.get(call)
            reads = name == "json.loads" and call.args and any(isinstance(c, ast.Call) and dotted(c.func).split(".")[-1] in ("read_text", "open") for c in ast.walk(call.args[0]))
            if name == "json.load" or reads:
                loads.append(ref(f, call))
                fn = next((p for p in up(call, par) if isinstance(p, FUNCS)), f.ast)
                if guarded(call, par, "FileNotFoundError", "OSError", "IOError") or checks_exists(fn):
                    safe.append(ref(f, call))
            elif name == "json.dump" or name == "json.dumps" and isinstance(outer, ast.Call) and dotted(outer.func).endswith(("write", "write_text")):
                dumps.append(ref(f, call))
    return [Part("json.load", loads), Part("json.dump", dumps), Part("відсутній файл не валить гру", safe)]


@rule("logging-debug")
def logging_debug(tree: Tree) -> list[Part]:
    to_file, debug, info, prints = [], [], [], []
    for f, call, name in calls(tree):
        recv, _, tail = name.rpartition(".")
        if name == "logging.basicConfig" and any(k.arg == "filename" for k in call.keywords) or tail.endswith("FileHandler") and name.startswith("logging"):
            to_file.append(ref(f, call))
        elif tail in ("debug", "info") and (recv == "logging" or "log" in recv.lower()):
            (debug if tail == "debug" else info).append(ref(f, call))
        elif name == "print" and call.args and text(call.args[0]).lstrip(" [(").lower().startswith("debug"):
            prints.append(ref(f, call))
    return [Part("logging у файл", to_file), Part("рівні DEBUG та INFO", debug[:2] + info[:1], ok=bool(debug and info)),
            Part("без налагоджувальних print", prints, ok=bool(to_file) and not prints, got=f"{len(prints)} print" if prints else "")]


def anchor(c: ast.AST) -> bool:
    """Path(__file__)."""
    return isinstance(c, ast.Call) and dotted(c.func).split(".")[-1] == "Path" and bool(c.args) and isinstance(c.args[0], ast.Name) and c.args[0].id == "__file__"


def relative(node: ast.AST) -> bool:
    s = text(node)
    return bool(s) and not s.startswith(("/", "~", "{}")) and ("." in s or "/" in s or s.isidentifier())


@rule("pathlib-paths")
def pathlib_paths(tree: Tree) -> list[Part]:
    anchors, joined, loose = [], [], []
    for f in tree.files:
        if f.test:
            continue
        bases = {dotted(t) for a in ast.walk(f.ast) if isinstance(a, ast.Assign) and any(map(anchor, ast.walk(a.value))) for t in a.targets}
        consts = {t.id for a in f.ast.body if isinstance(a, ast.Assign) and relative(a.value) for t in a.targets if isinstance(t, ast.Name)}
        for n in ast.walk(f.ast):
            if anchor(n):
                anchors.append(ref(f, n))
            elif isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
                left = n.left
                while isinstance(left, ast.BinOp):
                    left = left.left
                if any(map(anchor, ast.walk(left))) or dotted(left) in bases:
                    joined.append(ref(f, n))
            elif isinstance(n, ast.Call) and n.args and dotted(n.func) in OPENERS | {"Path", "pathlib.Path"}:
                if relative(n.args[0]) or isinstance(n.args[0], ast.Name) and n.args[0].id in consts:
                    loose.append(ref(f, n))
    return [Part("Path(__file__)", anchors), Part("шлях від теки коду: / 'levels'", dedupe(joined)),
            Part("без шляхів від теки запуску", loose, ok=bool(joined) and not loose, got=f"{len(loose)} рядків" if loose else "")]
