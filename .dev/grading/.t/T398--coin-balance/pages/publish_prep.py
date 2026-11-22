"""T398: a built page (pages/<name>/page.html — a whole document, for looking at it locally) → the file the Artifact
tool publishes: the same page without its own doctype, <html>, <head> and <body> tags — the publisher wraps it in its
skeleton. python publish_prep.py <name>… [--to <dir>]   → <dir>/<name>.html (default: pages/pub/)"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
to = Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else HERE / "pub"
names = [a for a in args if a != str(to)]
to.mkdir(parents=True, exist_ok=True)
for name in names:
    s = (HERE / name / "page.html").read_text()
    body = re.search(r"<body([^>]*)>", s)
    assert body, name
    attrs = body[1].strip()
    assert not attrs, f"{name}: <body {attrs}> — the publisher's body will not carry these"
    s = re.sub(r"<!doctype html>\s*|<html[^>]*>\s*|</html>\s*|<head>\s*|</head>\s*|<body[^>]*>\s*|</body>\s*", "", s, flags=re.I)
    s = re.sub(r'<meta charset="[^"]*">\s*|<meta name="viewport"[^>]*>\s*|<meta name="color-scheme"[^>]*>\s*', "", s)
    assert s.lstrip().startswith("<title>") or "<title>" in s[:600], name
    if 'claude:viewport-fit-sides' not in s and "max(16px, env(safe-area-inset-left" in s:
        s = s.replace("</title>", '</title>\n<meta name="claude:viewport-fit-sides" content="cover">', 1)
    out = to / f"{name}.html"
    out.write_text(s)
    ext = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"', s)))
    print(f"{name}: {len(s) // 1024} KB → {out} · зовнішнє: {[e[:60] for e in ext]} · gutter: {'max(16px, env(safe-area-inset-left' in s}")
