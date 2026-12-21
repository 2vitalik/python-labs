"""review.src.html + content.json → review.html, the page as published (shots stay files in img/). python3 -I build_review.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
html = (HERE / "review.src.html").read_text(encoding="utf-8")
data = json.loads((HERE / "content.json").read_text(encoding="utf-8"))

shots = data.get("shots") or []
missing = [s.get("src") for s in shots if not (HERE / s.get("src", "")).is_file()]
data["shots"] = [s for s in shots if s.get("src") not in missing]
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

slot = re.compile(r'(<script type="application/json" id="content">)(.*?)(</script>)', re.S)
assert len(slot.findall(html)) == 1, "one content slot expected"
out = slot.sub(lambda m: m.group(1) + payload + m.group(3), html)
assert out.startswith("<!DOCTYPE html>")

(HERE / "review.html").write_text(out, encoding="utf-8")
print(f"review.html: {len(out)} chars, content {len(payload)} chars, shots {len(data['shots'])}"
      + (f", missing: {', '.join(missing)}" if missing else ""))
