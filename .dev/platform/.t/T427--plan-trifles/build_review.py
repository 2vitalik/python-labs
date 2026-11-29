"""head.src.html + body.src.html + tail.src.html → review.html with the text to paste from score.proposed.md; then checks
that every image it names is in img/ and no placeholder is left. Run from anywhere: python3 build_review.py"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
read = lambda name: (HERE / name).read_text()  # noqa: E731
body = read("body.src.html").replace("@@SCORE@@", html.escape(read("score.proposed.md").strip()))
page = read("head.src.html") + body + read("tail.src.html")
(HERE / "review.html").write_text(page)
imgs = re.findall(r'src="(img/[^"]+)"', page)
lost = [i for i in imgs if not (HERE / i).exists()] + re.findall(r"@@\w+@@", page)
print(f"review.html: {len(page) // 1024} KB · images {len(imgs)} · " + ("ok" if not lost else f"MISSING {lost}"))
sys.exit(1 if lost else 0)
