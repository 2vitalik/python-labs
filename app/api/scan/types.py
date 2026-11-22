"""What a rule says about one card: its parts, each with the lines that prove it."""
from collections.abc import Callable
from dataclasses import asdict, dataclass, field

FULL, PART, NONE = "full", "part", "none"
RULES: dict[str, tuple[Callable, str]] = {}  # slug → (rule, how)


@dataclass
class Ref:
    file: str  # from the repo root
    line: int
    end: int  # the same line unless the rule asked for the whole node
    text: str = ""  # the line itself, stripped
    sha: str = ""  # set = a ref to a commit, not to a line: file is "", text says what the commit is


@dataclass
class Part:
    label: str  # what the card asks for, as the student reads it: «for-else», «три тести»
    refs: list[Ref] = field(default_factory=list)  # up to three, the clearest first
    ok: bool | None = None  # None = «has a ref»; False with refs = found, but not enough
    got: str = ""  # «2 з 3» for a part that counts

    def __post_init__(self):
        self.ok = bool(self.refs) if self.ok is None else self.ok
        self.refs = self.refs[:3]


@dataclass
class Finding:
    task: str
    parts: list[Part]
    how: str = "ast"  # ast · git · llm
    note: str = ""

    @property
    def state(self) -> str:
        got = sum(p.ok for p in self.parts)
        return FULL if self.parts and got == len(self.parts) else PART if got else NONE

    def api(self) -> dict:
        return asdict(self) | {"state": self.state}


def rule(slug: str, how: str = "ast"):
    """Register a rule: tree → the card's parts, every part the card names, found or not."""
    def wrap(fn):
        RULES[slug] = (fn, how)
        return fn
    return wrap
