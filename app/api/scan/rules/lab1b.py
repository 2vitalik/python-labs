"""Lab 1, functions: parameters, own functions; the key the player presses; the cards syntax alone does not decide."""
import ast
import builtins

from scan.rules.lab12util import (
    DEFS,
    modules,
    name_of,
    outside,
    own,
    root,
    sorted_refs,
    uses,
)
from scan.tree import Tree, ref
from scan.types import Part, rule

BUILTINS = {n for n in dir(builtins) if not n.startswith("_") and not n[0].isupper()} - {"print", "input"}
TYPICAL = {"range", "len", "int", "str", "float", "bool", "list", "dict", "set", "tuple", "enumerate", "zip", "open", "isinstance", "type"}  # min, max, abs prove it clearer

LLM = {
    "lab1-cell-check": "Перед кроком гравця код дивиться, що в цільовій клітинці, і щонайменше два види клітинок реагують по-різному"
                       " (стіна чи край не пускають, приз дає бали, ворог чи вихід закінчують гру); перевірку викликає сам рух, а не лише побудова поля.",
    "lab1-field-output": "Є функція, що виводить поле (print у консоль чи малювання у вікні), і ігровий цикл викликає її після кожного ходу,"
                         " тож гравець бачить поле оновленим.",
    "lab1-game-loop": "Цикл «клавіша → рух → перевірка → вивід» крутиться, доки гравець не виграв або не програв,"
                      " і в коді є обидва фінали — і виграш, і програш — з виходом із циклу.",
    "lab1-move-player": "Натиснута клавіша змінює координати гравця щонайменше в чотирьох напрямках (вгору, вниз, вліво, вправо),"
                        " і після цього гравець стоїть на новій клітинці поля.",
}


@rule("lab1-function-params")
def function_params(tree: Tree) -> list[Part]:
    mods, mine = modules(tree), {d.name for _, d in tree.walk(*DEFS, ast.ClassDef)}
    got = {k: [] for k in ("default", "keyword", "star", "slash", "lambda", "nested")}
    seen: dict[str, object] = {}
    for f, n in tree.walk(*DEFS, ast.Call, ast.Lambda):
        if isinstance(n, ast.Lambda):
            got["lambda"].append(ref(f, n))
        elif isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name) and n.func.id in BUILTINS and n.func.id not in mine:
                seen.setdefault(n.func.id, ref(f, n))
            if any(k.arg for k in n.keywords) and name_of(n.func) in mine and not name_of(n.func).startswith("__") and root(n.func) not in mods:
                got["keyword"].append(ref(f, n))
        else:
            a = n.args
            got["default"] += [ref(f, n)] if a.defaults or any(a.kw_defaults) else []
            got["star"] += [ref(f, n)] if a.kwonlyargs else []
            got["slash"] += [ref(f, n)] if a.posonlyargs else []
            got["nested"] += [ref(f, d) for d in own(n) if isinstance(d, DEFS) and used_in(n, d)]
    named = sorted(seen, key=lambda b: (b in TYPICAL, b))
    return [Part("параметр за замовчуванням", sorted_refs(got["default"])), Part("виклик за іменем", sorted_refs(got["keyword"])),
            Part("* у параметрах", sorted_refs(got["star"])), Part("/ у параметрах", sorted_refs(got["slash"])),
            Part("lambda", sorted_refs(got["lambda"])), Part("вкладена функція", sorted_refs(got["nested"])),
            Part("три вбудовані понад print та input", [seen[b] for b in named], ok=len(named) >= 3, got=f"{len(named)} з 3")]


def used_in(outer: ast.AST, inner: ast.AST) -> bool:
    """A nested def the outer function calls, passes or returns — not one left lying there."""
    return any(isinstance(n, ast.Name) and n.id == inner.name and isinstance(n.ctx, ast.Load) for n in ast.walk(outer))


@rule("lab1-own-functions")
def own_functions(tree: Tree) -> list[Part]:
    """A function counts when the game's code calls or passes it outside its own body; `__init__` and the like are Python's to call."""
    defs: dict[str, list] = {}
    for f, d in tree.walk(*DEFS):
        if not (d.name.startswith("__") and d.name.endswith("__")):
            defs.setdefault(d.name, []).append((f, d))
    used = uses(tree, modules(tree))
    calls = {name: hits for name, ds in defs.items() if (hits := outside(used.get(name, []), ds))}
    first = sorted(defs, key=lambda name: name not in calls)
    return [Part("три власні функції", sorted_refs([defs[name][0] for name in first][:3]), ok=len(defs) >= 3, got=f"{len(defs)} з 3"),
            Part("кожна викликається", sorted_refs([calls[name][0] for name in calls][:3]), ok=len(calls) >= 3, got=f"{len(calls)} з 3")]
