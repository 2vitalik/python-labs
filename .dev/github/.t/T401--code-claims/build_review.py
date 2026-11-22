"""review.src.html → review.html: the pictures of img/ go inside the page as data URIs, wider ones narrowed to WIDTH
by macOS sips, so the page is one file to publish. Run from anywhere: python3 build_review.py"""
import base64
import re
import struct
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
WIDTH = 900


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
page = re.sub(r'src="(img/[^"]+\.png)"', inline, page)
page = re.sub(r'<a class="zoom([^"]*)" href="img/[^"]+"', r'<a class="zoom\1" href="#"', page)  # the click opens the inlined picture
(HERE / "review.html").write_text(page)
print(f"review.html: {len(page) // 1024} KB")
