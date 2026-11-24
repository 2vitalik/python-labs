"""students.src.html → students.html and review.src.html → review.html: the parts of src/ and the pictures of img/ go inside
the page, so each is one file to publish. `<!--@ src/x.css -->` puts a part in; a picture wider than WIDTH is narrowed by
macOS sips. Run from anywhere: python3 build_review.py [students|review]"""
import base64
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
WIDTH = 1100


def png(path: Path) -> bytes:
    data = path.read_bytes()
    if struct.unpack(">I", data[16:20])[0] <= WIDTH:  # the IHDR width
        return data
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        subprocess.run(["sips", "--resampleWidth", str(WIDTH), str(path), "--out", str(out)], check=True, capture_output=True)
        return out.read_bytes()


def build(name: str):
    src = HERE / f"{name}.src.html"
    if not src.exists():
        return
    page = src.read_text()
    for _ in range(3):  # a part may put in a part
        page = re.sub(r"<!--@ ([\w./-]+) -->", lambda m: (HERE / m[1]).read_text(), page)
    page = re.sub(r'src="(img/[^"]+\.png)"', lambda m: f'src="data:image/png;base64,{base64.b64encode(png(HERE / m[1])).decode()}"', page)
    page = page.replace("ʼ", "’")  # the fonts of the page have this apostrophe, not the modifier letter
    (HERE / f"{name}.html").write_text(page)
    print(f"{name}.html: {len(page) // 1024} KB")


for page in sys.argv[1:] or ["students", "review"]:
    build(page)
