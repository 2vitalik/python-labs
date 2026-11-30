"""style.src.css + review.src.html + tail.src.html → review.html (a fragment: the publisher wraps it). The announcement and the commands
come from report.md verbatim (@@ANNOUNCE@@, @@CMD:<start>@@ — the one inline code of report.md that starts so). Run: python3 build_review.py"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
TITLE = "Після відкриття #429 рев’ю"
read = lambda name: (HERE / name).read_text()  # noqa: E731
report = read("report.md")
codes = re.findall(r"`([^`\n]+)`", report)


def cmd(m: re.Match) -> str:
    hits = [c for c in codes if c.startswith(m[1])]
    if len(hits) != 1:
        sys.exit(f"@@CMD:{m[1]}@@ matches {len(hits)} codes in report.md")
    return html.escape(hits[0], quote=False)


announce = re.search(r"## Оголошення\n\n```\n(.*?)\n```", report, re.S)[1]
body = read("review.src.html").replace("@@ANNOUNCE@@", html.escape(announce, quote=False))
body = re.sub(r"@@CMD:(.+?)@@", cmd, body)
page = (f'<title>{TITLE}</title>\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        f'<meta name="claude:viewport-fit-sides" content="cover">\n<style>\n{read("style.src.css")}</style>\n' + body + read("tail.src.html"))
(HERE / "review.html").write_text(page)
lost = re.findall(r"@@[^@\s]*@@", page) + re.findall(r"""(?:src|href)=["'](?!https://python\.labs\.in\.ua|#)[^"']+""", page)
print(f"review.html: {len(page) // 1024} KB · " + ("ok" if not lost else f"LEFT {lost}"))
sys.exit(1 if lost else 0)
