"""review.src.html + the drafts of T442 (.dev/.drafts/T442: out/, verdicts/) → review.html.  python3 -I build_review.py"""
import html
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
DR = HERE.parents[2] / ".drafts" / "T442"
WOOD = {"wood": 1, "tin": 2, "bronze": 4, "silver": 8, "gold": 16}
COIN = {"wood": "☘️", "tin": "🌳", "bronze": "🥉", "silver": "🥈", "gold": "🥇"}
VERDICTS = [  # key, name, colour, what it means
    ("open", "Відкрити для всіх", "var(--ok)", "запити стають звичайними заявками: ☘️/🌳 — одним «так», 🥉/🥈 — після рішення про бронзу"),
    ("rewrite_open", "Переписати й відкрити", "light-dark(#5f9e7a,#3f8a62)", "новий опис — для нових заявок; наявні запити судимо за тим, який студент бачив"),
    ("keep_asked", "Лишити за запитом назавжди", "var(--info)", "переважно золото: його треба перевіряти в кожній грі"),
    ("keep_rare", "Лишити за запитом поки що", "var(--gr)", "рідкісні або нечисті; рахуються як є"),
    ("move", "Перенести запити", "var(--warn)", "студенти мали на увазі іншу картку"),
    ("family", "Розібрати сімʼю", "var(--br)", "межі в сімʼї нечіткі: налаштування, підсвітки, телепорти, лаби"),
]
e = html.escape


def load(name):
    return json.loads((DR / name).read_text())


def pl(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} {one}"
    return f"{n} {few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many}"


def pct(x):
    return f"{100 * x:.0f} %"


def verdicts(rows, titles):
    total = sum(r["claims"] for r in rows)
    stack, items = [], []
    for key, name, colour, means in VERDICTS:
        rs = sorted((r for r in rows if r["v"]["verdict"] == key), key=lambda r: (-r["games"], r["title"]))
        n = sum(r["claims"] for r in rs)
        stack.append(f'<i style="--c:{colour};width:{100 * n / total:.2f}%" title="{e(name)}"></i>')
        to = lambda r: f' → {e(titles.get(r["v"].get("to"), r["v"].get("to") or ""))}' if key == "move" else ""
        ex = " · ".join(f'{e(r["title"])} {COIN.get(r["coin"], "")} {r["games"]}{to(r)}' for r in rs[:5])
        items.append(f'<li class="row" style="--c:{colour}"><div class="rh"><b>{e(name)}</b><span class="chip">'
                     f'{pl(len(rs), "картка", "картки", "карток")} · {pl(n, "запит", "запити", "запитів")} · {pct(n / total)}</span></div>'
                     f'<p>{e(means)}</p><p class="ex">{ex}{" …" if len(rs) > 5 else ""}</p></li>')
    return f'<div class="stk">{"".join(stack)}</div><ul class="rows">{"".join(items)}</ul>'


def stake(rows):
    asks, worth = Counter(), Counter()
    for r in rows:
        asks[r["coin"]] += r["claims"]
        worth[r["coin"]] += r["claims"] * WOOD[r["coin"]]
    a_all, w_all = sum(asks.values()), sum(worth.values())
    top = max(max(asks.values()) / a_all, max(worth.values()) / w_all)
    out = ['<div class="qlg"><span style="--c:var(--gr)">частка запитів</span><span style="--c:var(--ac)">частка вартості в ☘️</span></div>']
    for c in WOOD:
        a, w = asks[c] / a_all, worth[c] / w_all
        out.append(f'<div class="duo"><span>{COIN[c]}</span><div><i style="width:{a / top * 100:.1f}%"></i>'
                   f'<i class="v" style="width:{w / top * 100:.1f}%"></i></div><b>{pct(a)} → {pct(w)}</b></div>')
    return "".join(out)


