"""head.src.html + body.src.html + tail.src.html → review.html, the texts to paste filled in from score.proposed.md and the four
fragments of howto.proposed.md, the audit from audit.src.html; then checks the page against report.md: the commands block
verbatim, every image it names is in img/, no placeholder left. Run from anywhere: python3 build_review.py"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
read = lambda name: (HERE / name).read_text()  # noqa: E731
body = read("body.src.html").replace("@@SCORE@@", html.escape(read("score.proposed.md").strip()))
for i, part in enumerate(re.split(r"^## \d\. .*$", read("howto.proposed.md"), flags=re.M)[1:], 1):
    body = body.replace(f"@@HOWTO{i}@@", html.escape(part.strip()))
audit = HERE / "audit.src.html"
body = body.replace("@@AUDIT@@", audit.read_text() if audit.exists() else '<p class="small">Агент ще працює — розділ доповню.</p>')
page = read("head.src.html") + body + read("tail.src.html")
(HERE / "review.html").write_text(page)
print(f"review.html: {len(page) // 1024} KB")

block = re.search(r"^```\n(.*?)\n```$", read("report.md"), re.S | re.M)[1]
pres = [html.unescape(p) for p in re.findall(r"<pre[^>]*>(.*?)</pre>", page, re.S)]
imgs = re.findall(r'src="(img/[^"]+)"', page)
lost = {"commands": [] if block in pres else [block], "images": [i for i in imgs if not (HERE / i).exists()],
        "placeholders": re.findall(r"@@\w+@@", page)}
print(" · ".join(f"{k}: {'ok' if not v else len(v)}" for k, v in lost.items()), f"· images {len(imgs)}")
for kind, xs in lost.items():
    for x in xs:
        print(f"  MISSING {kind}:", repr(x)[:120])
sys.exit(1 if any(lost.values()) else 0)
