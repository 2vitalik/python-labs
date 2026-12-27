"""page.src.html + content.review.json → review.html (one file, no pictures, no requests).
python3 -I .dev/.t/T507--server-sync/build_pages.py
The rehearsal lives in one place: content.review.json → rehearsal.state = pending | green | red; an empty title / text means
the words of that state from rehearsalWords, `at` (optional) — the time shown at its step."""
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
    assert not re.search(r"\{\{\w+\}\}", text), f"{name}: a slot of the report left unfilled"
    assert not re.search(r"[\w.+-]+@[\w-]+\.\w+", text), f"{name}: an address on the page"
    return json.loads(text)


def check(data):
    state = data["rehearsal"]["state"]
    assert state in data["rehearsalWords"], f"rehearsal.state: {state!r}, one of {list(data['rehearsalWords'])} expected"
    rows = data["where"]["rows"]
    assert data["summary"]["data"]["n"] == f"{len(rows)} із {len(rows)}", "the tile and the table disagree"
    now = data["where"]["now"]
    for title, v in now["rows"]:
        assert sum(v) == now["total"], f"{title}: {sum(v)}, not {now['total']}"
    fresh = data["push"]["fresh"]
    assert [sum(fresh["was"]), sum(fresh["will"])] == fresh["total"], "the sums of the fresh flag"


def build(name):
    data = content(name)
    check(data)
    meta = data["meta"]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta["pageTitle"]))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta["search"]))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
    print(f"{name}.html: {len(html)} chars, content {len(payload)}, rehearsal {data['rehearsal']['state']}")


build("review")
