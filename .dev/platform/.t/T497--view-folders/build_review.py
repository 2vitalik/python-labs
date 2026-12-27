"""review.src.html → review.html, images beside it (img/*.png): a missing shot drops out with its figure. python3 -I build_review.py"""
import re
import struct
from pathlib import Path

HERE = Path(__file__).parent
html = (HERE / "review.src.html").read_text(encoding="utf-8")
kept, gone = [], []


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else None


def figure(m):
    block = m.group(0)
    src = re.search(r'<img src="(img/[^"]+)"', block).group(1)
    path = HERE / src
    if not path.exists():
        gone.append(src)
        return ""
    kept.append(src)
    size = png_size(path)
    return block.replace(f'<img src="{src}"', f'<img src="{src}" width="{size[0]}" height="{size[1]}"', 1) if size else block


html = re.sub(r'<figure class="shot[^"]*">.*?</figure>\n?', figure, html, flags=re.S)
if kept:
    html = re.sub(r'<p class="note" id="noshots">.*?</p>\n?', "", html)
count = f" Готові {len(kept)} з {len(kept) + len(gone)}; решту QA ще робить." if gone and kept else ""
html = html.replace("<!--shots-count-->", count)
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, shots in: {len(kept)}, missing: {len(gone)}")
for s in kept:
    print("  +", s)
for s in gone:
    print("  -", s)
