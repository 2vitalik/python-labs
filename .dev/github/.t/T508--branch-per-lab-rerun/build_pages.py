"""page.src.html + content.review.json → review.html (one file, no pictures, no requests).
python3 -I .dev/github/.t/T508--branch-per-lab-rerun/build_pages.py"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fill(html, pattern, value):
    out, n = re.subn(pattern, lambda m: m[1] + value + m[2], html, flags=re.S)
    assert n == 1, f"one slot expected for {pattern}, found {n}"
    return out


def content(name):
    text = (HERE / f"content.{name}.json").read_text(encoding="utf-8")
    assert not re.search(r"[\w.+-]+@[\w-]+\.\w+", text), f"{name}: an address on the page"
    assert not re.search(r"\b(?=\w*\d)[0-9a-f]{7,40}\b", text), f"{name}: looks like a commit sha"
    return json.loads(text)


def check(data):
    scan, model = data["diff"]["scan"], data["diff"]["model"]
    assert sum(scan["was"]) == sum(scan["now"]), "the scan counts a different number of cards"
    assert sum(model["was"]) == model["of"][0] and sum(model["now"]) == model["of"][1], "the model rows"
    judged = data["diff"]["judged"]
    assert sum(judged["v"]) == judged["total"] and judged["v"][0] == model["of"][1], "the judged claims"
    assert len(data["labs"]) == len(data["due"]["rows"]) == 4, "four labs expected"


def build(name):
    data = content(name)
    check(data)
    meta = data["meta"]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta["pageTitle"]))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta["search"]))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    assert not re.search(r"""(src|href)=["']?(https?:)?//|url\(|@import""", html), "the page asks the network"
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
    print(f"{name}.html: {len(html.encode())} bytes, content {len(payload.encode())}")


build("review")
