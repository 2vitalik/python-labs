"""Rules of labs 1–2 (scan/rules/lab1*.py, lab2*.py) on small samples: a «yes» and a trap per rule. No database.

cd app/api && python3 tests/scan_lab12.py"""
import sys
import tempfile
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scan.rules import DOUBT, LLM, MANUAL
from scan.run import scan
from scan.types import RULES

MINE = {"lab1-conditions", "lab1-data-types", "lab1-function-params", "lab1-loops", "lab1-scope", "lab1-cell-check", "lab1-field-output",
        "lab1-game-loop", "lab1-move-player", "lab1-own-functions", "lab1-read-key", "lab2-binary-save", "lab2-dict-tricks", "lab2-sets",
        "lab2-slices-comprehensions", "lab2-unpacking", "lab2-cell-dict", "lab2-direction-tuples", "lab2-grid-matrix", "lab2-save-text",
        "lab2-string-methods", "level-from-txt", "score-records"}

CASES = [  # slug, the state it must be, {file: code}, what the case is about, the parts it must miss
    ("lab1-conditions", "full", {"g.py": """
        def step(x, w, key, alive):
            if key == "a":
                x -= 1
            elif key == "d" or key == "D":
                x += 1
            else:
                return None
            if 0 <= x < w and not alive:
                return x
        """}, "усі шість конструкцій", set()),
    ("lab1-conditions", "part", {"g.py": """
        def step(x, w, key):
            if key == "a":
                x -= 1
            else:
                if key == "d":
                    x += 1
            if x >= 0 and x < w or not key:
                return x
        """}, "else: if — не elif; x >= 0 and x < w — не подвійне порівняння", {"elif", "a < b < c"}),

    ("lab1-loops", "full", {"g.py": """
        def scan(field, enemies):
            for y in range(len(field)):
                if not field[y]:
                    continue
            for e in enemies:
                if e == "E":
                    break
            else:
                print("ворога поруч нема")
            while True:
                break
        """}, "for з range, while, continue, break, for-else", set()),
    ("lab1-loops", "part", {"g.py": """
        def run(cells):
            for c in cells:
                print(c)
            while cells:
                cells.pop()
                if not cells:
                    break
            try:
                pass
            except ValueError:
                pass
            else:
                print("ok")
        """}, "for без range, else у try — не у циклу", {"for з range", "continue", "else у циклу"}),

    ("lab1-scope", "full", {"g.py": """
        score = 0
        def add(points):
            global score
            score += points
        def counter():
            steps = 0
            def step():
                nonlocal steps
                steps += 1
                return steps
            return step
        add(1)
        tick = counter()
        tick()
        """}, "global і nonlocal, обидва змінюють змінну", set()),
    ("lab1-scope", "none", {"g.py": """
        score = 0
        global record
        def show():
            global score
            print(score)
        def outer():
            count = 1
            def inner():
                nonlocal count
                return count
            return inner()
        show()
        outer()
        """}, "global лише щоб прочитати, global на рівні модуля, nonlocal без присвоєння — нічого не змінюють", set()),

    ("lab1-data-types", "full", {"g.py": """
        name = "Hero"
        score = 0
        speed = 0.5
        running = True
        winner = None
        print(name, score, speed, running, winner)
        """}, "кожен тип на своєму місці", set()),
    ("lab1-data-types", "part", {"g.py": """
        '''A docstring is no str of the game.'''
        score = 0
        while True:
            print("Рахунок:", score, flush=True)
            break
        """}, "while True і flush=True — не «гра триває»", {"float", "bool", "None"}),

    ("lab1-function-params", "full", {"g.py": """
        def move(dx, dy, /, *, speed=1):
            return dx * speed, dy * speed
        def best(scores):
            def bonus(s):
                return s + 1
            return max(map(bonus, scores), key=lambda s: abs(s))
        print(move(1, 0, speed=2), best([1, 2]), min(3, 4), sum([1]))
        """}, "за замовчуванням, за іменем, * і /, lambda, вкладена, три вбудовані", set()),
    ("lab1-function-params", "part", {"g.py": """
        def show(*cells, sep=" "):
            def unused():
                return 1
            print(*cells, sep=sep, end="")
        show("#", ".")
        print(len("ab"), input())
        double = lambda x: x * 2
        """}, "print(end=) — виклик чужої функції; *cells — не голий *; вкладена не вжита; одна вбудована",
     {"виклик за іменем", "/ у параметрах", "вкладена функція", "три вбудовані понад print та input"}),

    ("lab1-own-functions", "full", {"g.py": """
        def read_key():
            return input()
        def move(x, key):
            return x + (1 if key == "d" else -1)
        def main():
            x = 0
            x = move(x, read_key())
        main()
        """}, "три def, кожен викликається", set()),
    ("lab1-own-functions", "part", {"g.py": """
        import pygame
        class Player:
            def __init__(self):
                self.x = 0
            def update(self):
                self.x += 1
        def fact(n):
            return 1 if n < 2 else n * fact(n - 1)
        def unused():
            pass
        def draw():
            pygame.display.update()
        draw()
        """}, "рекурсія — не виклик; pygame.display.update() — не наш update; __init__ не рахується", {"кожна викликається"}),

    ("lab1-read-key", "full", {"g.py": """
        import msvcrt
        def read_key():
            return msvcrt.getwch().lower()
        def step(x, key):
            if key == "a":
                return x - 1
            return x
        x = step(0, read_key())
        """}, "msvcrt → функція → параметр → порівняння з 'a'", set()),
    ("lab1-read-key", "full", {"g.py": """
        import pygame
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                print("up")
        """}, "подія pygame і K_UP", set()),
    ("lab1-read-key", "part", {"g.py": """
        import random
        def ask():
            choice = input("Ім'я: ")
            print(choice)
        def spawn(cells, grid):
            x, y = random.choice(cells)
            cell = grid[y][x]
            if cell == "#":
                return None
        ask()
        """}, "choice в іншій функції і random.choice — не клавіша; cell == '#' — не команда", {"клавіша → команда"}),

    ("lab2-string-methods", "full", {"g.py": """
        line = " ##.# \\n"
        cells = line.strip().split("#")
        print("".join(cells), f"Рахунок: {len(cells)}")
        """}, "split, strip, join, f-рядок", set()),
    ("lab2-string-methods", "part", {"g.py": """
        import os
        import re
        import threading
        path = os.path.join("levels", "1.txt")
        parts = re.split(",", "a,b")
        t = threading.Thread(target=print)
        t.join()
        name = " Hero ".strip()
        print(f"Привіт")
        """}, "os.path.join, re.split, thread.join(), f-рядок без {…}", {"split", "join", "f-рядок"}),
    ("lab2-string-methods", "full", {"g.py": """
        from pathlib import Path
        rows = Path("level.txt").read_text().splitlines()
        print(", ".join(r.strip() for r in rows), f"рядків: {len(rows)}")
        """}, "аудит: splitlines на рядку, що повернув виклик модуля, — рядковий метод", set()),

    ("lab2-slices-comprehensions", "full", {"g.py": """
        rows = ["#.#", "..."]
        field = [list(r) for r in rows]
        top = rows[0][:2]
        for y, row in enumerate(field):
            for a, b in zip(row, row[1:]):
                print(y, a, b, top)
        """}, "включення, зріз, enumerate, zip", set()),
    ("lab2-slices-comprehensions", "none", {"g.py": """
        total = sum(x for x in range(3))
        letters = {c for c in "ab"}
        print(total, letters)
        """}, "генераторний вираз і множинне включення — не спискове", set()),

    ("lab2-unpacking", "full", {"g.py": """
        def spawn(kind, *args, **kwargs):
            return kind, args, kwargs
        pos = (1, 2)
        x, y = pos
        first, *rest = [1, 2, 3]
        spawn("enemy", x, y, hp=3)
        """}, "x, y = pos, first, *rest, *args і **kwargs у вжитій функції", set()),
    ("lab2-unpacking", "none", {"g.py": """
        def unused(*args):
            return args
        x, y = 0, 0
        print(*[x, y])
        """}, "x, y = 0, 0 — літерал; print(*…) — у виклику; *args у функції, якої ніхто не кличе", set()),

    ("lab2-sets", "full", {"g.py": """
        visited = set()
        cells = {(0, 0), (0, 1)}
        visited.add((0, 0))
        if (0, 1) not in visited:
            left = cells - visited
        """}, "add, in, різниця множин", set()),
    ("lab2-sets", "none", {"g.py": """
        import pygame
        flags = pygame.HWSURFACE | pygame.DOUBLEBUF
        seen = []
        seen.append(1)
        if 1 in seen:
            n = 5 - 1
        """}, "прапорці pygame, список, числа — не множини", set()),

    ("lab2-dict-tricks", "full", {"g.py": """
        CELLS = {"#": {"pass": False}, ".": {"pass": True}}
        passable = {ch: info["pass"] for ch, info in CELLS.items()}
        print(passable.get("?", False))
        """}, "словникове включення, get з запасним, словник словників", set()),
    ("lab2-dict-tricks", "none", {"g.py": """
        import os
        import requests
        import tkinter as tk
        home = os.environ.get("HOME", "/")
        r = requests.get("http://x", {"a": 1})
        text = tk.Text()
        body = text.get("1.0", tk.END)
        """}, "os.environ.get, requests.get, Text.get — не словники гри", set()),

    ("lab2-cell-dict", "full", {"g.py": """
        CELLS = {"#": {"pass": False, "points": 0}, "$": {"pass": True, "points": 10}}
        grid = [list("#$")]
        def can_step(x, y):
            return CELLS[grid[y][x]]["pass"]
        can_step(1, 0)
        """}, "символ → властивості, рух питає словник", set()),
    ("lab2-cell-dict", "none", {"g.py": """
        DIRS = {"w": (0, -1), "s": (0, 1)}
        EMOJI = {"#": "🧱", ".": " "}
        COLORS = {"#": (90, 90, 90), ".": (0, 0, 0)}
        print(DIRS["w"], EMOJI["#"], COLORS["."])
        """}, "напрямки, емодзі, кольори — не властивості клітинки", set()),
    ("lab2-cell-dict", "part", {"g.py": """
        OBJECTS = {"#": {"name": "стіна"}, ".": {"name": "підлога"}}
        def step(ch):
            if ch == "#":
                return False
            return True
        """}, "словник є, але гра його не питає", {"гра читає зі словника"}),

    ("lab2-direction-tuples", "full", {"g.py": """
        DIRS = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
        def move(x, y, key):
            dx, dy = DIRS[key]
            return x + dx, y + dy
        """}, "словник клавіша → (dx, dy) і зсув", set()),
    ("lab2-direction-tuples", "full", {"g.py": """
        DIRS = {"w": (0, -1), "s": (0, 1)}
        class Pos:
            def __init__(self, x, y):
                self.x, self.y = x, y
            def moved(self, dx, dy, /):
                return Pos(self.x + dx, self.y + dy)
        class Game:
            def __init__(self):
                self.player = Pos(0, 0)
            def step(self, key):
                self.player = self.player.moved(*DIRS[key])
        """}, "напрямок у метод іншого обʼєкта через *DIRS[key], параметри до /", set()),
    ("lab2-direction-tuples", "part", {"g.py": """
        DIRS = {"w": (0, -1), "s": (0, 1)}
        START = (1, 1)
        def sparkle(x, dx):
            return x + dx
        def spawn():
            x, y = START
            return x + 1
        def pick(key):
            return DIRS[key]
        """}, "dx іншої функції, старт (1, 1) — не напрямок; напрямок взято, але не додано", {"зсув на (dx, dy)"}),
    ("lab2-direction-tuples", "part", {"g.py": """
        def move(r, c, key):
            if key == "w":
                r -= 1
            elif key == "s":
                r += 1
            return r, c
        def neighbours(grid, r, c):
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                yield grid[nr][nc]
        """}, "аудит: сусіди BFS списком, клавіші — ланцюжком if, словника клавіша → напрямок нема", {"словник клавіша → (dx, dy)"}),
    ("lab2-direction-tuples", "full", {"g.py": """
        DIRS = dict(zip("wasd", [(0, -1), (-1, 0), (0, 1), (1, 0)]))
        def move(x, y, key):
            dx, dy = DIRS[key]
            return x + dx, y + dy
        """}, "аудит: словник через dict(zip(…))", set()),

    ("lab2-grid-matrix", "full", {"g.py": """
        def load(rows):
            return [list(r) for r in rows]
        state = {"grid": load(["#.", ".."])}
        def step(state, x, y):
            if state["grid"][y][x] == ".":
                state["grid"][y][x] = "@"
        step(state, 1, 0)
        """}, "список списків через функцію і словник стану, читання й зміна [y][x]", set()),
    ("lab2-grid-matrix", "none", {"g.py": """
        LEVEL = ["###", "#.#"]
        pairs = [s.split("=") for s in ["a=1"]]
        def cell(x, y):
            return LEVEL[y][x]
        def clear(x, y):
            LEVEL[y] = LEVEL[y][:x] + "." + LEVEL[y][x + 1:]
        print(pairs[0][1], cell(1, 1))
        """}, "поле — список рядків; pairs — список пар, не поле", set()),

    ("lab2-save-text", "full", {"g.py": """
        def save(score):
            with open("results.txt", "a", encoding="utf-8") as f:
                f.write(f"{score}\\n")
        save(3)
        """}, "open(…, 'a') і write", set()),
    ("lab2-save-text", "none", {"g.py": """
        import pickle
        from PIL import Image
        def ensure_level(path):
            with open(path, "w") as f:
                f.write("###")
        with open("level1.txt", "w") as f:
            f.write("#.#")
        with open("save.pkl", "wb") as f:
            pickle.dump({}, f)
        wall = Image.open("wall.png")
        """}, "запис рівня, двійковий файл, Image.open — не результат у текстовий файл", set()),

    ("lab2-binary-save", "full", {"g.py": """
        import pickle
        def save(state):
            with open("save.pkl", "wb") as f:
                pickle.dump(state, f)
        def load():
            with open("save.pkl", "rb") as f:
                return pickle.load(f)
        """}, "pickle.dump і pickle.load", set()),
    ("lab2-binary-save", "full", {"s.py": """
        import struct
        def pack(score):
            return struct.pack("<i", score)
        def unpack(data):
            return struct.unpack("<i", data)[0]
        def save(score):
            with open("best.bin", "wb") as f:
                f.write(pack(score))
        """}, "struct.pack в одній функції, файл 'wb' в іншій того ж модуля", set()),
    ("lab2-binary-save", "none", {"net.py": """
        import pickle
        import socket
        import struct
        sock = socket.socket()
        sock.send(struct.pack("<i", 1) + pickle.dumps({"a": 1}))
        """}, "байти для сокета — не файл", set()),

    ("level-from-txt", "full", {"levels/level1.txt": "#.#\n", "g.py": """
        def load_level(path):
            with open(path, encoding="utf-8") as f:
                return [list(line.strip()) for line in f]
        field = load_level("levels/level1.txt")
        """}, "файл рівня і функція, що його читає", set()),
    ("level-from-txt", "part", {"level1.txt": "#.#\n", "g.py": """
        FIELD = ["#.#", "..."]
        with open("scores.txt", encoding="utf-8") as f:
            best = f.read()
        """}, "файл рівня лежить, але гра читає лише рекорди", {"гра читає рівень з файлу"}),
]


def run(files: dict[str, str], slug: str):
    with tempfile.TemporaryDirectory() as d:
        for name, src in files.items():
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(textwrap.dedent(src).lstrip("\n"), encoding="utf-8")
        return next(f for f in scan(Path(d), only={slug}))


bad = 0
for slug, want, files, why, missing in CASES:
    f = run(files, slug)
    lacks = {p.label for p in f.parts if not p.ok}
    ok = f.state == want and (not missing or lacks == missing)
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {slug:28} {want:4} {why}" + ("" if ok else f"  → {f.state} {f.note}"))
covered = {c[0] for c in CASES}
ruled = {s for s in MINE if s in RULES}
one = [s for s in MINE if (s in RULES) + (s in LLM) + (s in MANUAL) != 1 or s in DOUBT and s not in RULES]
print(f"\n{len(CASES) - bad} з {len(CASES)} · правил: {len(covered)} з {len(ruled)} · LLM: {len(MINE & set(LLM))}"
      + (f" · не рівно в одному: {one}" if one else ""))
sys.exit(1 if bad or one or covered != ruled else 0)
