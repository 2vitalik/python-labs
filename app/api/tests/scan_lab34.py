"""Rules of labs 3–4 (scan/rules/lab3*.py, lab4*.py) on small samples: a «yes» and a trap per rule. No database.

cd app/api && python3 tests/scan_lab34.py"""
import sys
import tempfile
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scan.run import scan

GAME = """
class Game:
    def __init__(self):
        self.x = 0
        self.won = False
    def move(self, dx):
        if self.x + dx < 0:
            return False
        self.x += dx
        self.won = self.x >= 2
        return True
    def state(self):
        return self.x, self.won
"""
CASES = [  # slug, the state it must be, {file: code}, what the case is about
    ("lab3-classes", "full", {"g.py": """
        class Field:
            def __init__(self, w, h):
                self.w, self.h = w, h
            def inside(self, x, y):
                return 0 <= x < self.w and 0 <= y < self.h
        class Player:
            def __init__(self):
                self.x = 0
            def move(self, dx):
                self.x += dx
        field, player = Field(3, 3), Player()
        """}, "два класи зі станом і методами, обидва створено"),
    ("lab3-classes", "none", {"g.py": """
        class Settings:
            WIDTH = 10
        class Game:
            def __init__(self):
                self.score = 0
            def run(self):
                pass
        Game().run()
        """}, "клас без стану не рахується — лишається один з двох"),

    ("lab3-base-class", "full", {"g.py": """
        class Cell:
            def on_enter(self, game):
                return True
        class Wall(Cell):
            def on_enter(self, game):
                return False
        class Coin(Cell):
            def on_enter(self, game):
                game.score += 1
                return True
        class Game:
            def __init__(self):
                self.score = 0
            def step(self, cell):
                return cell.on_enter(self)
        """}, "два нащадки перевизначають on_enter, гра кличе метод"),
    ("lab3-base-class", "part", {"g.py": """
        class Cell:
            def on_enter(self, game):
                return True
        class Wall(Cell):
            def on_enter(self, game):
                return False
        class Coin(Cell):
            def on_enter(self, game):
                return True
        def step(game, cell):
            if isinstance(cell, Wall):
                return False
            return cell.on_enter(game)
        """}, "гра питає isinstance(cell, Wall)"),

    ("lab3-init-str", "full", {"g.py": """
        class Cell:
            def __init__(self, symbol):
                self.symbol = symbol
            def __str__(self):
                return self.symbol
        class Field:
            def __init__(self):
                self.cells = [Cell("#"), Cell(".")]
            def __str__(self):
                return "".join(str(c) for c in self.cells)
        field = Field()
        print(field)
        """}, "__init__, __str__ руками і print(field)"),
    ("lab3-init-str", "none", {"g.py": """
        from dataclasses import dataclass
        @dataclass
        class Cell:
            symbol: str
        print(Cell("#"))
        """}, "згенероване @dataclass — інша картка"),

    ("lab3-underscores", "full", {"g.py": """
        class Player:
            def __init__(self):
                self._hp = 3
                self.__secret = 1
        for _ in range(3):
            pass
        """}, "_hp, __secret і for _"),
    ("lab3-underscores", "none", {"g.py": """
        class Player:
            def __init__(self):
                self.hp = 3
        print(_("hi"))
        """}, "лише __init__ і виклик _() — не те"),

    ("lab3-eq-hash", "full", {"g.py": """
        class Pos:
            def __init__(self, x, y):
                self.x, self.y = x, y
            def __eq__(self, o):
                return (self.x, self.y) == (o.x, o.y)
            def __hash__(self):
                return hash((self.x, self.y))
            def __lt__(self, o):
                return (self.x, self.y) < (o.x, o.y)
        seen = {Pos(0, 0)}
        """}, "три методи руками"),
    ("lab3-eq-hash", "none", {"g.py": """
        from dataclasses import dataclass
        @dataclass(frozen=True, order=True)
        class Pos:
            x: int
            y: int
        seen = {Pos(0, 0)}
        """}, "згенеровані dataclass — інша картка"),

    ("lab3-container-methods", "full", {"g.py": """
        class Field:
            def __init__(self):
                self._cells = [1, 2, 3]
            def __len__(self):
                return len(self._cells)
            def __getitem__(self, i):
                return self._cells[i]
            def __iter__(self):
                return iter(self._cells)
            def __contains__(self, v):
                return v in self._cells
        field = Field()
        n, first, ok = len(field), field[0], 2 in field
        for c in field:
            pass
        """}, "чотири методи і їх використання"),
    ("lab3-container-methods", "none", {"g.py": """
        class Field:
            def __init__(self):
                self._cells = [1, 2, 3]
            def __len__(self):
                return len(self._cells)
            def __contains__(self, v):
                return v in self._cells
        cells = [1, 2]
        n, ok = len(cells), 1 in cells
        """}, "методи є, але len і in — на звичайному списку"),

    ("lab3-property", "full", {"g.py": """
        class Player:
            def __init__(self):
                self._hp = 3
            @property
            def is_alive(self):
                return self._hp > 0
            @property
            def hp(self):
                return self._hp
            @hp.setter
            def hp(self, v):
                self._hp = max(0, v)
        p = Player()
        if p.is_alive:
            p.hp -= 1
        """}, "обчислювана властивість, setter з max, звернення без дужок"),
    ("lab3-property", "part", {"g.py": """
        class Player:
            def __init__(self):
                self._hp = 3
            @property
            def hp(self):
                return self._hp
            @hp.setter
            def hp(self, v):
                self._hp = v
        print(Player().hp)
        """}, "геттер лише повертає атрибут, setter без перевірки"),

    ("lab3-mixins", "full", {"g.py": """
        class Tile:
            def __init__(self, x, y):
                self.x, self.y = x, y
        class Floor(Tile):
            pass
        class Movable:
            def __init__(self, *a, **kw):
                super().__init__(*a, **kw)
                self.speed = 1
            def step(self, dx):
                self.x += dx * self.speed
        class Dangerous:
            def hurt(self, player):
                player.hp -= 1
        class Rat(Movable, Dangerous, Tile):
            def __init__(self, x, y):
                super().__init__(x, y)
        rat = Rat(1, 1)
        rat.step(1)
        rat.hurt(None)
        """}, "два міксини з ужитими методами, super() проходить ланцюжок"),
    ("lab3-mixins", "part", {"g.py": """
        class Tile:
            def __init__(self, x, y):
                self.x, self.y = x, y
        class Floor(Tile):
            pass
        class Movable:
            def __init__(self, *a):
                self.speed = 1
            def step(self, dx):
                self.x += dx
        class Dangerous:
            def hurt(self, player):
                player.hp -= 1
        class Rat(Movable, Dangerous, Tile):
            def __init__(self, x, y):
                super().__init__(x, y)
        rat = Rat(1, 1)
        rat.step(1)
        rat.hurt(None)
        """}, "Movable.__init__ без super(): ланцюжок рветься"),

    ("lab3-classmethods", "full", {"g.py": """
        class Level:
            count = 0
            def __init__(self, rows):
                self.rows = rows
                Level.count += 1
            @classmethod
            def from_text(cls, text):
                return cls(text.splitlines())
            @staticmethod
            def clean(line):
                return line.strip()
        level = Level.from_text(Level.clean(" #.# "))
        """}, "другий конструктор, staticmethod, лічильник"),
    ("lab3-classmethods", "none", {"g.py": """
        class Level:
            SIZE = 10
            @classmethod
            def describe(cls):
                return "level"
            @staticmethod
            def helper():
                return 1
        print(Level.describe())
        """}, "classmethod не конструктор, staticmethod не вжито, лише константа"),

    ("logic-render-split", "full", {"engine.py": GAME, "view.py": """
        from engine import Game
        def render(game):
            print("@" * game.x)
        game = Game()
        render(game)
        """}, "Game без print, вивід читає game.x"),
    ("logic-render-split", "none", {"engine.py": GAME.replace("return True", "print(self.x)\n        return True")},
     "Game сам друкує"),

    ("lab4-closures", "full", {"g.py": """
        def make_handler(direction):
            def handler(game):
                game.move(direction)
            return handler
        HANDLERS = {"w": make_handler(-1), "s": make_handler(1)}
        HANDLERS["w"](None)
        """}, "фабрика обробників у словнику і виклик зі словника"),
    ("lab4-closures", "none", {"g.py": """
        class Game:
            def bind(self):
                return lambda event: self.move(event)
            def move(self, e):
                pass
        def log(func):
            def wrapper(*a):
                return func(*a)
            return wrapper
        @log
        def step():
            pass
        Game().bind()(1)
        """}, "lambda ловить лише self; декоратор через @ — інша картка"),

    ("lab4-closures", "full", {"g.py": """
        def make_power_timer():
            left = 0
            def start(n):
                nonlocal left
                left = n
            def tick():
                nonlocal left
                left -= 1
            return start, tick
        start_power, tick_power = make_power_timer()
        start_power(5)
        """}, "фабрика повертає кортеж функцій (R64)"),
    ("lab4-closures", "none", {"g.py": """
        def check(width):
            def inside(x):
                return 0 <= x < width
            return inside(3)
        print(check(5))
        """}, "вкладена функція читає змінну, але не повертається (R14)"),
    ("lab4-closures", "part", {"g.py": """
        def make_counter(start=0):
            n = start
            def add(k):
                nonlocal n
                n += k
            def get():
                return n
            return add, get
        add_score, get_score = make_counter()
        is_wall = lambda ch: ch == "#"
        print(is_wall("#"))
        """}, "аудит: створені add/get не кличуться; виклик lambda поруч — не виклик створеної функції"),
    ("lab4-decorator", "full", {"g.py": """
        import functools
        def log_move(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                print(func.__name__)
                return func(*args, **kwargs)
            return wrapper
        class Game:
            @log_move
            def move(self):
                pass
            @log_move
            def jump(self):
                pass
        """}, "wrapper і два місця з @"),
    ("lab4-decorator", "full", {"g.py": """
        class Processor:
            def __init__(self):
                self.handlers = {}
            def on(self, pid):
                def deco(func):
                    self.handlers[pid] = func
                    return func
                return deco
        processor = Processor()
        @processor.on(1)
        def a():
            pass
        @processor.on(2)
        def b():
            pass
        """}, "реєстратор @processor.on(…) — декоратор"),
    ("lab4-decorator", "none", {"g.py": """
        def make(f):
            def w():
                return f()
            return w
        make(print)()
        """}, "приймає й повертає внутрішню без @ — фабрика"),

    ("generators-iterators", "full", {"g.py": """
        def neighbors(x, y):
            for dx, dy in ((1, 0), (-1, 0)):
                yield x + dx, y + dy
        free = sum(1 for n in neighbors(0, 0))
        """}, "yield у циклі і споживання через sum"),
    ("generators-iterators", "none", {"g.py": """
        from contextlib import contextmanager
        from fastapi import Depends
        @contextmanager
        def opened(path):
            f = open(path)
            try:
                yield f
            finally:
                f.close()
        def get_db():
            for db in [1]:
                yield db
        def route(db=Depends(get_db)):
            pass
        class Pos:
            def __iter__(self):
                yield self.x
                yield self.y
        total = sum(x for x in range(3))
        """}, "yield у @contextmanager і в залежності FastAPI, x, y для розпаковки, лише генераторний вираз"),

    ("lab4-sequence-slices", "full", {"g.py": """
        class Path:
            def __init__(self, cells):
                self._cells = list(cells)
            def __len__(self):
                return len(self._cells)
            def __getitem__(self, key):
                if isinstance(key, slice):
                    return Path(self._cells[key])
                return self._cells[key]
        path = Path([1, 2, 3])
        head = path[:2]
        """}, "__getitem__ розрізняє slice, зріз у грі"),
    ("lab4-sequence-slices", "none", {"g.py": """
        class Field:
            def __init__(self):
                self.rows = [[1]]
            def __getitem__(self, pos):
                x, y = pos
                return self.rows[y][x]
        field = Field()
        part = field.rows[0][:1]
        """}, "__getitem__ без зрізу, зріз — на звичайному списку"),

    ("lab4-with-files", "full", {"g.py": """
        def load(path):
            with open(path, encoding="utf-8") as f:
                return f.read()
        class Saver:
            def __enter__(self):
                self.f = open("save.bin", "wb")
                return self.f
            def __exit__(self, *exc):
                self.f.close()
        """}, "with open; open у власному __enter__ — теж закриється"),
    ("lab4-with-files", "part", {"g.py": """
        def load(path):
            with open(path) as f:
                return f.read()
        def save(path, text):
            f = open(path, "w")
            f.write(text)
            f.close()
        """}, "один open поза with"),

    ("custom-exceptions", "full", {"g.py": """
        class LevelError(Exception):
            pass
        def load(text):
            try:
                return int(text)
            except ValueError as e:
                raise LevelError("bad level") from e
        def main():
            try:
                load("x")
            except LevelError as e:
                print(e)
            finally:
                print("bye")
        """}, "свій клас, raise from, except, finally"),
    ("custom-exceptions", "part", {"g.py": """
        class LevelError(Exception):
            pass
        def load(text):
            try:
                return int(text)
            except ValueError:
                raise LevelError("bad") from None
            finally:
                pass
        """}, "from None не загортає, свого except нема"),

    ("first-test", "full", {"game.py": GAME, "tests/test_game.py": """
        from game import Game
        def test_wall_blocks():
            assert Game().move(-1) is False
        """}, "pytest-тест на правило двіжка"),
    ("first-test", "none", {"game.py": GAME, "tests/test_game.py": """
        import game
        def test_prints(capsys):
            print("hi")
            assert "hi" in capsys.readouterr().out
        """, "tests/checks.py": """
        from game import Game
        def test_move():
            assert Game().move(1)
        """}, "тест консолі через capsys; файл не test_*.py — pytest його не збере"),

    ("unit-tests", "full", {"game.py": GAME, "tests/test_game.py": """
        from game import Game
        def test_move_right():
            g = Game()
            assert g.move(1) and g.x == 1
        def test_wall_blocks():
            assert Game().move(-1) is False
        def test_win():
            g = Game()
            g.move(1)
            g.move(1)
            assert g.won
        """}, "рух, стіна, виграш"),
    ("unit-tests", "part", {"game.py": GAME, "tests/test_game.py": """
        from game import Game
        def test_move_right():
            assert Game().move(1)
        def test_move_twice():
            g = Game()
            assert g.move(1) and g.move(1)
        def test_start():
            assert Game().x == 0
        """}, "три тести, але жодного на зіткнення і виграш"),

    ("lab4-parametrize", "full", {"game.py": GAME, "tests/test_game.py": """
        import pytest
        from game import Game
        @pytest.fixture
        def game():
            return Game()
        @pytest.mark.parametrize("dx, ok", [(1, True), (-1, False)])
        def test_move(game, dx, ok):
            assert game.move(dx) is ok
        """}, "parametrize на два випадки і фікстура"),
    ("lab4-parametrize", "none", {"game.py": GAME, "tests/test_game.py": """
        import pytest
        from game import Game
        @pytest.mark.parametrize("dx", [1])
        def test_move(dx):
            assert Game().move(dx)
        """}, "один випадок і без фікстури"),

    ("fixture-level-tests", "full", {"game.py": GAME, "tests/levels/small.txt": "@.E\n", "tests/test_levels.py": """
        from game import Game
        def test_play_to_exit():
            text = open("tests/levels/small.txt").read()
            game = Game()
            for step in text[:2]:
                game.move(1)
            assert game.won
        """}, "рівень із tests/levels, ходи в циклі, перевірка виграшу"),
    ("fixture-level-tests", "part", {"game.py": GAME, "tests/levels/small.txt": "@.E\n", "tests/test_levels.py": """
        from game import Game
        def test_level_loads():
            assert open("tests/levels/small.txt").read().startswith("@")
            assert Game().x == 0
        """}, "рівень вантажиться, але ходів нема"),

    ("lab4-package", "full", {"game/__init__.py": "", "game/engine.py": GAME, "game/levels.py": "LEVELS = []\n",
                              "game/view.py": "from .engine import Game\n", "main.py": "from game.view import Game\n"},
     "тека з __init__.py, три модулі, відносний імпорт"),
    ("lab4-package", "none", {"tests/__init__.py": "", "engine.py": GAME, "view.py": "from engine import Game\n"},
     "пакет лише тестів, модулі в корені"),

    ("lab4-type-hints", "full", {"g.py": """
        def move(x: int, dx: int) -> int:
            return x + dx
        def wall(x: int) -> bool:
            return x < 0
        class Game:
            def step(self, dx: int) -> None:
                pass
        """}, "публічні сигнатури з анотаціями"),
    ("lab4-type-hints", "none", {"g.py": """
        def move(x: int, dx) -> int:
            return x + dx
        def wall(x):
            return x < 0
        def show(x):
            print(x)
        """}, "анотовано одну з трьох"),

    ("typing-mypy", "full", {"g.py": """
        class Player:
            hp: int
            def __init__(self, hp: int) -> None:
                self.hp = hp
                self._items: list[str] = []
            def _heal(self) -> None:
                self.hp += 1
        def main() -> None:
            Player(3)._heal()
        """}, "усе анотовано, порожній список з типом"),
    ("typing-mypy", "part", {"g.py": """
        class Player:
            def __init__(self, hp: int) -> None:
                self.hp = hp
                self.items = []
        """}, "порожній список без типу — mypy попросить анотацію"),
    ("typing-mypy", "part", {"g.py": """
        class Player:
            def __init__(self, hp: int) -> None:
                self.hp = hp
            def _heal(self):
                self.hp += 1
        """}, "приватний метод без анотацій"),

    ("single-command-run", "full", {"main.py": "def main():\n    pass\n\nif __name__ == '__main__':\n    main()\n", "README.md": "python main.py\n"},
     "main.py з __main__ і README"),
    ("single-command-run", "part", {"main.py": "if __name__ == '__main__':\n    pass\n", "README.md": "# Гра\nЗапускай у PyCharm.\n"},
     "README є, а команди запуску в ньому нема"),
    ("single-command-run", "part", {"main.py": """
        import sys
        sys.path.insert(0, "src")
        def main():
            print(open("levels/1.txt").read())
        if __name__ == "__main__":
            main()
        """, "game/levels/1.txt": "#\n", "README.md": "run\n"}, "sys.path правлено, рівень відкривається не з кореня"),
]


def run(files: dict[str, str], slug: str):
    with tempfile.TemporaryDirectory() as d:
        for name, src in files.items():
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(textwrap.dedent(src).lstrip("\n"), encoding="utf-8")
        return next(f for f in scan(Path(d), only={slug}))


bad = 0
for slug, want, files, why in CASES:
    f = run(files, slug)
    ok = f.state == want
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {slug:24} {want:4} {why}" + ("" if ok else f"  → {f.state} {f.note}"))
covered = {c[0] for c in CASES}
print(f"\n{len(CASES) - bad} з {len(CASES)} · правил: {len(covered)}")
sys.exit(1 if bad else 0)
