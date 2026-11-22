"""Every rule over one tree."""
from pathlib import Path

import scan.rules  # noqa: F401 — the modules register their rules on import
from scan.tree import load
from scan.types import PART, RULES, Finding


def scan(root: Path, git: dict | None = None, only: set[str] | None = None) -> list[Finding]:
    tree, out = load(root, git), []
    for slug, (fn, how) in RULES.items():
        if only and slug not in only or how == "git" and not tree.git:
            continue
        try:
            found = Finding(slug, fn(tree), how)
        except Exception as e:  # one broken rule must not cost the student the whole scan
            found = Finding(slug, [], how, f"rule failed: {e!r}")
        if found.state == PART:
            found.note = "бракує: " + ", ".join(p.label + (f" ({p.got})" if p.got else "") for p in found.parts if not p.ok)
        out.append(found)
    return out
