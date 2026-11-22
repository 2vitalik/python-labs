"""Lab 5: the game gets a FastAPI server — scores, a database, a Jinja2 page, levels, profiles, routers and API tests."""
import ast
import re

from scan.rules.pyast import FUNCS, SERVER, calls, dotted, imports, modules, qual, text
from scan.tree import Tree, ref
from scan.types import Part, Ref, rule

LLM = {"profile-stats": "Гра сама рахує за весь час щонайменше три показники партій (зіграно, виграно, відсоток, найдовша серія, середній час) і зберігає їх між запусками."}
MANUAL = {"lab5-deploy": "Сайт не бачить, чи сервер відповідає з інтернету: покажи адресу з /docs і де гра бере адресу сервера."}
DOUBT = {"lab5-level-api": "Галерея показує рівні з назвою й автором, а гра відкриває скачаний рівень.",
         "lab5-player-profile": "Сервер рахує по імені гравця зіграно, виграно і найкращий результат."}

VERBS = {"get", "post", "put", "patch", "delete"}
HTTP = ("requests", "httpx", "urllib.request", "aiohttp", "http.client")
SCORES = r"(scores?|results|records|highscores|leaderboard)"


def routes(tree: Tree) -> list[tuple]:
    """(VERB, path with the router's prefix, file, decorator, function) of every FastAPI endpoint."""
    out = []
    for f in tree.files:
        if f.test:
            continue
        names, apps = imports(f), {}
        for a in ast.walk(f.ast):
            if isinstance(a, ast.Assign) and isinstance(a.value, ast.Call) and qual(a.value.func, names) in ("fastapi.FastAPI", "fastapi.APIRouter"):
                prefix = next((text(k.value) for k in a.value.keywords if k.arg == "prefix"), "")
                apps |= {dotted(t): prefix for t in a.targets}
        for fn in (n for n in ast.walk(f.ast) if isinstance(n, FUNCS)):
            for d in fn.decorator_list:
                if isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and d.func.attr in VERBS and dotted(d.func.value) in apps:
                    out.append((d.func.attr.upper(), apps[dotted(d.func.value)] + (text(d.args[0]) if d.args else ""), f, d, fn))
    return out


def find(tree: Tree, verb: str, pattern: str, best: str = "") -> list:
    """Refs of the endpoints whose path matches; those matching `best` (the card's own word) first."""
    hits = [(path.rstrip("/"), ref(f, d)) for v, path, f, d, _ in routes(tree) if v == verb and re.search(pattern, path.rstrip("/"))]
    return [r for path, r in sorted(hits, key=lambda h: (not (best and re.search(best, h[0])), "HTMLResponse" in h[1].text))]


def http(f) -> bool:
    return any(n.startswith(HTTP) for x in ast.walk(f.ast) if isinstance(x, (ast.Import, ast.ImportFrom))
               for n in ([a.name for a in x.names] if isinstance(x, ast.Import) else [x.module or ""]))


def client(tree: Tree, pattern: str, send: bool) -> list:
    """Calls in the game (not the server) that carry a URL like this one — sending a body or not; the HTTP call may sit in a wrapper."""
    talks = {f.path for f in tree.files if not f.test and not modules(f) & SERVER and http(f)}
    out = []
    for f, call, name in calls(tree):
        if f.path not in talks or not call.args or not re.search(pattern, text(call.args[0])):
            continue
        body = len(call.args) > 1 or any(k.arg in ("json", "data", "content", "payload") for k in call.keywords) or name.endswith("post")
        if body == send and not (name.endswith(".get") and send):
            out.append(ref(f, call))
    return out


def pages(tree: Tree) -> list[tuple]:
    """(template name, route path, file, call) of every TemplateResponse."""
    out = []
    for _, path, f, _, fn in routes(tree):
        for c in ast.walk(fn):
            if isinstance(c, ast.Call) and dotted(c.func).endswith("TemplateResponse"):
                name = next((text(a) for a in [*c.args, *(k.value for k in c.keywords if k.arg == "name")] if text(a).endswith((".html", ".jinja", ".j2"))), "")
                out.append((name, path, f, c))
    return out


@rule("lab5-score-server")
def score_server(tree: Tree) -> list[Part]:
    return [Part("POST /scores", find(tree, "POST", rf"/{SCORES}$", "/scores$")), Part("GET /scores", find(tree, "GET", rf"/{SCORES}$", "/scores$")),
            Part("гра надсилає результат", client(tree, rf"/{SCORES}\b", send=True))]


