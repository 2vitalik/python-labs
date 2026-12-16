"""review.src.html → review.html, the page as published (images beside it, img/*.png). python3 -I build_review.py"""
import re
from pathlib import Path

HERE = Path(__file__).parent
html = (HERE / "review.src.html").read_text(encoding="utf-8")
shots = re.findall(r'src="(img/[^"]+)"', html)
missing = [s for s in shots if not (HERE / s).exists()]
assert not missing, missing
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, {len(shots)} shots")
