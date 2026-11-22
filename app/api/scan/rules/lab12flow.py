"""Where a value goes through the game's code, scope by scope — the key a player pressed, a direction taken out of a dict."""
import ast

from scan.rules.lab12util import BUILTIN_METHODS, DEFS, name_of, own, scopes
from scan.tree import Tree


class Flow:
    """Where a value goes, scope by scope: a local of one function, an attribute, a function that returns it, a parameter it is
    passed in. `dx` in another function is another `dx`."""

    def __init__(self, tree: Tree):
        self.held: set[tuple] = set()  # (scope id, name) · (".", attr) · ("f", function)
        self.defs = {d.name: d for _, d in tree.walk(*DEFS)}
        names = [d.name for _, d in tree.walk(*DEFS)]
        self.methods = {d.name: d for _, d in tree.walk(*DEFS) if names.count(d.name) == 1 and d.name not in BUILTIN_METHODS}

    def named(self, n: ast.AST, sid: int) -> bool:
        return isinstance(n, ast.Name) and (sid, n.id) in self.held or isinstance(n, ast.Attribute) and (".", n.attr) in self.held

    def mentions(self, n: ast.AST, sid: int) -> bool:
        return any(self.named(x, sid) for x in ast.walk(n))

    def callee(self, call: ast.Call):
        """The game's own function a call runs: move(…) or self.move(…), never random.choice(…)."""
        f = call.func
        name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) and name_of(f.value) == "self" else ""
        return self.defs.get(name)

    def returns(self, n: ast.AST) -> bool:
        return isinstance(n, ast.Call) and (d := self.callee(n)) is not None and ("f", d.name) in self.held

    def hold(self, target: ast.AST, sid: int):
        """The names a target binds: dx, dy of `key, (dx, dy)`, `self.pos`; `pos[0] = …` binds none."""
        if isinstance(target, (ast.Tuple, ast.List)):
            for e in target.elts:
                self.hold(e, sid)
        elif isinstance(target, ast.Starred):
            self.hold(target.value, sid)
        elif isinstance(target, ast.Name):
            self.held.add((sid, target.id))
        elif isinstance(target, ast.Attribute):
            self.held.add((".", target.attr))

    def give(self, call: ast.Call, sid: int, carries):
        """move(key) → move's parameter holds it too; move(*DIRS[k]) — every parameter from there on. A call that hands the value over
        may run another object's method too — player.pos.moved(*d) — when the repo defines that name once and no dict or str has it."""
        d = self.callee(call) or isinstance(call.func, ast.Attribute) and self.methods.get(call.func.attr)
        if not d:
            return
        names = [a.arg for a in d.args.posonlyargs + d.args.args]
        names = names[1:] if names[:1] in (["self"], ["cls"]) and isinstance(call.func, ast.Attribute) else names
        for i, a in enumerate(call.args):
            if isinstance(a, ast.Starred) and carries(a.value, sid):
                self.held |= {(id(d), p) for p in names[i:]}
            elif i < len(names) and carries(a, sid):
                self.held.add((id(d), names[i]))
        self.held |= {(id(d), k.arg) for k in call.keywords if k.arg in names and carries(k.value, sid)}

    def spread(self, tree: Tree, carries, iterates=lambda e, sid: False):
        """Follow the value until nothing new: assigned, iterated, returned, passed."""
        for _ in range(6):
            before = len(self.held)
            for _, scope in scopes(tree):
                sid = id(scope)
                for n in own(scope):
                    if isinstance(n, ast.Return) and isinstance(scope, DEFS) and n.value and carries(n.value, sid):
                        self.held.add(("f", scope.name))
                    elif isinstance(n, ast.Assign) and carries(n.value, sid):
                        for t in n.targets:
                            self.hold(t, sid)
                    elif isinstance(n, (ast.For, ast.comprehension)) and iterates(n.iter, sid):
                        self.hold(n.target, sid)
                    elif isinstance(n, ast.Call):
                        self.give(n, sid, carries)
            if len(self.held) == before:
                return
