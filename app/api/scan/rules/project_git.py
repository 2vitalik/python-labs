"""The git cards, read from the log: the history of commits, a feature branch merged, a tag on each lab."""
import re

from scan.tree import Tree
from scan.types import Part, Ref, rule

# GitHub's own messages for an edit made on the site, not a commit from the computer
WEB = re.compile(r"^(Add files via upload|(Create|Update|Delete) \S+\.\w+|(Update and )?[Rr]ename \S+ to \S+|Initial commit)$")
VAGUE = re.compile(r"^(update[sd]?|upd|fix(es)?|commit|add(ed)?|init(ial commit)?|first commit|changes|upload|create|new|done|final|main|code|"
                   r"test|smth|wip|\W*|\d+|(lab|лаба|лаб|лр|lb|лб)\W*\d*(\W+(tested|done|final|готово))?)$", re.IGNORECASE)
PR = re.compile(r"^Merge pull request #\d+ from \S+?/(\S+)")
BRANCH = re.compile(r"^Merge (?:remote-tracking )?branch '([^']+)'(?! of )")
SQUASH = re.compile(r"\(#\d+\)$")
LAB_TAG = re.compile(r"(lab|лаба|лр|lb|лб)[-_ ]?\d", re.IGNORECASE)


def commit_ref(c: dict, what: str = "") -> Ref:
    return Ref("", 0, 0, " · ".join(x for x in (c["at"][:10], what, c["msg"]) if x), sha=c["sha"])


def local(c: dict) -> bool:
    """Made on the computer and pushed: neither flagged by the log as made on GitHub's site nor carrying the site's default message.
    A squashed pull request is the site's commit of work done on a branch."""
    return bool(SQUASH.search(c["msg"])) or not (c.get("web") or WEB.match(c["msg"]))


def vague(msg: str) -> bool:
    """One word, a stock word, a lab number, or a stretched one: «ehhhhh ok»."""
    return len(msg.split()) < 2 or bool(VAGUE.match(msg.strip())) or bool(re.search(r"([^\W\d])\1\1", msg))


@rule("commit-history", how="git")
def commit_history(tree: Tree) -> list[Part]:
    mine = [c for c in tree.git.get("commits", []) if local(c) and not c["msg"].startswith("Merge ")]  # newest first
    days = {}
    for c in mine:
        days.setdefault(c["at"][:10], c)
    loose = [c for c in mine[:-1] if vague(c["msg"])]  # the very first commit may say just «initial commit»
    good = [c for c in mine if not vague(c["msg"])]
    return [Part("5 комітів з компʼютера", [commit_ref(c) for c in good or mine], ok=len(mine) >= 5, got=f"{len(mine)} з 5"),
            Part("у три різні дні", [commit_ref(c) for c in days.values()], ok=len(days) >= 3, got=f"{len(days)} з 3"),
            Part("повідомлення, що змінилось", [commit_ref(c) for c in loose or good], ok=bool(mine) and not loose,
                 got=f"{len(loose)} без змісту" if loose else "")]


@rule("feature-branch", how="git")
def feature_branch(tree: Tree) -> list[Part]:
    merged = []
    for c in tree.git.get("commits", []):
        m = PR.match(c["msg"]) or BRANCH.match(c["msg"])
        branch = m[1].rsplit("/", 1)[-1] if m else ""
        if m and branch not in ("main", "master") or SQUASH.search(c["msg"]):
            merged.append(commit_ref(c))
    return [Part("гілку фічі злито в main (merge чи PR)", merged)]


@rule("version-tags", how="git")
def version_tags(tree: Tree) -> list[Part]:
    commits = {c["sha"]: c for c in tree.git.get("commits", [])}
    labs, other = [], {}
    for t in tree.git.get("tags", []):
        name, sha = (t, "") if isinstance(t, str) else (t["name"], t.get("sha", ""))
        r = commit_ref(commits[sha], name) if sha in commits else Ref("", 0, 0, name, sha=sha)
        if LAB_TAG.search(name):
            labs.append(r)
        else:
            other[name] = r
    return [Part("тег labN на коміті здачі", labs or list(other.values()), ok=bool(labs),
                 got="" if labs or not other else "теги без номера лаби: " + ", ".join(other))]
