"""R3's rules on samples — for every rule a «yes» and a trap «no». No database: cd app/api && python3 tests/scan_rest.py"""
import sys
import tempfile
from pathlib import Path
from textwrap import dedent

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scan.rules import DOUBT, LLM, MANUAL
from scan.run import scan
from scan.types import RULES

CARDS = ["lab5-deploy", "lab5-level-api", "lab5-player-profile", "lab5-routers-tests", "lab5-database", "lab5-jinja-page", "lab5-score-server", "profile-stats", "abc-protocol", "argparse-cli", "dataclass-entities", "docstrings", "enum-states", "input-robust", "json-files", "logging-debug", "match-case-commands", "named-constants", "pathlib-paths", "random-seed", "ruff-clean", "std-collections", "main-guard", "requirements-pyproject", "cross-platform-run", "exe-build", "commit-history", "feature-branch", "gitignore-clean", "project-readme", "version-tags", "property-tests", "dual-frontends", "game-loop", "interaction-table", "state-as-data"]
failed, done = [], set()


def check(slug: str, want: str, files: dict[str, str | bytes], git: dict | None = None):
    with tempfile.TemporaryDirectory() as d:
        for name, src in files.items():
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(src) if isinstance(src, bytes) else p.write_text(dedent(src).lstrip("\n"))
        found = scan(Path(d), git=git, only={slug})
        got = found[0] if found else None
        done.add(slug)
        if not got or got.state != want:
            failed.append(f"{slug}: want {want}, got {got and got.state} {got and got.note} {got and [(p.label, p.ok) for p in got.parts]}")


def commits(*rows: str, web: bool = False) -> dict:
    """«2026-10-20 message» rows, newest first, as the log's journal."""
    return {"commits": [{"sha": f"{i:040x}", "at": r[:10] + "T12:00:00+03:00", "msg": r[11:], "web": web} for i, r in enumerate(rows)],
            "tags": [], "merges": 0}


# ── every card in exactly one bucket ─────────────────────────────────────────
for slug in CARDS:
    buckets = (slug in RULES) + (slug in LLM) + (slug in MANUAL)
    if buckets != 1 or slug in DOUBT and slug not in RULES:
        failed.append(f"{slug}: in {buckets} buckets (rule {slug in RULES}, llm {slug in LLM}, manual {slug in MANUAL}, doubt {slug in DOUBT})")

# ── Python features ──────────────────────────────────────────────────────────
ABC = """
from abc import ABC, abstractmethod

class Cell(ABC):
    @abstractmethod
    def on_enter(self, player): ...

class Wall(Cell):
    def on_enter(self, player):
        return False
"""
check("abc-protocol", "full", {"cells.py": ABC + "CELLS = {'#': Wall()}\n"})
check("abc-protocol", "full", {"draw.py": """
    from typing import Protocol
    class Drawable(Protocol):
        def draw(self, screen): ...
    class Player:
        def draw(self, screen):
            screen.blit(self)
    hero = Player()
"""})
check("abc-protocol", "part", {"cells.py": ABC})  # the child is never used
check("abc-protocol", "none", {"cells.py": "from abc import ABC\nclass Cell(ABC):\n    def on_enter(self): pass\nclass Wall(Cell):\n    def on_enter(self): pass\nw = Wall()\n"})

DC = """
from dataclasses import dataclass

@dataclass(frozen=True)
class Pos:
    x: int
    y: int

@dataclass
class Item:
    name: str
    points: int
"""
check("dataclass-entities", "full", {"world.py": DC + "start = Pos(1, 2)\ncoin = Item('coin', 5)\n"})
check("dataclass-entities", "part", {"world.py": DC + "start = Pos(1, 2)\n"})  # Item is never made
check("dataclass-entities", "none", {"world.py": "from collections import namedtuple\nPos = namedtuple('Pos', 'x y')\np = Pos(1, 2)\n"})