@rule("lab5-database")
def database(tree: Tree) -> list[Part]:
    bases, models, sqlite, engine, adds, commits = set(), [], [], False, [], False
    for f, n in tree.walk(ast.Assign, ast.ClassDef):
        names = imports(f)
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and qual(n.value.func, names).endswith("declarative_base"):
            bases |= {dotted(t) for t in n.targets}
        elif isinstance(n, ast.ClassDef) and {qual(b, names) for b in n.bases} & {"sqlalchemy.orm.DeclarativeBase", "sqlmodel.SQLModel"}:
            bases.add(n.name)
    for f, c in tree.walk(ast.ClassDef):
        table = any(isinstance(a, ast.Assign) and dotted(a.targets[0]) == "__tablename__" for a in c.body) or any(k.arg == "table" for k in c.keywords)
        if table and {dotted(b).split(".")[-1] for b in c.bases} & bases:
            models.append(ref(f, c))
    for f, call, name in calls(tree):
        engine |= name.endswith("create_engine")
        if name.endswith((".add", ".add_all")) and re.search(r"session|db|^s$", name.rsplit(".", 2)[-2], re.IGNORECASE):
            adds.append(ref(f, call))
        commits |= name.endswith(".commit")
    sqlite = [ref(f, c) for f, c in tree.walk(ast.Constant) if isinstance(c.value, str) and c.value.startswith("sqlite:")]
    return [Part("модель SQLAlchemy", models), Part("SQLite: create_engine", sqlite if engine else []),
            Part("запис у базу: add і commit", adds if commits else [])]


@rule("lab5-jinja-page")
def jinja_page(tree: Tree) -> list[Part]:
    setup = [ref(f, c) for f, c, name in calls(tree) if name.endswith(("templating.Jinja2Templates", "jinja2.Environment"))]
    board = [(name, f, c) for name, path, f, c in pages(tree) if re.search(r"leader|score|record|top|rating|рекорд", name + path, re.IGNORECASE)]
    files = [n for n in tree.names if any(name and n.endswith("/" + name) for name, _, _ in board)]
    loops = []
    for n in files:
        body = tree.text(n)
        if m := re.search(r"{%-?\s*for\s", body):
            line = body.count("\n", 0, m.start()) + 1
            loops.append(Ref(n, line, line, body.splitlines()[line - 1].strip()[:120]))
    return [Part("Jinja2Templates", setup), Part("сторінка лідерів: TemplateResponse", [ref(f, c) for _, f, c in board]),
            Part("шаблон з {% for %} по результатах", loops)]


@rule("lab5-level-api")
def level_api(tree: Tree) -> list[Part]:
    gallery = find(tree, "GET", r"/levels$") + [ref(f, c) for name, path, f, c in pages(tree) if re.search(r"level|gallery", name + path, re.IGNORECASE)]
    return [Part("вивантажити: POST /levels", find(tree, "POST", r"/levels$")), Part("скачати: GET /levels/{id}", find(tree, "GET", r"/levels/\{[^}]+\}$")),
            Part("галерея рівнів", gallery), Part("гра скачує рівень", client(tree, r"/levels\b", send=False))]


@rule("lab5-player-profile")
def player_profile(tree: Tree) -> list[Part]:
    page = [ref(f, c) for name, path, f, c in pages(tree) if re.search(r"player|profile", name + path, re.IGNORECASE)]
    return [Part("GET /players/{name}", find(tree, "GET", r"/(players?|profiles?)/\{[^}]+\}")), Part("сторінка профілю", page),
            Part("запит із гри", client(tree, r"/(players?|profiles?)/", send=False))]


@rule("lab5-routers-tests")
def routers_tests(tree: Tree) -> list[Part]:
    mods = {}
    for *_, f, d, _ in routes(tree):
        if any(isinstance(a, ast.Call) and dotted(a.func).split(".")[-1] == "APIRouter" for a in ast.walk(f.ast)):
            mods.setdefault(f.path, ref(f, d))
    tested = any(f.test and "TestClient" in {v.split(".")[-1] for v in imports(f).values()} for f in tree.files)
    hits = {"post": [], "get": []}
    for f, call, name in calls(tree, tests=True):
        verb = name.rsplit(".", 1)[-1]
        if f.test and tested and verb in hits and "." in name and call.args and text(call.args[0]).startswith("/"):
            hits[verb].append(ref(f, call))
    return [Part("APIRouter у двох модулях", list(mods.values()), ok=len(mods) >= 2, got=f"{len(mods)} з 2"),
            Part("тест POST з TestClient", hits["post"]), Part("тест GET з TestClient", hits["get"])]
