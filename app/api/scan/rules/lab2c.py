"""Lab 2, directions as (dx, dy) tuples and the line where they move something."""
import ast

from scan.rules.lab12flow import Flow
from scan.rules.lab12util import called, method, name_of, own, scopes, sorted_refs
from scan.tree import Tree
from scan.types import Part, rule


def step(e: ast.AST) -> int | None:
    if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub):
        v = step(e.operand)
        return None if v is None else -v
    return e.value if isinstance(e, ast.Constant) and type(e.value) is int else None


def is_dir(e: ast.AST, named: set[str]) -> bool:
    """(0, -1), (1, 0), (1, 1) — or UP, a name given one."""
    if isinstance(e, ast.Tuple) and len(e.elts) == 2:
        v = [step(x) for x in e.elts]
        return None not in v and v != [0, 0] and all(abs(x) <= 1 for x in v)
    return isinstance(e, ast.Name) and e.id in named


def directions(v: ast.AST | None, named: set[str]) -> bool:
    """{'w': (0, -1), 's': (0, 1), …} or [(0, 1), (1, 0), …]: two directions at least."""
    items = v.values if isinstance(v, ast.Dict) else v.elts if isinstance(v, (ast.List, ast.Tuple, ast.Set)) else []
    return sum(is_dir(e, named) for e in items) >= 2


def keyed(n: ast.AST, named: set[str]) -> bool:
    """The card's key → direction table: {'w': (0, -1), …}, {'w': lambda: (0, -1), …}, dict(zip("wasd", [(0, -1), …]))."""
    if isinstance(n, ast.Dict):
        return sum(is_dir(v.body if isinstance(v, ast.Lambda) else v, named) for v in n.values) >= 2
    return called(n, "dict") and bool(n.args) and called(n.args[0], "zip") and any(directions(a, named) for a in n.args[0].args)


@rule("lab2-direction-tuples")
def direction_tuples(tree: Tree) -> list[Part]:
    named = {t.id for f in tree.files if not f.test for n in f.ast.body if isinstance(n, ast.Assign) and is_dir(n.value, set())
             for t in n.targets if isinstance(t, ast.Name)}  # UP = (0, -1) beside {'w': UP, …}
    found = [(f, n) for f, n in tree.walk(ast.Dict, ast.List, ast.Tuple, ast.Set) if directions(n, named)]
    holders = {name_of(t) for _, n in tree.walk(ast.Assign, ast.AnnAssign) if directions(n.value, named) or n.value and keyed(n.value, named)
               for t in (n.targets if isinstance(n, ast.Assign) else [n.target])} - {""}
    flow = Flow(tree)

    def holds(e, sid=0):  # DIRS · DIRS[key] · DIRS.get(key) · DIRS.values() · an inline list of directions
        return (directions(e, named) or name_of(e) in holders or isinstance(e, ast.Subscript) and holds(e.value)
                or method(e, "values", "items", "get") and holds(e.func.value))

    def taken(e, sid):  # DIRS[key] · DIRS.get(key) · d · d[0] · next_dir() — a direction already taken out, not DIRS itself
        if isinstance(e, ast.Subscript):
            return holds(e.value) or taken(e.value, sid)
        return method(e, "get") and holds(e.func.value) or flow.named(e, sid) or flow.returns(e)

    flow.spread(tree, taken, holds)
    moved = [(f, n) for f, scope in scopes(tree) for n in own(scope) if shifts(n, flow, id(scope))]
    dirs = sorted(sorted_refs(found), key=lambda r: "{" not in r.text)
    home = {r.file for r in dirs if "{" in r.text}  # the key → direction dict's file moves the player; a sparkle's offsets elsewhere do not
    # neighbour offsets of a BFS beside an if-chain of keys are no key → direction table (audit T401)
    table = sorted_refs([(f, n) for f, n in tree.walk(ast.Dict, ast.Call) if keyed(n, named)])
    return [Part("словник клавіша → (dx, dy)", table or dirs, ok=bool(table)),
            Part("зсув на (dx, dy)", sorted(sorted_refs(moved), key=lambda r: r.file not in home))]


def shifts(n: ast.AST, flow: Flow, sid: int) -> bool:
    """x + dx, pos[1] + d[1], self.x += dx — a coordinate moved by a direction, not dx + dy."""
    if isinstance(n, ast.AugAssign):
        return isinstance(n.op, (ast.Add, ast.Sub)) and flow.mentions(n.value, sid) and not flow.mentions(n.target, sid)
    return isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)) and flow.mentions(n.left, sid) != flow.mentions(n.right, sid)
