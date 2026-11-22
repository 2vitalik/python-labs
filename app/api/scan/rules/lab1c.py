"""Lab 1, the key the player presses: where it is read and where it becomes a command."""
import ast
import re

from scan.rules.lab12flow import Flow
from scan.rules.lab12util import DEFS, called, method, name_of, own, scopes, sorted_refs
from scan.tree import Tree, ref
from scan.types import Part, rule

READS = {"getch", "getwch", "getche", "getwche", "getkey", "get_wch", "read_key", "read_event", "readkey", "readchar", "read_hotkey"}
WIN = {"is_pressed", "GetAsyncKeyState", "GetKeyState"}  # asked after one key by name: keyboard.is_pressed('w')
EVENT = {"key", "keysym", "char", "unicode", "keycode", "scancode", "scan_code"}  # what a key event carries: event.key, never a bare `key`
HOOKS = {"on_key_press", "on_key_release"}  # arcade and pyglet call these with the key
WORDS = {"up", "down", "left", "right", "space", "escape", "esc", "enter", "return", "quit", "exit", "stop"}
MOVE = re.compile(r"['\"](w|a|s|d|up|down|left|right)['\"]|K_(UP|DOWN|LEFT|RIGHT|[wasd])\b|key\.(UP|DOWN|LEFT|RIGHT)\b|dir|move|wasd|хід|рух",
                  re.IGNORECASE)
BIND = re.compile(r"<(Key|KeyPress|KeyRelease)(-.+)?>|<(Up|Down|Left|Right|space|Return|Escape|[A-Za-z0-9])>")


def reads(n: ast.AST) -> bool:
    """A call that waits for or asks after a key: input(), msvcrt.getwch(), stdscr.getch(), keyboard.read_key(), pygame.key.get_pressed()."""
    return called(n, "input", *READS) or method(n, *READS, *WIN) or method(n, "get_pressed") and name_of(n.func.value) == "key"


def key_const(n: ast.AST) -> bool:
    """'w', b'H', 'up', pygame.K_UP, arcade.key.LEFT, curses.KEY_UP, ord('q') — or a tuple of them."""
    if isinstance(n, (ast.Tuple, ast.List, ast.Set)):
        return any(key_const(e) for e in n.elts)
    if isinstance(n, ast.Constant):
        v = n.value
        return isinstance(v, (str, bytes)) and (1 <= len(v) <= 2 or isinstance(v, str) and v.lower() in WORDS)
    if isinstance(n, (ast.Attribute, ast.Name)):
        name = name_of(n)
        return name.startswith(("K_", "KSCAN_", "KEY_", "Key_")) or isinstance(n, ast.Attribute) and name_of(n.value) in ("key", "Key")
    return called(n, "ord")


class Keys(Flow):
    """Where the key lives — a key read in one function is not a `key` of another."""

    def has(self, n: ast.AST, sid: int) -> bool:
        """The key itself: the read, event.key, a name it was put in, key.lower(), key[0], get_key()."""
        if isinstance(n, ast.Call) and self.callee(n):
            return self.returns(n)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and not reads(n):
            return self.has(n.func.value, sid)
        if called(n, "str", "chr", "list") and n.args:
            return self.has(n.args[0], sid)
        if isinstance(n, ast.Subscript):
            return self.has(n.value, sid)
        if isinstance(n, ast.IfExp):
            return self.has(n.body, sid) or self.has(n.orelse, sid)
        return reads(n) or isinstance(n, ast.Attribute) and n.attr in EVENT or self.named(n, sid)


@rule("lab1-read-key")
def read_key(tree: Tree) -> list[Part]:
    keys, read, command = Keys(tree), [], []
    for f, n in tree.walk(ast.Call, ast.Compare, *DEFS):
        if reads(n) or isinstance(n, ast.Compare) and any(name_of(c) in ("KEYDOWN", "KEYUP") for c in n.comparators):
            read.append(ref(f, n))
        elif isinstance(n, DEFS) and n.name in HOOKS and len(n.args.args) > 1:
            read.append(ref(f, n))
            keys.held.add((id(n), n.args.args[1].arg))
        elif method(n, "bind", "bind_all") and n.args and isinstance(n.args[0], ast.Constant) and BIND.fullmatch(str(n.args[0].value)):
            read.append(ref(f, n))
            command += [] if n.args[0].value.startswith("<Key") else [ref(f, n)]  # bind("<Up>", up) is a key → command already
        elif method(n, "Listener") and any(k.arg == "on_press" for k in n.keywords):
            read.append(ref(f, n))
    keys.spread(tree, keys.has)  # key = msvcrt.getwch() → key = key.lower() → return key → cmd = get_key() → move(cmd)
    for f, scope in scopes(tree):
        command += [ref(f, n) for n in own(scope) if is_command(n, keys, id(scope))]
    moves = lambda refs: sorted(sorted_refs(refs), key=lambda r: not MOVE.search(r.text))
    return [Part("читання клавіші", moves(read)), Part("клавіша → команда", moves(command))]


def is_command(n: ast.AST, keys: Keys, sid: int) -> bool:
    """Where the key turns into what the game does: compared with a key, looked up in a dict, matched, asked after by name."""
    if isinstance(n, ast.Compare):
        sides = [n.left, *n.comparators]
        letters = any(isinstance(o, (ast.In, ast.NotIn)) and isinstance(c, ast.Constant) and isinstance(c.value, str) and c.value.isalpha()
                      for o, c in zip(n.ops, n.comparators))  # key in "wasd"
        return any(keys.has(s, sid) for s in sides) and (letters or any(key_const(s) for s in sides))
    if isinstance(n, ast.Subscript):  # DIRS[key] · pressed[pygame.K_w]
        return isinstance(n.ctx, ast.Load) and (keys.has(n.slice, sid) or key_const(n.slice) and keys.has(n.value, sid))
    if isinstance(n, ast.Match):
        return keys.has(n.subject, sid) and any(isinstance(c.pattern, (ast.MatchValue, ast.MatchOr)) for c in n.cases)
    if method(n, "get") and n.args:
        return keys.has(n.args[0], sid)
    asks = method(n, *WIN) or isinstance(n, ast.Call) and (d := keys.callee(n)) is not None and ("f", d.name) in keys.held  # is_key_pressed('w')
    return asks and bool(n.args) and key_const(n.args[0])
