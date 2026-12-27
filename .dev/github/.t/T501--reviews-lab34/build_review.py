"""review.src.html + content.json → review.html. python3 -I build_review.py

{{key}} / {{a.b}} — a number or text of content.json
{{key:один|два|пʼять}} — the word alone, in the form the number asks for
{{#name}} — a chart drawn here (CHARTS)
"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
DATA = json.loads((HERE / "content.json").read_text(encoding="utf-8"))
LABS = (("lab3", "Лаба 3"), ("lab4", "Лаба 4"))
DONE = (("done", "y", "<code>done</code>"), ("partial", "q", "<code>partial</code>"), ("none", "n", "<code>none</code>"))
DUE = (("yes", "y", "✅ так"), ("no", "n", "❌ ні"), ("ask", "a", "❓ пограничні"), ("wait", "", "⏳ чекає звіту"))
SCAN = (("same", "", "пар однаково"), ("edge", "b3", "різниця лише на свідомій межі"), ("differ", "b1", "різниться"))
KINDS = (("strict", "b1", ""), ("blind", "b2", ""), ("later", "b3", ""), ("reviewer", "b4", ""))
ASK = (("much", "a", "значно пізніше"), ("days", "a", "на день–три пізніше"), ("day", "a", "до доби пізніше"),
       ("partial", "q", "частково"), ("almost", "q", "майже: один пункт"))
REQUIRED = (("4", "y", "4"), ("3", "s", "3"), ("2", "s", "2"), ("1", "s", "1"), ("0", "s", "0"), ("no_cut", "o", "зрізу нема"))
BUCKETS = ("до доби", "1–3 дні", "3–7", "7–14", "понад 14")
DAYS = ("мін", "кв. 1", "медіана", "кв. 3", "макс")
AXIS = 25  # days, a little over the longest delay


def get(path):
    value = DATA
    for key in path.split("."):
        value = value[key]
    return value


def plural(n, one, few, many):
    if n % 10 in (0, 5, 6, 7, 8, 9) or n % 100 in (11, 12, 13, 14):
        return many
    return one if n % 10 == 1 else few


def plain(label):
    return re.sub(r"<[^>]+>", "", label)


def bar(row, kinds, name):
    """Parts as exact shares; a part too thin for its number keeps it in the tooltip and the key."""
    total = sum(row[k] for k, _, _ in kinds)
    words = " · ".join(f"{plain(label)} {row[k]}" for k, _, label in kinds)
    spans = "".join(
        f'<span class="{css}" style="--p:{row[k] / total * 100:.3f}%" title="{plain(label)} — {row[k]}">{row[k] if row[k] / total >= .035 else ""}</span>'
        for k, css, label in kinds if row[k])
    return f'<div class="seg" role="img" aria-label="{escape(name)}: {escape(words)}">{spans}</div>'


def key(kinds, *rows):
    """With `rows` — their numbers too, «before → after»."""
    return '<ul class="key">' + "".join(
        f'<li><u class="{css}"></u><span>{label} <b>{" → ".join(str(r[k]) for r in rows)}</b></span></li>' for k, css, label in kinds) + "</ul>"


def pair(kinds, before, after, note=lambda lab: ""):
    out = []
    for lab, name in LABS:
        rows = [(when, get(src)[lab]) for when, src in (before, after)]
        bars = "".join(f"<span>{when}</span>{bar(row, kinds, f'{name}, {when}')}" for when, row in rows)
        out.append(f'<div class="pair"><b>{name}</b><div class="l2">{bars}</div>{key(kinds, *(r for _, r in rows))}{note(lab)}</div>')
    return "".join(out)


def moved(lab):
    m = DATA["moves"][lab]
    broke = f' · <b>зламав після строку {m["done_partial"]}</b>' if m["done_partial"] else ""
    return (f'<p class="mv"><b>доробили пізніше {m["partial_done"] + m["none_done"]}</b>: '
            f'{m["partial_done"]} з <code>partial</code>, {m["none_done"]} з <code>none</code>{broke}</p>')


def verdicts():
    return pair(DONE, ("на зрізі", "cut"), ("зараз", "now"), moved)


def due():
    return pair(DUE, ("зараз", "due_now"), ("після", "due_after"))


def columns(rows, top):
    """Both labs on one scale: `top` is the tallest column of the two."""
    return '<div class="cols">' + "".join(
        f'<div><b>{n}</b><i class="{css}" style="--h:{n / top:.4f}"></i><span>{label}</span></div>' for n, css, label in rows) + "</div>"


def panels(draw):
    return '<div class="two">' + "".join(f'<div class="pair"><b>{name}</b>{draw(lab)}</div>' for lab, name in LABS) + "</div>"


def required():
    data = DATA["required"]
    top = max(n for row in data.values() for n in row.values())
    return panels(lambda lab: columns([(data[lab][k], css, label) for k, css, label in REQUIRED], top))


def buckets():
    top = max(n for row in DATA["later"].values() for n in row["buckets"])
    return panels(lambda lab: columns([(n, "a", label) for n, label in zip(DATA["later"][lab]["buckets"], BUCKETS)], top))


def days():
    """Min — quartile 1 [ median ] quartile 3 — max, both labs on one axis of days."""
    at = lambda v: f"{v / AXIS * 100:.2f}%"
    num = lambda v: f"{v:.1f}".replace(".", ",")
    ticks = "".join(f'<u style="left:{at(d)}"></u>' for d in range(0, AXIS, 7))
    out = []
    for lab, name in LABS:
        row = DATA["later"][lab]
        low, q1, mid, q3, high = row["days"]
        words = "".join(f"<li>{label} <b>{num(v)}</b></li>" for label, v in zip(DAYS, row["days"]))
        out.append(
            f'<div class="pair"><b>{name} <small>{row["pairs"]} {plural(row["pairs"], "пара", "пари", "пар")}</small></b><div class="rng" aria-hidden="true">{ticks}'
            f'<s style="left:{at(low)};width:{at(high - low)}"></s><i style="left:{at(q1)};width:{at(q3 - q1)}"></i>'
            f'<em style="left:{at(mid)}"><b>{num(mid)}</b></em></div><ul class="five">{words}</ul></div>')
    scale = "".join(f'<span style="left:{at(d)}">{d}</span>' for d in range(0, AXIS, 7))
    return "".join(out) + f'<div class="scale" aria-hidden="true">{scale}</div>'


def lines(rows, top):
    return '<div class="hb">' + "".join(
        f'<span>{label}</span><div><i class="{css}" style="--w:{n / top:.4f}"></i><b>{n}</b></div>' for label, css, n in rows) + "</div>"


def ask():
    data = DATA["due_case"]
    top = max(row[k] for row in data.values() for k, _, _ in ASK)
    return panels(lambda lab: lines([(label, css, data[lab][k]) for k, css, label in ASK], top))


def lacks():
    data = DATA["lacks"]
    top = max(n for row in data.values() for _, n in row)
    mark = lambda text: f"<code>{text}</code>" if text.startswith("__") else text
    return panels(lambda lab: lines([(mark(text), "s", n) for text, n in data[lab]], top))


def scan():
    return '<div class="l2">' + "".join(
        f"<span>{name.lower()}</span>{bar(DATA['scan'][lab], SCAN, name)}" for lab, name in LABS) + "</div>" + key(
        SCAN, DATA["scan"]["lab3"], DATA["scan"]["lab4"]).replace(" → ", " · ")


def kinds():
    return bar(DATA["kinds"], KINDS, "Розбіжності з правилами скану, клітинок")


CHARTS = {f.__name__: f for f in (verdicts, due, required, buckets, days, ask, lacks, scan, kinds)}


def fill(m):
    name, _, forms = m[1].partition(":")
    if name.startswith("#"):
        return CHARTS[name[1:]]()
    value = get(name)
    return plural(value, *forms.split("|")) if forms else escape(str(value), quote=False)


def check():
    """The numbers against each other — what no longer adds up after an edit of content.json."""
    n, total = DATA["students"], DATA["site_total"]
    same = [("reports", DATA["reports"], n * len(LABS)), ("scan.pairs", DATA["scan"]["pairs"], DATA["cuts"] * len(LABS)),
            ("scan.cells", DATA["scan"]["cells"], DATA["scan"]["pairs"] * 4), ("code", sum(DATA["code"].values()), n),
            ("second", DATA["second"]["same"] + DATA["second"]["one_word"], DATA["second"]["pairs"]),
            ("eyes", DATA["eyes"]["code"] + DATA["eyes"]["outline"], DATA["eyes"]["pairs"]),
            ("eyes.of", DATA["eyes"]["of"], sum(DATA["cut"][lab][k] for lab, _ in LABS for k in ("partial", "none")))]
    for lab, _ in LABS:
        cut, now, m, case, late = (DATA[k][lab] for k in ("cut", "now", "moves", "due_case", "later"))
        before, after = DATA["due_now"][lab], DATA["due_after"][lab]
        same += [(f"{src}.{lab}", sum(DATA[src][lab].values()), n) for src in ("cut", "now", "moves", "required", "due_case", "confidence")]
        same += [(f"moves → cut.{k}.{lab}", sum(v for name, v in m.items() if name.startswith(k + "_")), cut[k]) for k in cut]
        same += [(f"moves → now.{k}.{lab}", sum(v for name, v in m.items() if name.endswith("_" + k)), now[k]) for k in now]
        same += [(f"{src}.{lab}", sum(DATA[src][lab].values()), total) for src in ("due_now", "due_after")]
        same += [(f"required 4.{lab}", DATA["required"][lab]["4"], cut["done"]), (f"no_cut.{lab}", n - DATA["required"][lab]["no_cut"], DATA["cuts"]),
                 (f"later.{lab}", late["pairs"], m["partial_done"] + m["none_done"]), (f"buckets.{lab}", sum(late["buckets"]), late["pairs"]),
                 (f"later in due_case.{lab}", case["much"] + case["days"] + case["day"], late["pairs"]),
                 (f"yes.{lab}", after["yes"], case["yes"]), (f"no.{lab}", after["no"], before["no"] + case["none"]),
                 (f"ask.{lab}", after["ask"], sum(case[k] for k, _, _ in ASK) + DATA["ask_rest"]),
                 (f"scan.{lab}", sum(DATA["scan"][lab].values()), DATA["cuts"])]
    return [f"{what}: {a} != {b}" for what, a, b in same if a != b]


# «пограничні» after the upload that are not among the pairs with a report
DATA["ask_rest"] = DATA["due_after"]["lab3"]["ask"] - sum(DATA["due_case"]["lab3"][k] for k, _, _ in ASK)
html = re.sub(r"\{\{([^{}]+)\}\}", fill, (HERE / "review.src.html").read_text(encoding="utf-8"))
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars")
for line in check():
    print("  ✗", line)
