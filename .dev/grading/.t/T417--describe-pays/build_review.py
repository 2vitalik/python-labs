"""review.src.html → review.html (from T414's): the parts of src/ and the pictures of img/ go inside the page, so it is one file
to publish. `<!--@ src/x.css -->` puts a part in; `<!--diff src/diff/x.diff -->` puts a diff in, escaped, a line each: «+» added,
«-» taken away, «#» the file, the rest context; a picture wider than WIDTH is narrowed by macOS sips.
Run from anywhere: python3 build_review.py"""
import base64
import html
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
WIDTH = 1000


def png(path: Path) -> bytes:
    data = path.read_bytes()
    if struct.unpack(">I", data[16:20])[0] <= WIDTH:  # the IHDR width
        return data
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        subprocess.run(["sips", "--resampleWidth", str(WIDTH), str(path), "--out", str(out)], check=True, capture_output=True)
        return out.read_bytes()


def diff(path: Path) -> str:
    kind = {"+": "add", "-": "del", "#": "file"}
    lines = path.read_text().rstrip("\n").split("\n")
    return '<pre class="diff">' + "".join(
        f'<span class="{kind.get(line[:1], "ctx")}">{html.escape(line[1:] if line[:1] == "#" else line) or " "}</span>' for line in lines) + "</pre>"


def build(name: str):
    src = HERE / f"{name}.src.html"
    if not src.exists():
        return
    page = src.read_text()
    for _ in range(3):  # a part may put in a part
        page = re.sub(r"<!--@ ([\w./-]+) -->", lambda m: (HERE / m[1]).read_text(), page)
    page = re.sub(r"<!--diff ([\w./-]+) -->", lambda m: diff(HERE / m[1]), page)
    page = re.sub(r'src="(img/[^"]+\.png)"', lambda m: f'src="data:image/png;base64,{base64.b64encode(png(HERE / m[1])).decode()}"', page)
    page = page.replace("ʼ", "’")  # the fonts of the page have this apostrophe, not the modifier letter
    (HERE / f"{name}.html").write_text(page)
    print(f"{name}.html: {len(page) // 1024} KB")


for page in sys.argv[1:] or ["review"]:
    build(page)
