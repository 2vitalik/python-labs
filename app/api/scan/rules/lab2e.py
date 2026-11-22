"""Lab 2, the dict of cells: a symbol → its properties, and the game asking it."""
import ast

from scan.rules.lab12util import called, method, name_of, sorted_refs
from scan.tree import Tree, ref
from scan.types import Part, rule

DOUBT = {"lab2-cell-dict": "Словник справді описує властивості клітинок (прохідність, бали, назва), і рух чи перевірка клітинки"
                           " бере їх зі словника за символом, а не з ланцюжка if."}


@rule("lab2-cell-dict")
def cell_dict(tree: Tree) -> list[Part]:
    """A symbol's properties: values that hold several — {'#': {'pass': False}}, Cell('wall', False), (False, 0, 'стіна'). {'#': '🧱'}
    only draws the symbol, {'#': (90, 90, 90)} only colours it, {'w': (0, -1)} is a direction, {'#': pygame.image.load(…)} a picture."""
    classes = {c.name for _, c in tree.walk(ast.ClassDef)} | {"dict"}
    chars = {name_of(t) for _, n in tree.walk(ast.Assign) if is_char(n.value) for t in n.targets} - {""}  # WALL = '#'
    symbol = lambda k: is_char(k) or name_of(k) in chars
    holds = lambda v: (isinstance(v, ast.Dict) or called(v, *classes)
                       or isinstance(v, (ast.Tuple, ast.List)) and len(v.elts) >= 2 and not all(is_number(e) for e in v.elts))
    names, made = set(), []
    for f, n in tree.walk(ast.Assign, ast.AnnAssign):
        v = n.value
        if isinstance(v, ast.Dict) and sum(symbol(k) for k in v.keys) >= 2 and sum(holds(x) for x in v.values) >= 2:
            names |= {name_of(t) for t in (n.targets if isinstance(n, ast.Assign) else [n.target])} - {""}
            made.append(ref(f, n))
    read = [(f, n) for f, n in tree.walk(ast.Subscript, ast.Call)
            if isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Load) and name_of(n.value) in names and not isinstance(n.slice, ast.Constant)
            or method(n, "get") and name_of(n.func.value) in names and n.args and not isinstance(n.args[0], ast.Constant)]
    return [Part("словник символ → властивості", sorted_refs(made)), Part("гра читає зі словника", sorted_refs(read))]


def is_char(n: ast.AST | None) -> bool:
    """'#', '.', '🧱' — a cell's symbol, emoji with its variation selector too."""
    return isinstance(n, ast.Constant) and isinstance(n.value, str) and 1 <= len(n.value) <= 2


def is_number(n: ast.AST) -> bool:
    """0, -1, 1.25 — (0, -1) is a direction, (90, 90, 90) a colour, (1.2, 1.25) a size: none of them a cell's properties."""
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
        return is_number(n.operand)
    return isinstance(n, ast.Constant) and type(n.value) in (int, float)
