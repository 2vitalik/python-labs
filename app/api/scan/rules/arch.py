"""Architecture: two frontends over one engine, the game loop in three steps, an interaction table, the state as data."""
import ast
import re

from scan.rules.pyast import FUNCS, GUI, dotted, modules, modules_of, parents, up, used
from scan.tree import File, Tree, ref
from scan.types import Part, rule

DOUBT = {"dual-frontends": "Обидва виводи працюють з тим самим класом гри без його копії, і гра перемикається між ними ключем запуску чи пунктом меню.",
         "game-loop": "Функція оновлення сама оновлює стан (і ворогів, і таймери), ввід лише читає клавіші, вивід лише малює.",
         "state-as-data": "Клас — увесь стан партії, і from_dict(to_dict()) відновлює його без втрат."}

CONSOLE = re.compile(r"(^|_)(console|terminal|term|text|cli|tui|ascii|curses)(_|$)", re.IGNORECASE)
CONSOLE_CLASS = re.compile(r"Console|Terminal|Curses|^(Text|Cli|Tui|Ascii)(?![a-z])")
GUI_CLASS = re.compile(r"Pygame|Gui|GUI|Window|Tk|Arcade|Graphic|Pyxel")
ENGINE = re.compile(r"game|engine|world|model|state|board|level|maze|field|session", re.IGNORECASE)
STEPS = {  # a whole step, not a slice of one: update_poison or rival_step update a part of the state
    "ввід": re.compile(r"(handle|process|read|get|poll)?_?(input|event|key|command|control)s?(_?(handle|keys?|events?))?"),
    "оновлення": re.compile(r"(update|tick|step|advance|simulate)(_?(game|state|world|all|logic|physics))?"),
    "вивід": re.compile(r"(render|draw|display|show|redraw|paint)(_?(game|frame|screen|field|board|map|grid|world|all|state|scene))?")}
TO, FROM = {"to_dict", "as_dict", "to_json", "to_state"}, {"from_dict", "from_json", "from_state"}  # a dict or JSON, not bytes of a packet
WHOLE = re.compile(r"state|game|session|world|match|save|snapshot", re.IGNORECASE)  # the whole match, not a Player or a Level


def stem(f: File) -> str:
    """The name an import uses: the module, or the package for its __init__.py."""
    parts = f.path.removesuffix(".py").split("/")
    return parts[-2] if parts[-1] == "__init__" and len(parts) > 1 else parts[-1]


def imported(f: File) -> dict[str, ast.AST]:
    """Last segment of every module (or name) the file imports → the import line."""
    out = {}
    for n in ast.walk(f.ast):
        if isinstance(n, ast.ImportFrom):
            out[(n.module or "").rsplit(".", 1)[-1]] = n
            out |= {a.name: n for a in n.names}
        elif isinstance(n, ast.Import):
            out |= {a.name.rsplit(".", 1)[-1]: n for a in n.names}
    return out


def frontends(code: list[File]) -> tuple[dict, dict]:
    """Console and window outputs by name (a module's stem or a class) → where each is."""
    console, gui = {}, {}
    for f in code:
        window = bool(modules(f) & GUI)
        if window:
            gui[stem(f)] = ref(f, next((n for n in ast.walk(f.ast) if isinstance(n, (ast.Import, ast.ImportFrom)) and modules_of(n) & GUI), f.ast.body[0]))
        elif CONSOLE.search(stem(f)) or "curses" in modules(f):
            console[stem(f)] = ref(f, f.ast.body[0])
        for c in (c for c in f.ast.body if isinstance(c, ast.ClassDef)):
            if CONSOLE_CLASS.search(c.name):
                console[c.name] = ref(f, c)
            elif window and GUI_CLASS.search(c.name):
                gui[c.name] = ref(f, c)
    return console, gui


