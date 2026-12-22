"""page.src.html + content.{done,plan}.json → done.html, plan.html (shots stay files in img/).
python3 -I build_pages.py [--sample]   # --sample: content.sample.*.json → sample.*.html"""
import json
import re
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fill(html, pattern, value):
    out, n = re.subn(pattern, lambda m: m[1] + value + m[2], html, flags=re.S)
    assert n == 1, f"one slot expected for {pattern}, found {n}"
    return out


def drop_missing(data):
    missing = []

    def found(shot):
        ok = bool(shot and shot.get("src")) and (HERE / shot["src"]).is_file()
        if shot and not ok:
            missing.append(shot.get("src") or "(no src)")
        return ok

    data["shots"] = [s for s in data.get("shots") or [] if found(s)]
    for item in (data.get("findings") or {}).get("items") or []:
        if not found(item.get("shot")):
            item.pop("shot", None)
    return missing


def build(src, dst):
    if not src.is_file():
        print(f"{dst.name}: skipped, no {src.name}")
        return
    data = json.loads(src.read_text(encoding="utf-8"))
    meta = data.get("meta") or {}
    if data.get("decisions"):
        assert meta.get("storage"), f"{src.name}: decisions need meta.storage"
    missing = drop_missing(data)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta.get("pageTitle") or meta.get("title") or "Сторінка-звіт"))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta.get("search") or ""))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    dst.write_text(html, encoding="utf-8")
    print(f"{dst.name}: {len(html)} chars, content {len(payload)}"
          + ("" if meta.get("search") else ", no meta.search")
          + (f", missing shots: {', '.join(missing)}" if missing else ""))


prefix = "sample." if "--sample" in sys.argv[1:] else ""
for name in ("done", "plan"):
    build(HERE / f"content.{prefix}{name}.json", HERE / f"{prefix}{name}.html")