def code(rows, items):
    zone = {r["slug"]: r["zone"] for r in rows}
    groups = {"Картки коду": [i for i in items if zone[i["card"]] == "code"],
              "Гра, інтерфейс, рівні": [i for i in items if zone[i["card"]] != "code"], "Разом": items}
    out = ['<div class="qlg"><span style="--c:var(--ok)">так</span><span style="--c:var(--warn)">частково</span><span style="--c:var(--bad)">ні</span></div>']
    for name, its in groups.items():
        n = Counter(i["verdict"] for i in its)
        bar = "".join(f'<i style="--c:var({c});width:{100 * n[v] / len(its):.2f}%"></i>' for v, c in (("yes", "--ok"), ("partial", "--warn"), ("no", "--bad")))
        out.append(f'<div class="cs"><span>{name} · {len(its)}</span><div class="stk sm">{bar}</div><b>{n["yes"]} · {n["partial"]} · {n["no"]}</b></div>')
    title = {r["slug"]: r["title"] for r in rows}
    cards = []
    for s, card, colour, head in (("S79", "save-progress", "--ok", "так — код підтверджує"), ("S44", "projectile-collision", "--bad", "ні — видно вже з пояснення")):
        i = next(i for i in items if i["s"] == s and i["card"] == card)
        where = "".join(f'<span class="where">{e(x)}</span>' for x in i["evidence"][:2])
        cards.append(f'<div class="card" style="border-top-color:var({colour})"><h3>{s} · «{e(title[card])}» {COIN[i["coin"]]} — {head}</h3>{where}<p>{e(i["note_ua"])}</p></div>')
    return "".join(out) + f'<div class="ev">{"".join(cards)}</div>'


def gold(impact):
    drops = sorted((x for x in impact if x["grade_without_doubtful_top"] < x["grade_all"]),
                   key=lambda x: x["grade_without_doubtful_top"] - x["grade_all"])
    at = lambda g: (max(g, 60) - 60) / 40 * 100
    num = lambda g: f"{g:.1f}".replace(".", ",")
    out = []
    for x in drops[:12]:
        a, b = x["grade_all"], x["grade_without_doubtful_top"]
        out.append(f'<div class="gd"><span>{x["s"]}</span><div class="tr"><i style="left:{at(b):.1f}%;width:{at(a) - at(b):.1f}%"></i></div><b>{num(a)} → {num(b)}</b></div>')
    out.append('<div class="gd tk"><span></span><div><s style="left:0">60</s><s style="left:62.5%">85</s><s style="left:100%">100</s></div><b></b></div>')
    rest = drops[12:]
    low, high = min(x["grade_all"] - x["grade_without_doubtful_top"] for x in rest), max(x["grade_all"] - x["grade_without_doubtful_top"] for x in rest)
    out.append(f'<p class="note">Ще {pl(len(rest), "студент", "студенти", "студентів")} — від −{num(low)} до −{num(high)}. '
               f'Разом {len(drops)}, з них на 4 бали й більше — {sum(x["grade_all"] - x["grade_without_doubtful_top"] >= 3.95 for x in drops)}. Пунктир — 85: вище нього оцінку відкриває лише золото.</p>')
    return "".join(out)


rows = load("out/merged.json")
assert sum(r["claims"] for r in rows) == 1399 and len(rows) == 274
titles = {c["slug"]: c["title"] for c in load("out/catalog.json")}
parts = {"VERDICTS": verdicts(rows, titles), "STAKE": stake(rows),
         "CODE": code(rows, load("verdicts/code-sample.json")["items"]), "GOLD": gold(load("out/impact.json"))}
page = (HERE / "review.src.html").read_text()
for mark, part in parts.items():
    assert page.count(f"<!--{mark}-->") == 1, mark
    page = page.replace(f"<!--{mark}-->", part)
assert "<!--" not in page.split("</style>", 1)[1], "a mark is left"
(HERE / "review.html").write_text(page)
print(len(page), "bytes")
