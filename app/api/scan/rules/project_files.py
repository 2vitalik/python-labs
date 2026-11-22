"""The repo's own files, read as text: .gitignore and junk, README, the list of dependencies, the ruff settings."""
import re
import tomllib

from scan.rules.pyast import third_party
from scan.tree import Tree, ref
from scan.types import Part, Ref, rule

DOUBT = {"ruff-clean": "Вивід ruff check і ruff format --check (чи black --check), який навів студент, — без жодного зауваження."}

JUNK = re.compile(r"(^|/)(\.DS_Store|Thumbs\.db|desktop\.ini|[^/]+\.py[co]|\.env|[^/]+\.log)$")
IMAGE = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)|<img[^>]*\bsrc=[\"']([^\"']+)", re.IGNORECASE)
PICTURE = re.compile(r"\.(png|jpe?g|gif|webp)([?#]|$)|user-attachments|githubusercontent|imgur", re.IGNORECASE)
BADGE = re.compile(r"shields\.io|badge", re.IGNORECASE)
PYTHON = re.compile(r"python[^\n]{0,25}?\b3\.\d{1,2}\b", re.IGNORECASE)  # «Python 3.12», «Python >= 3.10»; «python3 main.py» is a command
INSTALL = re.compile(r"\bpip3?\s+install\b|\bpython3?\s+-m\s+pip\s+install\b|\buv\s+(sync|add|pip\s+install)\b|\bpoetry\s+install\b|\bgit\s+clone\b", re.IGNORECASE)
RUN = re.compile(r"\b(python3?|py)\s+(-m\s+(?!pip\b)[\w.]+|[\w./\\-]+\.py\b)|\buv\s+run\b", re.IGNORECASE)
WORD = re.compile(r"[^\W\d_]{2,}")
ALIAS = {"PIL": "pillow", "cv2": "opencv-python", "yaml": "pyyaml", "sklearn": "scikit-learn", "skimage": "scikit-image", "bs4": "beautifulsoup4",
         "dotenv": "python-dotenv", "dateutil": "python-dateutil", "serial": "pyserial", "telegram": "python-telegram-bot", "attr": "attrs",
         "Crypto": "pycryptodome", "OpenGL": "pyopengl", "win32api": "pywin32", "win32con": "pywin32", "jose": "python-jose", "multipart": "python-multipart"}


def top_level(tree: Tree, name: str) -> list[str]:
    """The file at the repo root, or in its only project folder (a repo holding one folder with the game)."""
    roots = [n for n in tree.names if n.lower() == name.lower()]
    folders = {f.path.split("/")[0] if "/" in f.path else "" for f in tree.files}
    if roots or len(folders) != 1 or "" in folders:
        return roots
    home = folders.pop()
    return [n for n in tree.names if n.lower() == f"{home}/{name}".lower()]


def at(name: str, text: str, pos: int) -> Ref:
    """The line of a text file where pos falls; a missing match points at the file."""
    if pos < 0:
        return Ref(name, 1, 1, name.rsplit("/", 1)[-1])
    line = text.count("\n", 0, pos) + 1
    return Ref(name, line, line, text.splitlines()[line - 1].strip()[:120])


def read(tree: Tree, name: str) -> str:
    """tree.text, and a UTF-16 file (PowerShell's `pip freeze > requirements.txt`) back to its ASCII: pip reads those too."""
    text = tree.text(name)
    return text.replace("\x00", "").lstrip("\ufffd") if "\x00" in text else text


def norm(package: str) -> str:
    return re.sub(r"[-_.]+", "-", package).lower()


def packages(lib: str) -> set[str]:
    """What pip calls the library an import names: PIL → pillow; pygame also covers pygame-ce."""
    return {norm(lib), norm(ALIAS.get(lib, lib))}


@rule("gitignore-clean")
def gitignore(tree: Tree) -> list[Part]:
    junk = [Ref(n, 1, 1, n.rsplit("/", 1)[-1]) for n in tree.names if JUNK.search(n)] + [Ref(d, 1, 1, d + "/") for d in tree.junk]
    return [Part(".gitignore у корені", [at(n, "", -1) for n in top_level(tree, ".gitignore")]),
            Part("без сміття в репо", junk, ok=not junk, got=f"{len(junk)} шт." if junk else "")]


