"""Lab 3: the engine apart from the output — the game's class neither prints nor reads keys."""
import ast
import re

from scan.rules.lab3 import DEFS, dunder, index, methods, stateful
from scan.rules.lab3a import instances
from scan.tree import File, Tree, ref
from scan.types import Part, rule

DOUBT = {
    "logic-render-split": "клас гри лише тримає стан і приймає команди, а вивід (консоль чи графіка) живе окремо й читає стан із нього",
}
UI = {"pygame", "tkinter", "Tkinter", "customtkinter", "curses", "msvcrt", "arcade", "keyboard", "colorama", "termcolor", "rich", "readchar",
      "getch", "pynput", "turtle", "pyglet", "blessed", "asciimatics", "PyQt5", "PyQt6", "PySide6", "kivy", "pgzrun", "pgzero"}
UI_METHODS = {"blit", "addstr", "addch", "getch", "getkey", "mainloop", "create_rectangle", "create_text", "create_oval", "create_image"}
ENGINE = re.compile(r"game|engine|field|board|level|world|maze|grid|map|labyrinth|dungeon|state|logic|model", re.IGNORECASE)
VIEW = re.compile(r"render|view|ui$|gui|screen|window|display|app$|menu|console|draw|paint|scene|sprite|button|widget|hud|camera|sound|audio"
                  r"|music|input|control|^key|mouse", re.IGNORECASE)


def ui_names(f: File) -> set[str]:
    """What the file's imports of interface libraries are called in it: pygame, pg, Fore, messagebox."""
    out = set()
    for n in ast.walk(f.ast):
        if isinstance(n, ast.Import):
            out |= {a.asname or a.name.split(".")[0] for a in n.names if a.name.split(".")[0] in UI}
        elif isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] in UI:
            out |= {a.asname or a.name for a in n.names if a.name != "*"}
    return out


def touches(node, names: set[str]) -> list[ast.AST]:
    """print, input, os.system, sys.stdout, pygame.…, screen.blit(…) — the screen and the keyboard."""
    out = []
    for n in ast.walk(node):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("print", "input") \
                or isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in UI_METHODS \
                or isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and (n.value.id, n.attr) in (("os", "system"), ("sys", "stdout"), ("sys", "stdin")) \
                or isinstance(n, ast.Name) and n.id in names:
            out.append(n)
    return out


@rule("logic-render-split")
def split(tree: Tree) -> list[Part]:
    ix = index(tree)
    names = {f.path: ui_names(f) for f in tree.files}
    clean, dirty = [], []
    for k, (f, c) in ix.classes.items():
        if k in ix.exceptions or not ENGINE.search(k) or VIEW.search(k) or not stateful(c) or sum(not dunder(m) for m in methods(c)) < 2:
            continue
        hits = touches(c, names[f.path])
        (dirty if hits else clean).append((f, c, hits))
    held = instances(ix, {c.name for _, c, _ in clean})
    lows = [c.name.lower() for _, c, _ in clean]

    def engine(f, v) -> bool:  # an object of the engine: a known holder, or a parameter called game / engine / board
        return held(f, v) or isinstance(v, ast.Name) and any(v.id.lower() == k or len(v.id) >= 4 and k.endswith(v.id.lower()) for k in lows)
    reads = []
    for f, fn in ix.walk(*DEFS):
        if any(ix.under(fn, c) for _, c, _ in clean) or not touches(fn, names[f.path]):
            continue
        reads += [(f, n) for n in ast.walk(fn) if isinstance(n, ast.Attribute) and engine(f, n.value)][:1]
    first = [(f, h[0], c.name) for f, c, h in dirty]
    return [Part("клас гри без print / input", [ref(f, n) for f, n, _ in first] or [ref(f, c) for f, c, _ in clean],
                 ok=bool(clean) and not dirty, got=f"{first[0][2]} виводить сам" if first else ""),
            Part("вивід бере стан із двіжка", [ref(f, n) for f, n in reads])]