@rule("dual-frontends")
def dual_frontends(tree: Tree) -> list[Part]:
    code = [f for f in tree.files if not f.test]
    console, gui = frontends(code)
    own = {c.name: ref(f, c) for f in code for c in f.ast.body if isinstance(c, ast.ClassDef) and c.name not in console | gui and ENGINE.search(c.name)}
    own |= {stem(f): ref(f, f.ast.body[0]) for f in code if f.ast.body and stem(f) not in console | gui and ENGINE.search(stem(f))}  # an engine module
    switch, sides = [], {"console": set(), "gui": set()}  # engine classes each side names
    for f in code:  # a side defines an output or imports one; the switch imports an output from elsewhere and holds both kinds
        names = {n.id if isinstance(n, ast.Name) else n.attr for n in ast.walk(f.ast) if isinstance(n, (ast.Name, ast.Attribute))} | set(imported(f))
        mine = {k for k, r in (console | gui).items() if r.file == f.path}
        other = (names & set(console | gui)) - mine
        kinds = {"console" for k in other | mine if k in console} | {"gui" for k in other | mine if k in gui}
        for kind in kinds:
            sides[kind] |= names & set(own)
        if other and kinds == {"console", "gui"}:
            switch.append(ref(f, imported(f).get(min(other)) or f.ast.body[0]))
    return [Part("вивід у консолі", list(console.values())), Part("вивід у вікні", list(gui.values())),
            Part("один клас гри для обох", [own[k] for k in sorted(sides["console"] & sides["gui"])]), Part("перемикання між ними", switch)]


@rule("game-loop")
def game_loop(tree: Tree) -> list[Part]:
    own = {n.name for _, n in tree.walk(*FUNCS)}
    best = {}
    for f, loop in tree.walk(ast.While):
        found = {}
        for n in ast.walk(loop):
            if isinstance(n, ast.Call) and (name := dotted(n.func).rsplit(".", 1)[-1]) in own:
                for step, pattern in STEPS.items():
                    if step not in found and pattern.fullmatch(name.lower()):
                        found[step] = ref(f, n)
                        break
        if len(found) > len(best):
            best = found
    return [Part(f"{step}: своя функція", [best[step]] if step in best else []) for step in STEPS]


def pair_key(k: ast.AST) -> bool:
    """(who, on whom): a pair of names or strings, not of numbers — (0, 1) is a direction."""
    return isinstance(k, ast.Tuple) and len(k.elts) == 2 and all(
        isinstance(e, (ast.Name, ast.Attribute)) or isinstance(e, ast.Constant) and isinstance(e.value, str) for e in k.elts)


@rule("interaction-table")
def interaction_table(tree: Tree) -> list[Part]:
    tables = {}
    for f, a in tree.walk(ast.Assign):
        if isinstance(a.value, ast.Dict) and len(a.value.keys) >= 3 and all(k is not None and pair_key(k) for k in a.value.keys):
            tables |= {dotted(t): ref(f, a) for t in a.targets}
    names, asks = used(tree), []
    for f in tree.files:
        if f.test:
            continue
        par = parents(f)
        for n in ast.walk(f.ast):
            key = n.slice if isinstance(n, ast.Subscript) and dotted(n.value) in tables else \
                n.args[0] if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "get" and dotted(n.func.value) in tables and n.args else None
            fn = next((p for p in up(n, par) if isinstance(p, FUNCS)), None)
            if isinstance(key, ast.Tuple) and len(key.elts) == 2 and fn and fn.name in names and not all(isinstance(e, ast.Constant) for e in key.elts):
                asks.append(ref(f, n))
    return [Part("словник пар (хто, на кого) → дія", list(tables.values())), Part("рух шукає пару в ньому", asks)]


@rule("state-as-data")
def state_as_data(tree: Tree) -> list[Part]:
    to, back, calls = [], [], {"to": [], "from": []}
    for f, c in tree.walk(ast.ClassDef):
        mine = {m.name: m for m in c.body if isinstance(m, FUNCS)}
        if TO & set(mine) and FROM & set(mine) and WHOLE.search(c.name):
            to.append(ref(f, mine[min(TO & set(mine))]))
            back.append(ref(f, mine[min(FROM & set(mine))]))
    if to:
        for f, n in tree.walk(ast.Call, tests=True):
            name = dotted(n.func).rsplit(".", 1)[-1]
            if name in TO | FROM and isinstance(n.func, ast.Attribute) and dotted(n.func.value) not in ("self", "cls"):
                calls["to" if name in TO else "from"].append(ref(f, n))
    return [Part("to_dict()", to), Part("from_dict()", back),
            Part("ними користуються: збереження, повтор чи тести", calls["to"][:2] + calls["from"][:1], ok=bool(calls["to"] and calls["from"]))]
