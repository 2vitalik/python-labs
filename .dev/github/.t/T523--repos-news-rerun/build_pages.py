"""page.src.html + content.review.json → review.html (one file, no pictures, no saved choices).
python3 -I build_pages.py   # refuses a page with a real nick or a commit hash in it"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAP = HERE.parents[2] / ".drafts/T523/map.json"


def fill(html, pattern, value):
    out, n = re.subn(pattern, lambda m: m[1] + value + m[2], html, flags=re.S)
    assert n == 1, f"one slot expected for {pattern}, found {n}"
    return out


def cells(table):
    return sum(c is not None for row in table["rows"] for c in row["c"])


def numbers(data):
    who = data["summary"]["who"]["rows"]
    code = data["code"]
    assert cells(code["main"]) + cells(code["x5"]) == cells(code["says"]) == 24
    assert sum(int(v["n"]) for v in who[0]["v"].values()) == int(who[0]["sum"]) == 24
    assert all(len(r["v"]) == int(r["sum"]) for r in who[1:])
    judged = {r[0]: r for r in data["model"]["stale"]["rows"]}
    for r in data["model"]["moves"]["rows"]:
        if r["id"] in judged:
            assert [str(sum(r["now"])), str(sum(r["was"]))] == judged[r["id"]][2:4], r["id"]


def private(html):
    nicks = [v["nick"] for v in json.loads(MAP.read_text(encoding="utf-8")).values()] if MAP.is_file() else []
    parts = {p for n in nicks for p in [n, *n.split(".")]}
    assert not [p for p in parts if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", html, re.I)], "a nick on the page"
    assert not re.search(r"(?<![\w#])[0-9a-f]{7,40}(?!\w)", html), "a commit hash on the page"


def build(name):
    data = json.loads((HERE / f"content.{name}.json").read_text(encoding="utf-8"))
    meta = data["meta"]
    assert meta.get("storage"), f"{name}: decisions need meta.storage"
    numbers(data)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta["pageTitle"]))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta["search"]))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    private(html)
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
    print(f"{name}.html: {len(html)} chars, content {len(payload)}, search {len(meta['search'])}")


build("review")