check("docstrings", "full", {"game.py": '''
    class Board:
        """The field: a grid of cells, what stands where."""

        def move(self, dx, dy):
            """Moves the player by dx, dy; returns False on a wall."""

    def load(path):
        """Reads a level file and returns the board."""

    def save(board, path):
        """Writes the board to a file, one row a line."""
'''})
check("docstrings", "none", {"game.py": '''
    class Board:
        """Завдання 3"""

    def load(path):
        """Лаба 2, пункт 4"""

    def save(board, path):
        pass
'''})

check("enum-states", "full", {"state.py": """
    from enum import Enum
    class State(Enum):
        MENU = "menu"
        PLAY = "play"
    def tick(state):
        if state is State.PLAY:
            return State.MENU
"""})
check("enum-states", "part", {"state.py": """
    from enum import Enum
    class State(Enum):
        MENU = "menu"
        PLAY = "play"
    def tick(state):
        if state is State.PLAY or state == "menu":
            return State.MENU
"""})  # «menu» still stands next to State.MENU
check("enum-states", "none", {"state.py": "MENU, PLAY = 0, 1\nstate = MENU\n"})

check("match-case-commands", "full", {"keys.py": """
    def command(key):
        match key:
            case "w" | "up":
                return (0, -1)
            case "q":
                return None
            case _:
                return (0, 0)
"""})
check("match-case-commands", "part", {"keys.py": "def command(key):\n    match key:\n        case 'w':\n            return 1\n"})
check("match-case-commands", "none", {"keys.py": "def command(key):\n    if key == 'w':\n        return 1\n    elif key == 's':\n        return 2\n"})

check("std-collections", "full", {"bfs.py": """
    from collections import deque
    def reach(start, near):
        queue, seen = deque([start]), {start}
        while queue:
            cell = queue.popleft()
            for n in near(cell):
                if n not in seen:
                    seen.add(n)
                    queue.append(n)
        return seen
"""})
check("std-collections", "part", {"q.py": "from collections import deque\nstack = deque()\nstack.append(1)\nstack.pop()\n"})  # a deque used as a list
check("std-collections", "none", {"t.py": "from collections.abc import Iterable\ndef f(x: Iterable): return list(x)\n"})

ARGS = """
import argparse
def main():
    parser = argparse.ArgumentParser(description="Maze")
    parser.add_argument("--level", type=int, default=1, help="рівень, з якого почати")
    parser.add_argument("--seed", type=int, help="зерно генератора")
    return parser.parse_args()
"""
check("argparse-cli", "full", {"main.py": ARGS})
check("argparse-cli", "full", {"main.py": """
    import sys
    if "--help" in sys.argv:
        print("--level N  рівень\\n--seed N  зерно")
    level = int(sys.argv[sys.argv.index("--level") + 1]) if "--level" in sys.argv else 1
    seed = sys.argv.count("--seed")
"""})
check("argparse-cli", "part", {"main.py": "import argparse\np = argparse.ArgumentParser()\np.add_argument('--level')\nargs = p.parse_args()\n"})
check("argparse-cli", "none", {"main.py": "import sys\nlevel = sys.argv[1] if len(sys.argv) > 1 else '1'\n"})

check("json-files", "full", {"records.py": """
    import json
    def load(path):
        try:
            with open(path) as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    def save(path, rows):
        with open(path, "w") as f:
            json.dump(rows, f)
"""})
check("json-files", "part", {"client.py": """
    import json, urllib.request
    def scores(url):
        with urllib.request.urlopen(url) as r:
            return json.loads(r.read())
    def save(path, rows):
        with open(path, "w") as f:
            json.dump(rows, f)
"""})  # JSON from the network is not a file the game reads

check("logging-debug", "full", {"log.py": """
    import logging
    logging.basicConfig(filename="game.log", level=logging.DEBUG)
    def move(x):
        logging.debug("move %s", x)
        logging.info("level started")
"""})
check("logging-debug", "none", {"log.py": "def move(x):\n    print('DEBUG move', x)\n"})

