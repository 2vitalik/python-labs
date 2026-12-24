"""review.src.html + content.json → review.html. python3 -I build_review.py

{{key}} / {{a.b}} — a number or text of content.json, null → the grey plate «рахується…»
{{key:один|два|пʼять}} — the word alone, in the form the number asks for
{{#name}} — a chart drawn here (CHARTS)
"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
DATA = json.loads((HERE / "content.json").read_text(encoding="utf-8"))
WAIT = '<span class="wait">рахується…</span>'
LABS = (("lab1", "Лаба 1"), ("lab2", "Лаба 2"))
DUE = (("yes", "y", "✅ так"), ("no", "n", "❌ ні"), ("ask", "q", "❓ пограничні"), ("wait", "", "⏳ чекає звіту"))
DONE = (("yes", "y", "зроблено"), ("part", "q", "частково"), ("none", "n", "нема"))
CLAIMS = (("yes", "y", "є в коді"), ("part", "q", "частково"), ("none", "n", "нема"))


def get(path):
    value = DATA
    for key in path.split("."):
        value = value[key]
    return value


def plural(n, one, few, many):
    if n is None or n % 10 in (0, 5, 6, 7, 8, 9) or n % 100 in (11, 12, 13, 14):
        return many
    return one if n % 10 == 1 else few


def words(row, kinds):
    return " · ".join(f"{label} {row[k]}" for k, _, label in kinds if k in row)


def bar(row, kinds, total, name):
    """Parts as exact shares of `total`; a part too thin for its number keeps it in the tooltip and the text beside."""
    parts = [(row[k], css, label) for k, css, label in kinds if k in row]
    if any(v is None for v, _, _ in parts):
        return WAIT
    spans = "".join(
        f'<span class="{css}" style="--p:{v / total * 100:.3f}%" title="{label} — {v}">{v if v / total >= .035 else ""}</span>'
        for v, css, label in parts if v)
    return f'<div class="seg" role="img" aria-label="{escape(name)}: {escape(words(row, kinds))}">{spans}</div>'


def key(kinds, row=None):
    """With a `row` — its numbers too: for a bar with a part too thin for its own."""
    return '<ul class="key">' + "".join(
        f'<li><u class="{css}"></u>{label}{"" if row is None else f" <b>{WAIT if row[k] is None else row[k]}</b>"}</li>' for k, css, label in kinds) + "</ul>"


def due():
    out = [key(DUE)]
    for lab, name in LABS:
        rows = "".join(
            f'<span>{when}</span>{bar(get(src)[lab], DUE, DATA["due_total"], f"{name}, {when}")}'
            for when, src in (("зараз", "due_now"), ("після", "due_after")))
        out.append(f'<div class="pair"><b>{name}</b><div class="l2">{rows}</div></div>')
    return "".join(out)


def groups():
    """One student is one and the same width in every bar, so a bigger group is a longer bar."""
    top = max(g["size"] for g in DATA["due_groups"])
    rows = "".join(
        f'<div class="gr"><b>{g["name"]} <small>{g["size"]}</small></b>'
        + "".join(f'<div class="gb"><em>{name}</em>{bar(g[lab], DUE, top, g["name"] + ", " + name)}</div>' for lab, name in LABS)
        + "</div>" for g in DATA["due_groups"])
    return f'<div class="grs">{rows}</div>'


def verdicts():
    return "".join(
        f'<div class="pair"><b>{name}</b>{bar(row, DONE, DATA["students"], name)}{key(DONE, row)}</div>'
        for lab, name in LABS for row in [DATA["my_verdicts"][lab]])


def scan_age():
    """Both bars on one scale: a student is the same width in the old scans and in the new."""
    old, kinds = DATA["old_scans"], (("fresh", "y", "для теперішнього коду"), ("stale", "", "для старого коду"))
    rows = ((old["date"], old["fresh"], old["total"]), ("24.12", DATA["scans_fresh"], DATA["scans"]))
    top = max(total or 0 for _, _, total in rows)
    return '<div class="l2">' + "".join(
        f"<span>{when}</span>{bar({'fresh': fresh, 'stale': None if total is None else total - fresh}, kinds, top, 'Скани ' + when)}" for when, fresh, total in rows) + "</div>" + key(kinds)


def llm():
    return bar(DATA["llm"], CLAIMS, DATA["llm"]["claims"], "Заявки, які читала модель") + key(CLAIMS)


CHARTS = {f.__name__: f for f in (due, groups, verdicts, scan_age, llm)}


def fill(m):
    name, _, forms = m[1].partition(":")
    if name.startswith("#"):
        return CHARTS[name[1:]]()
    value = get(name)
    if forms:
        return plural(value, *forms.split("|"))
    return WAIT if value is None else escape(str(value), quote=False)


def check():
    """The numbers against each other — what no longer adds up after an edit of content.json."""
    bad = []
    for lab, name in LABS:
        for src in ("due_now", "due_after"):
            row = DATA[src][lab]
            if None not in row.values() and sum(row.values()) != DATA["due_total"]:
                bad.append(f"{src}.{lab}: {sum(row.values())} != {DATA['due_total']}")
        for k in ("yes", "no", "ask"):
            if (s := sum(g[lab][k] for g in DATA["due_groups"])) != DATA["due_after"][lab][k]:
                bad.append(f"due_groups {lab}.{k}: {s} != {DATA['due_after'][lab][k]}")
        bad += [f"{g['name']} {lab}: != {g['size']}" for g in DATA["due_groups"] if sum(g[lab].values()) != g["size"]]
        if sum(DATA["my_verdicts"][lab].values()) != DATA["students"]:
            bad.append(f"my_verdicts.{lab}: != {DATA['students']}")
    if DATA["due_after"]["lab1"]["no"] != DATA["due_now"]["lab1"]["no"]:
        bad.append("the text says every new «ні» is on lab 2, the numbers do not")
    if sum(DATA["llm"][k] for k, _, _ in CLAIMS) != DATA["llm"]["claims"]:
        bad.append("llm: the parts != claims")
    if DATA["llm"]["in_risk"] + DATA["llm"]["left_risk"] != DATA["llm"]["students"]:
        bad.append("llm: in_risk + left_risk != students")
    if DATA["checks_real"] not in (None, DATA["due_total"]):
        bad.append(f"checks without the test ones: {DATA['checks_real']} != {DATA['due_total']}")
    return bad


DATA["new_no"] = sum(DATA["due_after"][lab]["no"] - DATA["due_now"][lab]["no"] for lab, _ in LABS)
DATA["risk_unread"] = DATA["risk"] and DATA["risk"] - DATA["llm"]["in_risk"]  # null stays null
DATA["checks_real"] = DATA["checks"] and DATA["checks"] - DATA["checks_test"]
html = re.sub(r"\{\{([^{}]+)\}\}", fill, (HERE / "review.src.html").read_text(encoding="utf-8"))
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, null: {[k for k, v in DATA.items() if v is None] or 'none'}")
for line in check():
    print("  ✗", line)
