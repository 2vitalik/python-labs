"""page.src.html + content.review.json → review.html (pictures stay in img/).
python3 -I build_pages.py   # urls.json {"review": …}, if there is one, fills {{review}} in the texts"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
URLS = json.loads((HERE / "urls.json").read_text(encoding="utf-8")) if (HERE / "urls.json").is_file() else {}


def fill(html, pattern, value):
    out, n = re.subn(pattern, lambda m: m[1] + value + m[2], html, flags=re.S)
    assert n == 1, f"one slot expected for {pattern}, found {n}"
    return out


def content(name):
    text = (HERE / f"content.{name}.json").read_text(encoding="utf-8")
    for key, url in URLS.items():
        text = text.replace("{{" + key + "}}", url)
    assert not re.search(r"\{\{\w+\}\}", text), f"{name}: a link without an address in urls.json"
    return json.loads(text)


def build(name):
    data = content(name)
    meta = data["meta"]
    assert meta.get("storage"), f"{name}: decisions need meta.storage"
    for shot in data.get("shots", []):  # none on this page
        assert (HERE / shot["src"]).is_file(), f"no picture {shot['src']}"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta["pageTitle"]))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta["search"]))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
    print(f"{name}.html: {len(html)} chars, content {len(payload)}")


build("review")