check("pathlib-paths", "full", {"levels.py": """
    from pathlib import Path
    BASE = Path(__file__).parent
    LEVELS = BASE / "levels"
    RESULTS = BASE / "results.txt"
    def load(n):
        with open(LEVELS / f"{n}.txt") as f:
            return f.read()
    def record(line):
        with RESULTS.open("a") as f:
            f.write(line)
"""})  # RESULTS.open("a"): "a" is a mode, not a path
check("pathlib-paths", "part", {"levels.py": """
    from pathlib import Path
    LEVELS = Path(__file__).parent / "levels"
    def record(line):
        with open("records.txt", "a") as f:
            f.write(line)
"""})
check("pathlib-paths", "none", {"levels.py": "def load():\n    return open('levels/1.txt').read()\n"})

RNG = {"engine.py": """
    class Game:
        def __init__(self, rng):
            self.rng = rng
        def spawn(self):
            return self.rng.randint(0, 9)
""", "main.py": """
    import random
    from engine import Game
    def main(seed):
        rng = random.Random(seed)
        return Game(rng)
""", "tests/test_engine.py": """
    import random
    from engine import Game
    def test_same_seed():
        assert Game(random.Random(42)).spawn() == Game(random.Random(42)).spawn()
"""}
check("random-seed", "full", RNG)
check("random-seed", "part", RNG | {"main.py": "import random\nfrom engine import Game\ndef main(seed):\n    rng = random.Random(seed)\n    random.shuffle([1, 2])\n    return Game(rng)\n"})
check("random-seed", "none", {"game.py": "import random\ndef spawn():\n    return random.randint(0, 9)\n"})

check("input-robust", "full", {"main.py": """
    def ask_level():
        answer = input("рівень: ")
        try:
            return int(answer)
        except ValueError:
            return 1
    def main():
        try:
            while True:
                ask_level()
        except KeyboardInterrupt:
            print("бувай")
"""})
check("input-robust", "none", {"main.py": "def main():\n    level = int(input('рівень: '))\n    while True:\n        pass\n"})

CONSTS = """
WIDTH = 20
HEIGHT = 10
WALL = "#"
SPEED = 0.2

def draw(field):
    for y in range(HEIGHT):
        print("".join(WALL if c == WALL else " " for c in field[y][:WIDTH]))
    return SPEED
"""
check("named-constants", "full", {"game.py": CONSTS})
check("named-constants", "part", {"game.py": CONSTS + "\ndef blocked(cell):\n    return cell == '#'\n"})  # «#» bare in logic
check("named-constants", "none", {"game.py": "def draw():\n    for y in range(10):\n        print('#' * 20)\n"})

# ── packaging and the repo's files ───────────────────────────────────────────
check("main-guard", "full", {"main.py": "def main():\n    pass\n\nif __name__ == '__main__':\n    main()\n",
                             "tiles.py": "class Tile:\n    KINDS = {}\n    @classmethod\n    def register(cls, k):\n        cls.KINDS[k] = cls\nTile.register('#')\n"})
check("main-guard", "part", {"main.py": "def main():\n    pass\n\nif __name__ == '__main__':\n    main()\n", "old.py": "from main import main\nmain()\n"})
check("main-guard", "none", {"main.py": "def main():\n    pass\n\nmain()\n"})

check("requirements-pyproject", "full", {"main.py": "import pygame\nfrom PIL import Image\n", "requirements.txt": "pygame-ce>=2.5  # window\nPillow\n"})
check("requirements-pyproject", "full", {"main.py": "import arcade\n", "pyproject.toml": '[project]\nname = "g"\ndependencies = ["arcade>=3"]\n'})
check("requirements-pyproject", "part", {"main.py": "import pygame\nimport numpy\n", "requirements.txt": "pygame\n"})  # numpy is not listed
check("requirements-pyproject", "part", {"main.py": "import pygame\n", "requirements.txt": "\n"})  # an empty file does not count
check("requirements-pyproject", "full", {"main.py": "import pygame\n", "requirements.txt": "pygame==2.6\r\n".encode("utf-16")})  # PowerShell's UTF-16
check("requirements-pyproject", "none", {"main.py": "import random\nimport helpers\n", "helpers.py": "", "requirements.txt": "\n"})  # no third-party library: not this card

