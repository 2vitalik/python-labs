"""review.src.html → review.html, then checks the page against report.md: the four commands block verbatim, the deadline
gates of the table, the dates, every smoke count and every image the page names is in img/. Fails on anything missing.
Run from anywhere: python3 build_review.py"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
report = (HERE / "report.md").read_text()
page = (HERE / "review.src.html").read_text()
(HERE / "review.html").write_text(page)
print(f"review.html: {len(page) // 1024} KB")

text = re.sub(r"[ \t\n]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script|title)[^>]*>.*?</\1>", " ", page, flags=re.S))))
block = re.search(r"^```\n(.*?)\n```$", report, re.S | re.M)[1]
pres = [html.unescape(p) for p in re.findall(r"<pre[^>]*>(.*?)</pre>", page, re.S)]
gates = re.findall(r"\| (\d+) ☘️ \| (\d+) ☘️ \|", report)
smokes = re.findall(r"(\d+ / \d+)", report)
dates = ["13.11", "30.11", "08.12", "01.12"]
imgs = re.findall(r'src="(img/[^"]+)"', page)
lost = {
    "commands": [] if block in pres else [block],
    "gates": [g for pair in gates for g in pair if f"{g} ☘️" not in text and f"{g} /" not in text and f"/ {g}" not in text],
    "smokes": [s for s in smokes if s not in text],
    "dates": [d for d in dates if d not in text],
    "images": [i for i in imgs if not (HERE / i).exists()],
}
print(" · ".join(f"{k}: {'ok' if not v else len(v)}" for k, v in lost.items()), f"· images {len(imgs)}")
for kind, xs in lost.items():
    for x in xs:
        print(f"  MISSING {kind}:", repr(x)[:120])
sys.exit(1 if any(lost.values()) else 0)
