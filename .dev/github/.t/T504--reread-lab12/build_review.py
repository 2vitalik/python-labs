"""review.src.html → review.html. python3 build_review.py

The page has no outside data: the text and the numbers live in the source, taken from report.md.
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
html = (HERE / "review.src.html").read_text(encoding="utf-8")

# the page lives outside the repository: nothing may be loaded from the network or by a relative path
outside = re.findall(r'(?:src|href)="(?!#)[^"]*"|url\([^)]*\)|@import[^;]*', html)
if outside:
    raise SystemExit(f"not self-contained: {outside}")

(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html.encode())} bytes")