check("cross-platform-run", "full", {"keys.py": """
    try:
        import msvcrt
    except ImportError:
        import termios, tty
"""})
check("cross-platform-run", "part", {"keys.py": "import msvcrt\ndef key():\n    return msvcrt.getwch()\n"})
check("cross-platform-run", "none", {"game.py": "import pygame\n"})

check("gitignore-clean", "full", {".gitignore": "__pycache__/\n", "main.py": ""})
check("gitignore-clean", "part", {".gitignore": "__pycache__/\n", "main.py": "", ".DS_Store": ""})
check("gitignore-clean", "part", {".gitignore": "__pycache__/\n", "main.py": "", "game/__pycache__/main.cpython-312.pyc": "", ".vscode/launch.json": "{}"})
check("gitignore-clean", "part", {"main.py": ""})

README = """
# Maze [![ci](https://img.shields.io/badge/ci-ok-green.svg)](x)

Лабіринт у консолі: збирай ключі, відчиняй двері й тікай від привидів, поки не скінчився час.
Рівні лежать у текстових файлах, тож свій лабіринт можна намалювати в будь-якому редакторі.

![гра](docs/screenshot.png)

Потрібен Python 3.12 і бібліотека pygame.

```
pip install -r requirements.txt
python main.py
```
"""
check("project-readme", "full", {"README.md": README, "docs/screenshot.png": "", "main.py": "import pygame\n"})
check("project-readme", "full", {"maze/README.md": README, "maze/main.py": ""})  # the repo holds one project folder
check("project-readme", "part", {"README.md": README.replace("![гра](docs/screenshot.png)", "").replace("Python 3.12 і бібліотека pygame", "Python"),
                                 "main.py": "import pygame\n"})  # no picture, no version: a badge is not a screenshot
check("project-readme", "part", {"README.md": README.replace(" і бібліотека pygame", ""), "main.py": "import pygame\nimport numpy\n"})  # numpy not named
check("project-readme", "full", {"README.md": README.replace("pip install -r requirements.txt\n", "").replace(" і бібліотека pygame", ""), "main.py": ""})  # no library: nothing to install
check("project-readme", "part", {"README.md": README.replace("pip install -r requirements.txt\n", ""), "main.py": "import pygame\n"})  # pygame, but no pip install
check("project-readme", "none", {"main.py": "", "assets/player.png": ""})

check("ruff-clean", "full", {"pyproject.toml": '[project]\nname = "g"\n\n[tool.ruff]\nline-length = 120\n', "main.py": ""})
check("ruff-clean", "none", {"pyproject.toml": '[project]\nname = "g"\n', "ruff.txt": "[tool.ruff]", "main.py": ""})

check("property-tests", "full", {"tests/test_gen.py": """
    from hypothesis import given, strategies as st
    from gen import make, solve
    @given(st.integers(0, 10_000))
    def test_solvable_and_unique(seed):
        field = make(seed)
        assert solve(field) is not None
        assert len(list(solve(field))) == 1
"""})
check("property-tests", "none", {"tests/test_gen.py": "from gen import make\ndef test_make():\n    for seed in range(10):\n        assert make(seed)\n"})

# ── git ──────────────────────────────────────────────────────────────────────
GOOD = commits("2026-10-24 вороги ходять до гравця", "2026-10-22 рівень з файлу", "2026-10-22 рахунок і виграш",
               "2026-10-20 рух гравця стрілками", "2026-10-20 поле і вивід", "2026-10-19 initial commit")
check("commit-history", "full", {"main.py": ""}, GOOD)
check("commit-history", "none", {"main.py": ""}, commits(*[f"2026-10-2{i} Add files via upload" for i in range(6)]))
check("commit-history", "none", {"main.py": ""}, commits(*[f"2026-10-2{i} рух гравця, крок {i}" for i in range(6)], web=True))  # typed on GitHub's site
check("commit-history", "part", {"main.py": ""}, commits("2026-10-24 update", *[r["at"][:10] + " " + r["msg"] for r in GOOD["commits"]]))
check("commit-history", "part", {"main.py": ""}, commits("2026-10-25 ehhhhh ok", *[r["at"][:10] + " " + r["msg"] for r in GOOD["commits"]]))

