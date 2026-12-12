"""Merge data/repos/.seen/<nick> (… conflicted copy …).json back into <nick>.json, dropping the foreign commits
stamped by the 2026-12-12 10:16 run. Dry run by default; --apply writes the merged files and removes the copies.

  python3 -I fix_seen.py <python-labs root> [--apply]
"""
import json
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1])
apply = "--apply" in sys.argv
seen = root / "data/repos/.seen"
BAD_STAMP = "2026-12-12T08:16:58"
foreign = set(subprocess.run(["git", "rev-list", "9c70dff0"], cwd=root, capture_output=True, text=True, check=True).stdout.split())

total_dropped = total_added = 0
for copy in sorted(seen.glob("* (*conflicted copy*).json")):
    live = seen / (copy.name.split(" (")[0] + ".json")
    old = json.loads(live.read_text(encoding="utf-8")) if live.exists() else {}
    new = json.loads(copy.read_text(encoding="utf-8"))
    # foreign = a sha of the sudoku repo first seen in the bad run; the owner's own commits carry earlier stamps too
    owner = any(sha in foreign and not at.startswith(BAD_STAMP) for sha, at in new.items())
    merged = dict(old)
    dropped = 0
    for sha, at in new.items():
        if sha in foreign and at.startswith(BAD_STAMP) and not owner:
            dropped += 1
            continue
        merged.setdefault(sha, at)
    added = len(merged) - len(old)
    total_dropped += dropped
    total_added += added
    print(f"{live.stem[:3]}…  live {len(old):4}  copy {len(new):4}  +{added:3} real  -{dropped:2} foreign{'  (owner)' if owner else ''}")
    if apply:
        live.write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
        copy.unlink()
print(f"copies: {len(list(seen.glob('* (*conflicted copy*).json'))) if not apply else 0} left · real entries added {total_added} · foreign dropped {total_dropped} · {'APPLIED' if apply else 'dry run'}")
