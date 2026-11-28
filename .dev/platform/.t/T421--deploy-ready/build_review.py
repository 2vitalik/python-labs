"""review.src.html → review.html: commands come byte-for-byte from report.md ({{c:B}} — fenced block B, {{c:B:L}} — its line L),
pictures of img/ go inside as data URIs (wider ones narrowed to WIDTH by sips). Then checks that every block, every line
and every `inline` span of report.md is in the page verbatim. Run from anywhere: python3 build_review.py"""
import base64
import html
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
WIDTH = 900

report = (HERE / "report.md").read_text()
blocks = re.findall(r"^```\n(.*?)\n```$", report, re.S | re.M)


def code(m: re.Match) -> str:
    text = blocks[int(m[1])]
    if m[2] is not None:
        text = text.split("\n")[int(m[2])]
    return html.escape(text, quote=False)


def png(path: Path) -> bytes:
    data = path.read_bytes()
    if struct.unpack(">I", data[16:20])[0] <= WIDTH:  # the IHDR width
        return data
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        subprocess.run(["sips", "--resampleWidth", str(WIDTH), str(path), "--out", str(out)], check=True, capture_output=True)
        return out.read_bytes()


def inline(m: re.Match) -> str:
    return f'src="data:image/png;base64,{base64.b64encode(png(HERE / m[1])).decode()}"'


page = (HERE / "review.src.html").read_text()
page = re.sub(r"\{\{c:(\d+)(?::(\d+))?\}\}", code, page)
page = re.sub(r'src="(img/[^"]+\.png)"', inline, page)
page = re.sub(r'<a class="zoom([^"]*)" href="img/[^"]+"', r'<a class="zoom\1" href="#"', page)
(HERE / "review.html").write_text(page)
print(f"review.html: {len(page) // 1024} KB")

# check: multi-line blocks are split into one-command blocks, so a block counts as present when each line is a <pre> of its own
pres = {html.unescape(p) for p in re.findall(r"<pre[^>]*>(.*?)</pre>", page, re.S)}
text = html.unescape(page)
missing = [b for b in blocks if b not in pres and not all(line in pres for line in b.split("\n"))]
spans = set(re.findall(r"`([^`\n]+)`", report.replace("```", "")))
lost = [s for s in spans if s not in text]
print(f"code blocks: {len(blocks) - len(missing)}/{len(blocks)} verbatim · inline spans: {len(spans) - len(lost)}/{len(spans)}")
for x in missing + lost:
    print("  MISSING:", repr(x))
sys.exit(1 if missing or lost else 0)