check("feature-branch", "full", {"main.py": ""}, commits("2026-11-02 Merge pull request #3 from me/enemies", "2026-11-01 вороги ходять"))
check("feature-branch", "full", {"main.py": ""}, commits("2026-11-02 Merge branch 'enemies'", "2026-11-01 вороги ходять"))
check("feature-branch", "none", {"main.py": ""}, commits("2026-11-02 Merge branch 'main' of https://github.com/me/game", "2026-11-01 вороги"))

TAGGED = commits("2026-11-12 рівні з файлів", "2026-10-26 гра в консолі")
check("version-tags", "full", {"main.py": ""}, TAGGED | {"tags": [{"name": "lab1", "sha": TAGGED["commits"][1]["sha"]}, "v0.2-lab2"]})
check("version-tags", "none", {"main.py": ""}, TAGGED | {"tags": ["v1.0.0"]})

# ── architecture ─────────────────────────────────────────────────────────────
TWO = {"engine.py": "class Game:\n    def step(self, key):\n        pass\n",
       "console_view.py": "class ConsoleView:\n    def show(self, game):\n        print(game)\n",
       "gui.py": "import pygame\nclass PygameView:\n    def show(self, game):\n        pygame.display.flip()\n",
       "main.py": """
           import sys
           from engine import Game
           from console_view import ConsoleView
           from gui import PygameView
           game = Game()
           view = ConsoleView() if "--console" in sys.argv else PygameView()
       """}
check("dual-frontends", "full", TWO)
check("dual-frontends", "part", {k: v for k, v in TWO.items() if k != "main.py"})  # two outputs, nothing switches between them
check("dual-frontends", "none", {"engine.py": "class Game:\n    pass\n"})

LOOP = """
def handle_input(state): ...
def update(state): ...
def render(state): ...

def main(state):
    while state.running:
        handle_input(state)
        update(state)
        render(state)
"""
check("game-loop", "full", {"main.py": LOOP})
check("game-loop", "part", {"main.py": """
    def draw_field(field): ...
    def update_poison(state): ...
    def main(state):
        while True:
            key = input()
            update_poison(state)
            draw_field(state.field)
"""})  # update_poison updates a slice of the state, not the state

TABLE = """
def block(p): return False
def take(p): return True

INTERACTIONS = {("player", "wall"): block, ("player", "coin"): take, ("enemy", "player"): take}

def step(who, target):
    return INTERACTIONS.get((who, target), block)(who)

step("player", "wall")
"""
check("interaction-table", "full", {"rules.py": TABLE})
check("interaction-table", "none", {"dirs.py": """
    DIRECTIONS = {(0, 1): "down", (1, 0): "right", (0, -1): "up"}
    def name(dx, dy):
        return DIRECTIONS[(dx, dy)]
    name(0, 1)
"""})  # (0, 1) is a direction, not two entities

STATE = """
class GameState:
    def to_dict(self):
        return {"pos": self.pos}

    @classmethod
    def from_dict(cls, d):
        s = cls()
        s.pos = d["pos"]
        return s
"""
check("state-as-data", "full", {"state.py": STATE, "save.py": """
    import json
    from state import GameState
    def save(state, f):
        json.dump(state.to_dict(), f)
    def load(f):
        return GameState.from_dict(json.load(f))
"""})
check("state-as-data", "none", {"net.py": """
    class Packet:
        def to_dict(self): return {}
        @classmethod
        def from_dict(cls, d): return cls()
    Packet.from_dict(Packet().to_dict())
"""})  # a packet, not the state of the match

