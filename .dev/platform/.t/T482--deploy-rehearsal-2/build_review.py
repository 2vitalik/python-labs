"""review.src.html → review.html: the style of the review series is taken from T475's page. python3 -I build_review.py"""
import re
from pathlib import Path

HERE = Path(__file__).parent
style = re.search(r"<style>.*?</style>", (HERE.parent / "T475--ai-view/review.src.html").read_text(encoding="utf-8"), re.S)[0]
html = (HERE / "review.src.html").read_text(encoding="utf-8").replace("<!--style-->", style)
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, left to fill: {sorted(set(re.findall('@@[A-Z0-9]+@@', html)))}")
