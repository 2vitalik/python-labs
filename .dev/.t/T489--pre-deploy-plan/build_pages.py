"""page.src.html + content.{plan,ask}.json → plan.html, ask.html; content.ask.json → ../T490-Q--pre-deploy-choices.md.
python3 -I build_pages.py   # urls.json {"plan": …, "ask": …} fills {{plan}} and {{ask}} in the texts"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
URLS = json.loads((HERE / "urls.json").read_text(encoding="utf-8")) if (HERE / "urls.json").is_file() else {}
TICKET = HERE.parent / "T490-Q--pre-deploy-choices.md"


def fill(html, pattern, value):
    out, n = re.subn(pattern, lambda m: m[1] + value + m[2], html, flags=re.S)
    assert n == 1, f"one slot expected for {pattern}, found {n}"
    return out


def content(name):
    text = (HERE / f"content.{name}.json").read_text(encoding="utf-8")
    for key, url in URLS.items():
        text = text.replace("{{" + key + "}}", url)
    return json.loads(re.sub(r"\{\{\w+\}\}", "https://claude.ai", text))


def build(name):
    data = content(name)
    meta = data["meta"]
    assert not data.get("decisions") or meta.get("storage"), f"{name}: decisions need meta.storage"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (HERE / "page.src.html").read_text(encoding="utf-8")
    html = fill(html, r"(<title>).*?(</title>)", escape(meta["pageTitle"]))
    html = fill(html, r'(<meta name="claude:search" content=").*?(">)', escape(meta["search"]))
    html = fill(html, r'(<script type="application/json" id="content">).*?(</script>)', payload)
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
    print(f"{name}.html: {len(html)} chars, content {len(payload)}")
    return data


def ticket(data):
    """The same questions as text with a `> ` slot each — the fallback way to answer."""
    groups = data["meta"]["groups"]
    tier = lambda d: 0 if d.get("critical") else 1 if d.get("when") else 2
    out = ["# T490 · Перед деплоєм — питання: критичні, важливі, решта", "",
           f"`2026-12-23` · ❓ question · робота — [T489](T489--pre-deploy-plan/report.md) · ті самі питання кліком — "
           f"[сторінка]({URLS.get('ask', '')})", "",
           "Мовчання = «раджу». Що обрано кліком на сторінці, сесії читають самі; тут — запасний шлях і місце для слів.", "",
           "## Твої думки та питання", "", "> ", ""]
    for i, title in enumerate(groups):
        out += [f"## {title}", ""]
        for d in (d for d in data["decisions"] if tier(d) == i):
            out += [f"**{d['id']} — {d['title']}**" + (f" · *{d['when']}*" if d.get("when") else ""), "", d.get("why", ""), ""]
            for o in d.get("options", []):
                tail = " — *раджу*" if o.get("recommended") else ""
                size = f" ({o['size']})" if o.get("size") else ""
                out.append(f"- {o['key']}) **{o['label']}**{tail}: {o.get('desc', '')}{size}")
            out += ["", "> ", ""]
    TICKET.write_text("\n".join(out), encoding="utf-8")
    print(f"{TICKET.name}: {len(data['decisions'])} questions")


build("plan")
ticket(build("ask"))