# ── lab 5: one server and its game, then what each card refuses ──────────────
SERVER = {
    "server/db.py": """
        from sqlalchemy import Column, Integer, String, create_engine
        from sqlalchemy.orm import declarative_base, sessionmaker
        Base = declarative_base()
        engine = create_engine("sqlite:///scores.db")
        Session = sessionmaker(engine)
        class Score(Base):
            __tablename__ = "scores"
            id = Column(Integer, primary_key=True)
            name = Column(String)
    """,
    "server/main.py": """
        from fastapi import FastAPI
        from server.routers import scores, levels, pages
        app = FastAPI()
        for r in (scores.router, levels.router, pages.router):
            app.include_router(r)
    """,
    "server/routers/scores.py": """
        from fastapi import APIRouter
        from server.db import Score, Session
        router = APIRouter(prefix="/api")
        @router.post("/scores")
        def add(item: dict):
            with Session() as db:
                db.add(Score(**item))
                db.commit()
        @router.get("/scores")
        def top():
            return []
        @router.get("/players/{name}")
        def player(name: str):
            return {"played": 0}
    """,
    "server/routers/levels.py": """
        from fastapi import APIRouter
        router = APIRouter(prefix="/levels")
        @router.post("")
        def upload(level: dict): ...
        @router.get("")
        def gallery(): ...
        @router.get("/{level_id}")
        def download(level_id: int): ...
    """,
    "server/routers/pages.py": """
        from fastapi import APIRouter, Request
        from fastapi.templating import Jinja2Templates
        router = APIRouter()
        templates = Jinja2Templates(directory="server/templates")
        @router.get("/leaderboard")
        def board(request: Request):
            return templates.TemplateResponse(request, "leaderboard.html", {"rows": []})
        @router.get("/profile/{name}")
        def profile(request: Request, name: str):
            return templates.TemplateResponse(request, "profile.html", {"name": name})
    """,
    "server/templates/leaderboard.html": "{% for r in rows %}<tr><td>{{ r.name }}</td></tr>{% endfor %}",
    "server/templates/profile.html": "{{ name }}",
    "game/client.py": """
        import requests
        URL = "http://127.0.0.1:8000"
        def send(name, score):
            requests.post(f"{URL}/api/scores", json={"name": name, "score": score})
        def level(i):
            return requests.get(f"{URL}/levels/{i}").json()
        def me(name):
            return requests.get(f"{URL}/api/players/{name}").json()
    """,
    "tests/test_api.py": """
        from fastapi.testclient import TestClient
        from server.main import app
        client = TestClient(app)
        def test_scores():
            client.post("/api/scores", json={"name": "a"})
            assert client.get("/api/scores").status_code == 200
    """,
}
for slug in ("lab5-score-server", "lab5-database", "lab5-jinja-page", "lab5-level-api", "lab5-player-profile", "lab5-routers-tests"):
    check(slug, "full", SERVER)
check("lab5-score-server", "part", {k: v for k, v in SERVER.items() if k != "game/client.py"})  # the game never sends its result
check("lab5-database", "none", {"game.py": "import json\nvisited = set()\nvisited.add((0, 0))\njson.dump([], open('s.json', 'w'))\n"})
check("lab5-jinja-page", "part", SERVER | {"server/templates/leaderboard.html": "<table>{{ rows }}</table>"})  # no loop over the results
check("lab5-jinja-page", "none", {"server.py": """
    from fastapi import FastAPI
    from fastapi.responses import HTMLResponse
    app = FastAPI()
    @app.get("/leaderboard", response_class=HTMLResponse)
    def board():
        return f"<table>{''}</table>"
"""})
check("lab5-level-api", "part", {"server.py": "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/levels')\ndef gallery(): ...\n"})
check("lab5-player-profile", "none", {"server.py": "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/players')\ndef players(): ...\n"})
check("lab5-routers-tests", "none", {"server.py": "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/scores')\ndef top(): ...\n",
                                     "tests/test_live.py": "import requests\ndef test_up():\n    assert requests.get('http://localhost:8000/scores').ok\n"})

missing = [s for s in CARDS if s in RULES and s not in done]
if missing:
    failed.append(f"no samples: {missing}")
print("\n".join(failed) or f"ok: {len(done)} rules, every one with a yes and a trap")
sys.exit(bool(failed))
