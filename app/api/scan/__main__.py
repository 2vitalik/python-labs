"""python -m scan <repo folder> [slug…] — what the rules see there: a rule's author checks it on real code."""
import sys
from pathlib import Path

from scan.run import scan

MARK = {"full": "✓", "part": "◐", "none": "·"}

for f in scan(Path(sys.argv[1]), only=set(sys.argv[2:]) or None):
    print(MARK[f.state], f.task, f.note)
    for p in f.parts:
        where = "  ".join(f"{r.file}:{r.line}" for r in p.refs)
        print(f"    {'+' if p.ok else '-'} {p.label}: {where}" + (f"  | {p.refs[0].text}" if p.refs else ""))