def prose(text: str) -> list[tuple[int, str]]:
    """(position, line) of the plain text: no code blocks, headings, tables, pictures."""
    fence, pos, out = False, 0, []
    for line in text.splitlines(keepends=True):
        s = line.strip()
        if s.startswith(("```", "~~~")):
            fence = not fence
        elif s and not fence and not s.startswith(("#", "|", "<", "![", "[![")):
            out.append((pos, re.sub(r"\]\([^)]*\)|`[^`]*`", "", s)))
        pos += len(line)
    return out


@rule("project-readme")
def readme(tree: Tree) -> list[Part]:
    name = next((n for r in ("README.md", "README.rst", "README.txt", "README") for n in top_level(tree, r)), "")
    text, libs = read(tree, name) if name else "", third_party(tree)
    plain = prose(text)
    words = sum(len(WORD.findall(s)) for _, s in plain)
    shots = [m for m in IMAGE.finditer(text) if PICTURE.search(m[1] or m[2]) and not BADGE.search(m[1] or m[2])]
    version = PYTHON.search(text)
    unnamed = [lib for lib in libs if not any(re.search(rf"\b{re.escape(p)}\b", text, re.IGNORECASE) for p in packages(lib) | {lib})]
    install, run = INSTALL.search(text), RUN.search(text)
    return [Part("README у корені", [at(name, text, -1)] if name else []),
            Part("що за гра — кілька речень", [at(name, text, plain[0][0])] if plain else [], ok=words >= 25, got="" if words >= 25 else f"{words} слів"),
            Part("скриншот", [at(name, text, m.start()) for m in shots]),
            Part("версія Python і бібліотеки", [at(name, text, version.start())] if version else [], ok=bool(version) and not unnamed,
                 got="" if version and not unnamed else "нема версії Python" if not version else "не названо: " + ", ".join(unnamed)),
            Part("команди встановлення й запуску", [at(name, text, m.start()) for m in (install, run) if m], ok=bool(run and (install or not libs)),
                 got="" if run and (install or not libs) else "нема команди запуску" if not run else "нема pip install")]


def declared(tree: Tree, files: list[str]) -> dict[str, Ref]:
    """Package name → its line, from requirements.txt or pyproject.toml (project, optional, poetry, dependency groups)."""
    out = {}
    for n in files:
        text = read(tree, n)
        if n.endswith(".toml"):
            try:
                data = tomllib.loads(text)
            except tomllib.TOMLDecodeError:
                continue
            project = data.get("project", {})
            reqs = [*project.get("dependencies", []), *(r for v in project.get("optional-dependencies", {}).values() for r in v),
                    *data.get("tool", {}).get("poetry", {}).get("dependencies", {}), *(r for v in data.get("dependency-groups", {}).values() for r in v)]
        else:
            reqs = [line.split("#")[0].strip() for line in text.splitlines()]
        for r in (r for r in reqs if isinstance(r, str) and r and not r.startswith("-")):
            package = re.split(r"[\s<>=!~;\[@(]", r, maxsplit=1)[0]
            if package and package.lower() != "python":
                out.setdefault(norm(package), at(n, text, text.find(package)))
    return out


@rule("requirements-pyproject")
def requirements(tree: Tree) -> list[Part]:
    libs, files = third_party(tree), top_level(tree, "requirements.txt") + top_level(tree, "pyproject.toml")
    have = declared(tree, files)
    found = {lib: next((r for d, r in have.items() if any(d == p or d.startswith(p + "-") for p in packages(lib))), None) for lib in libs}
    missing = [lib for lib, r in found.items() if not r]
    return [Part("сторонні бібліотеки в грі", [ref(f, n) for f, n in libs.values()], got="" if libs else "гра без сторонніх бібліотек — картка не для неї"),
            Part("requirements.txt чи pyproject.toml", list(have.values()) or [at(n, "", -1) for n in files], ok=bool(have), got="" if have or not files else "файл порожній"),
            Part("кожна бібліотека в списку", [r for r in found.values() if r], ok=bool(libs and have) and not missing,
                 got="бракує: " + ", ".join(missing) if have and missing else "")]


@rule("ruff-clean")
def ruff_clean(tree: Tree) -> list[Part]:
    """The site does not run ruff: it sees the settings, the clean output is the student's line (DOUBT)."""
    found = []
    for n in top_level(tree, "pyproject.toml"):
        text = read(tree, n)
        if m := re.search(r"^\[tool\.ruff\b", text, re.MULTILINE):
            found.append(at(n, text, m.start()))
    return [Part("налаштування [tool.ruff] у pyproject.toml", found)]
