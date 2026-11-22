"""T398 · «Монетки за номіналами #398»: the catalog by coins and categories, what a game feature costs, what changed.
Run from the repo root:  ~/.venvs/python-labs/bin/python .dev/grading/.t/T398--coin-balance/pages/coins/build.py
Every number comes from .dev/.drafts/T398/data; the only constants here are the coin law and the scale (not the catalog)."""
import html
import json
import sys
from datetime import date
from itertools import pairwise
from pathlib import Path

sys.path.insert(0, "app/api")
from zones import ZONES

DATA = Path(".dev/.drafts/T398/data")
OUT = Path(__file__).with_name("page.html")
load = lambda name: json.loads((DATA / name).read_text())

before, after, hours, legacy = load("cards.before.json"), load("cards.after.json"), load("hours.json"), load("legacy2024.json")
try:
    audit = load("audit.json")
except (OSError, ValueError):
    audit = {}

# the coin law: icon, name, 🌱, a first-year's time, what it is, the hours that fit (lo, hi; None — no bound)
COINS = {
    "wood": ("🌱", "деревʼяна", 1, "до пів години", "одна умова, лічильник, властивість, рядок у меню", (0, 0.6)),
    "tin": ("📎", "оловʼяна", 2, "близько години", "одне правило зі станом або таймером; вікно зі змістом", (0.6, 1.6)),
    "bronze": ("🥉", "бронзова", 4, "2–3 години", "механіка з двома й більше учасниками, нетривіальна логіка, інтерфейс зі станом", (1.6, 3.5)),
    "silver": ("🥈", "срібна", 8, "5–6 годин", "підсистема: збереження, редактор рівнів, складна фізика", (3.5, 7)),
    "gold": ("🥇", "золота", 16, "10–12 годин", "алгоритм: пошук шляху, мінімакс, генерація з гарантіями, розвʼязувач", (7, None)),
    "crown": ("👑", "корона", 32, "20+ годин", "виняткове", (14, None)),  # no crown card yet; the bound is half of «20+»
}
ORDER = list(COINS)
SCALE = [(20, 60), (80, 75), (200, 90), (296, 96), (424, 100)]

# the recipes of section 3: what a new game feature is made of (slugs; prices come from the catalog)
RECIPES = [
    ("Ворог, що йде на гравця", ["role-enemy", "chase-greedy", "touch-death"], "feature"),
    ("Ключ і двері", ["role-pickup", "role-gate", "key-and-door"], "feature"),
    ("Парні портали", ["teleport-pair"], "feature"),
    ("Постріл", ["role-projectile", "projectile-shot", "stat-damage"], "feature"),
    ("Бонус на час", ["role-pickup", "temporary-modes", "stat-duration"], "feature"),
    ("Штовхання ящика", ["role-object", "push-object"], "feature"),
    ("Розумний ворог", ["role-enemy", "chase-bfs", "touch-death"], "feature"),
    ("Меню паузи", ["game-pause", "pause-menu"], "feature"),
    ("Ще один рівень", ["extra-level"], "repeat"),
    ("Ще один ворог із тими самими механіками", ["role-enemy", "chase-greedy", "touch-death"], "again"),
]
# 2024 tasks that are one of the recipes now: (the 2024 name, the recipe's title)
PAIRS_2024 = [("⚔️ Може стріляти", "Постріл"), ("Переміщення: по напрямку к гравцю", "Ворог, що йде на гравця"),
              ("Переміщення: волновий алгоритм до гравця", "Розумний ворог")]

active = [c for c in after if c["status"] == "active"]
heads = {c["parent"] for c in active if c["parent"]}
cards = [c for c in active if c["slug"] not in heads]  # a family head is not claimed itself
priced = [c for c in cards if c["coin"] in COINS]
coinless = [c for c in cards if c["coin"] not in COINS]
by_slug = {c["slug"]: c for c in active}
title_of = {c["slug"]: c["title"] for c in after}
was = {c["slug"]: c for c in before}
reviews = audit.get("reviews") or {}
patched = {}  # slug → [(cluster name, patch)]: what a cross-category cluster of the audit did to the card
for cl in audit.get("clusters") or []:
    for s, ptch in (cl.get("patches") or {}).items():
        patched.setdefault(s, []).append((cl.get("name", ""), ptch))


def edited(c) -> bool:
    """The description is not the one before the audit."""
    return c["slug"] in was and was[c["slug"]]["description"] != c["description"]


def flags(c) -> list:
    return (reviews.get(c["slug"]) or {}).get("flags") or []
ZK = list(ZONES)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def num(x) -> str:
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def pct(a, b) -> int:
    return round(100 * a / b) if b else 0


def pl(n, one, few, many) -> str:
    n = abs(int(n))
    return one if n % 10 == 1 and n % 100 != 11 else few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many


def cards_w(n) -> str:
    return f"{n} {pl(n, 'картка', 'картки', 'карток')}"


def wood(c) -> float:
    return COINS[c["coin"]][2] * c["amount"] if c["coin"] in COINS else 0


def tiers(c) -> list:
    return c.get("tiers") or []


def cap(c) -> int:
    return tiers(c)[-1][0] if tiers(c) else c["max_count"]


def factor(c, n) -> float:
    """The n-th claim's share of the price (as app/api/pricing.py)."""
    if (k := cap(c)) and n > k:
        return 0
    return next((f for upto, f in tiers(c) if not upto or n <= upto), 1)


def repeatable(c) -> bool:
    return bool(tiers(c)) or c["max_count"] != 1


def off(c) -> bool:
    """The reviewers' hours do not fit the coin."""
    h, (lo, hi) = hours.get(c["slug"]), COINS[c["coin"]][5]
    return h is not None and (h < lo or (hi is not None and h > hi))


def hrs(h) -> str:
    return f"{num(h)} год"


def coin_chip(k, extra="") -> str:
    return f'<span class="cc k-{k}" title="{esc(COINS[k][1])}">{COINS[k][0]}</span>{extra}' if k in COINS else '<span class="cc k-none">∅</span>'


def steps_text(c) -> str:
    """«1–5 — по 1 🌱, 6–10 — по 0,5 🌱, далі по 0,25 🌱» for a card with repeats."""
    w, parts, start = wood(c), [], 1
    for upto, f in tiers(c):
        span = f"{start}–{upto}-а" if upto and upto > start else f"{start}-а" if upto else f"з {start}-ї"
        parts.append(f"{span} — по {num(w * f)} 🌱")
        start = upto + 1
    if not tiers(c):
        parts.append("кожна заявка — повна ціна" + (f", до {cap(c)}" if cap(c) else ", без межі"))
    return " · ".join(parts)


# ---------- the numbers everything below uses ----------
N, CORE = len(priced), sum(c["core"] for c in priced)
by_coin = {k: [c for c in priced if c["coin"] == k] for k in ORDER}
cheap = len(by_coin["wood"]) + len(by_coin["tin"])
dear = [c for c in priced if COINS[c["coin"]][2] >= 4]
dear_core = sum(c["core"] for c in dear)
warn_n = sum(off(c) for c in priced)


def recipe_rows():
    out = []
    for name, slugs, kind in RECIPES:
        items = []
        for s in slugs:
            c = by_slug.get(s)
            if not c or c["slug"] in heads:
                items.append({"slug": s, "card": None, "w": 0})
                continue
            w = 0 if kind == "again" else wood(c) * (factor(c, 1) if kind == "repeat" else 1)
            items.append({"slug": s, "card": c, "w": w})
        out.append({"name": name, "kind": kind, "items": items, "sum": sum(i["w"] for i in items), "gone": any(not i["card"] for i in items),
                    "algo": any(i["card"] and COINS.get(i["card"]["coin"], (0, 0, 0))[2] >= 16 for i in items)})
    return out


RECIPE = recipe_rows()
plain = [r["sum"] for r in RECIPE if r["kind"] == "feature" and not r["algo"] and not r["gone"]]  # a recipe that lost a card says nothing
algo = [r["sum"] for r in RECIPE if r["kind"] == "feature" and r["algo"] and not r["gone"]]
LO, HI = (min(plain), max(plain)) if plain else (0, 0)
RANGE = f"{num(LO)}–{num(HI)}" if LO != HI else num(LO)


def point_cost():
    """🌱 per grade point between the scale's points: [(from, to, 🌱 per point)]."""
    return [(g0, g1, (w1 - w0) / (g1 - g0)) for (w0, g0), (w1, g1) in pairwise(SCALE)]


# ---------- sections ----------
def header() -> str:
    crown = len(by_coin["crown"])
    nr, ncl, nq = len(reviews), len(audit.get("clusters") or []), len(audit.get("questions") or [])
    questions = f", {nq} {pl(nq, 'питання', 'питання', 'питань')} викладачеві" if nq else ""
    audit_note = ('<span class="chip warn">аудит каталогу ще йде — ціни попередні</span>' if not (nr or ncl)
                  else f'<span class="chip ok">після аудиту: {nr} {pl(nr, "рецензія", "рецензії", "рецензій")} карток, {ncl} {pl(ncl, "кластер", "кластери", "кластерів")}'
                  f'{questions}</span>')
    touched = [c for c in cards if c["slug"] in was and (edited(c) or was[c["slug"]]["title"] != c["title"])]
    rubber = sum("elastic" in flags(c) for c in touched)
    gone = [c for c in after if c["status"] == "archived" and c["slug"] in was and was[c["slug"]]["status"] == "active"]
    went = f", ще {cards_w(len(gone))} {pl(len(gone), 'пішла', 'пішли', 'пішло')} в архів" if gone else ""
    audit_line = (f'<p class="aline">✎ Аудит уточнив <b>{cards_w(len(touched))}</b> — опис чи назву; <b>{rubber}</b> з них були «гумові» '
                  f'(прапорець <code>elastic</code>){went}.</p>' if touched or gone else "")
    units = "".join(f'<i class="k-{c["coin"]}{" core" if c["core"] else ""}"></i>'
                    for c in sorted(priced, key=lambda c: (ORDER.index(c["coin"]), not c["core"])))
    legend = " ".join(f'<span>{coin_chip(k)} {len(by_coin[k])}</span>' for k in ORDER)
    return f"""
<header>
  <p class="kicker">python-labs · T398 · баланс монеток</p>
  <h1>Монетки за номіналами #398</h1>
  <p class="sub">каталог карток після цін T398 · зібрано {date.today().strftime('%d.%m.%Y')} · {audit_note}</p>
  <div class="verdict">
    <p>У каталозі <b>{N} карток</b>, що заявляються. <b>{cheap} з них ({pct(cheap, N)} %) — 🌱 і 📎</b>: до години роботи першокурсника.
    Дорожчих, від 🥉, — {len(dear)}; в основі з них {dear_core}, решта <b>{len(dear) - dear_core} — «за запитом»</b>.
    {"Корон нема." if not crown else f"Корон — {crown}."} Нова ігрова фішка складається з кількох карток і коштує зазвичай <b>{RANGE} 🌱</b>.</p>
    {audit_line}
    <div class="tiles">
      <div class="tile"><b>{N}</b><span>карток: ★ {CORE} основа · {N - CORE} за запитом</span></div>
      <div class="tile"><b>{pct(cheap, N)} %</b><span>карток — 🌱 і 📎</span></div>
      <div class="tile"><b>{len(dear) - dear_core} з {len(dear)}</b><span>карток від 🥉 — за запитом</span></div>
      <div class="tile"><b>{RANGE} 🌱</b><span>нова ігрова фішка (розділ 3)</span></div>
      <div class="tile warn"><b>{warn_n} ⚠</b><span>карток, чиї години не вкладаються в номінал</span></div>
    </div>
    <div class="units" aria-label="кожна картка — квадратик">{units}</div>
    <p class="legend">Кожен квадратик — картка. Суцільний — основа ★, контур — за запитом. {legend}</p>
  </div>
  <nav class="toc" aria-label="Зміст">
    <a href="#ladder">Драбина</a><a href="#map">Категорія × монетка</a><a href="#recipes">Ціна фішки</a>
    <a href="#gallery">Галерея</a><a href="#changes">Що змінилось</a><a href="#y2024">2024 і тепер</a><a href="#repeats">Повтори</a>
  </nav>
</header>"""


def ladder() -> str:
    risers, infos = [], []
    for i, k in enumerate(ORDER):
        icon, name, w, time, what, _ = COINS[k]
        g = by_coin[k]
        core = sum(c["core"] for c in g)
        dots = "".join("<i></i>" for _ in range(w))
        risers.append(f'<div class="riser k-{k}" style="--i:{i + 1};--h:{70 + i * 38}px;--w:{44 + i * 11}%">'
                      f'{"<em>×2</em>" if i else ""}<span class="ico">{icon}</span><span class="dots">{dots}</span></div>')
        bar = (f'<div class="share" title="{pct(len(g), N)} % каталогу"><i class="core" style="width:{100 * core / N:.2f}%"></i>'
               f'<i class="ask" style="width:{100 * (len(g) - core) / N:.2f}%"></i></div>')
        infos.append(f"""<div class="info k-{k}" style="--i:{i + 1}">
  <b class="cn">{icon} {name}</b><span class="val">{w} 🌱</span><span class="time">⏱ {time}</span>
  <p class="what">{esc(what)}</p>
  <p class="cnt"><b>{len(g)}</b> {pl(len(g), 'картка', 'картки', 'карток')}<br><span>★ {core} · {len(g) - core} за запитом</span></p>
  {bar}<small>{pct(len(g), N)} % каталогу</small></div>""")
    rest = ""
    if coinless:
        rest = f'<p class="note">Ще {cards_w(len(coinless))} без монетки: {", ".join("«" + esc(c["title"]) + "»" for c in coinless)} — ціну уточнює викладач. Голів сімей ({len(heads)}) тут нема: вони самі не заявляються.</p>'
    return f"""
<h2 id="ladder"><span class="num">1</span>Драбина монеток</h2>
<p class="lead">Кожна сходинка вдвічі дорожча за попередню — і в 🌱, і в годинах. Зелені крапки — скільки 🌱 у монетці. Смужка — частка каталогу: суцільна — основа, контур — за запитом.</p>
<div class="ladder">{"".join(risers)}{"".join(infos)}</div>
{rest}"""


def zmap() -> str:
    cnt = {(z, k): [c for c in priced if c["zone"] == z and c["coin"] == k] for z in ZK for k in ORDER}
    top = max([len(v) for v in cnt.values()] + [1])
    zw = {z: sum(wood(c) for c in priced if c["zone"] == z) for z in ZK}
    wmax = max(list(zw.values()) + [1])
    head = "".join(f'<th class="k-{k}"><span class="cico">{COINS[k][0]}</span>{COINS[k][1]}<small>{COINS[k][2]} 🌱</small></th>' for k in ORDER)
    rows = []
    for z in ZK:
        zi = ZONES[z]
        cells = []
        for k in ORDER:
            g = cnt[(z, k)]
            if not g:
                cells.append('<td class="zero">·</td>')
                continue
            core = sum(c["core"] for c in g)
            d, dk = 8 + 50 * (len(g) / top) ** 0.5, 50 * (core / top) ** 0.5
            cells.append(f'<td><div class="bub" style="--d:{d:.1f}px;--k:{dk:.1f}px"><i></i></div>'
                         f'<small><b>{len(g)}</b>{f" · ★{core}" if core else ""}</small></td>')
        zc = [c for c in priced if c["zone"] == z]
        zcore = sum(c["core"] for c in zc)
        rows.append(f'<tr class="z-{z}"><th class="zt"><span>{zi["icon"]}</span>{esc(zi["title"])}</th>{"".join(cells)}'
                    f'<td class="tot"><b>{len(zc)}</b> <small>★{zcore}</small><span class="wbar"><i style="width:{100 * zw[z] / wmax:.1f}%"></i></span>'
                    f'<small>{num(zw[z])} 🌱</small></td></tr>')
    foot = "".join(f'<td class="k-{k}"><b>{len(by_coin[k])}</b><small>{num(sum(wood(c) for c in by_coin[k]))} 🌱</small></td>' for k in ORDER)
    total_w = sum(wood(c) for c in priced)
    return f"""
<h2 id="map"><span class="num">2</span>Категорія × монетка</h2>
<p class="lead">Бульбашка — скільки карток; суцільне ядро — основа, світле кільце — за запитом. Праворуч — усього в категорії, у картках і в 🌱.</p>
<div class="scroll"><table class="zmap">
<thead><tr><th></th>{head}<th class="tot">разом</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
<tfoot><tr><th class="zt">разом</th>{foot}<td class="tot"><b>{N}</b> <small>★{CORE}</small><small>{num(total_w)} 🌱</small></td></tr></tfoot>
</table></div>"""


def ctile(c, w=None, ghost=False) -> str:
    """A card as a coin tile: solid with ★ — the base, an outline — on request."""
    k = c["coin"] if c["coin"] in COINS else "none"
    star = " ★" if c["core"] else ""
    val = f'<small>{num(w if w is not None else wood(c))}</small>'
    return (f'<button class="ct k-{k}{" core" if c["core"] else ""}{" ghost" if ghost else ""}" data-s="{esc(c["slug"])}">'
            f'<span class="ci">{COINS[k][0] if k in COINS else "∅"}</span>{esc(c["title"])}{star}{val}</button>')


def recipes() -> str:
    top = max([r["sum"] for r in RECIPE] + [1])
    rows = []
    for r in RECIPE:
        tiles, bar = [], []
        for it in r["items"]:
            c = it["card"]
            if not c:
                tiles.append(f'<span class="ct gone">знято: {esc(title_of.get(it["slug"], it["slug"]))}</span>')
                continue
            tiles.append(ctile(c, it["w"], ghost=r["kind"] == "again"))
            if it["w"]:
                bar.append(f'<i class="k-{c["coin"]}" style="flex:{it["w"]}" title="{esc(c["title"])}"></i>')
        note = ""
        if r["kind"] == "repeat" and r["items"][0]["card"]:
            note = f'<small class="rnote">кожен рівень — окрема заявка: {steps_text(r["items"][0]["card"])}</small>'
        elif r["kind"] == "again":
            note = f'<small class="rnote">картка рахується раз на гру — {"усі " + str(len(r["items"])) if len(r["items"]) > 1 else "вона"} вже зараховано першим ворогом</small>'
        elif r["algo"]:
            note = '<small class="rnote">пошук шляху — золота картка</small>'
        cls = " again" if r["kind"] == "again" else " algo" if r["algo"] else ""
        rows.append(f"""<div class="recipe{cls}">
  <div class="rname"><b>{esc(r["name"])}</b>{note}</div>
  <div class="rtiles">{'<span class="plus">+</span>'.join(tiles)}</div>
  <div class="rsum"><b>{num(r["sum"])}</b> 🌱</div>
  <div class="rbar"><span style="width:{100 * r["sum"] / top:.1f}%">{"".join(bar)}</span></div>
</div>""")
    pc = point_cost()
    mid = next((x for x in pc if x[0] == 75), pc[1] if len(pc) > 1 else pc[0])
    algo_txt = f" З алгоритмом (🥇) — {', '.join(num(a) for a in algo)} 🌱." if algo else ""
    return f"""
<h2 id="recipes"><span class="num">3</span>Скільки коштує ігрова фішка</h2>
<div class="bigline"><b>{RANGE} 🌱</b><span>зазвичай коштує нова фішка: слово опису + механіка + правило.{algo_txt} Такий самий ворог ще раз — 0.</span></div>
<p class="lead">Плитка — картка каталогу з її монеткою: суцільна ★ — основа, контурна — за запитом. Смужка під рядком — сума в одному масштабі. Для порівняння: у діапазоні {mid[0]}–{mid[1]} один бал оцінки — {num(mid[2])} 🌱.</p>
<div class="recipes">{"".join(rows)}</div>"""


def histogram(k, bins) -> str:
    g = [hours[c["slug"]] for c in by_coin[k] if c["slug"] in hours]
    counts = [sum(1 for h in g if h == b) for b in bins]
    top = max(counts + [1])
    lo, hi = COINS[k][5]
    cols = []
    for b, n in zip(bins, counts):
        inside = b >= lo and (hi is None or b <= hi)
        cols.append(f'<div class="hc{" in" if inside else ""}"><span class="hn">{n or ""}</span>'
                    f'<i class="{"ok" if inside else "out"}" style="height:{(4 + 44 * n / top) if n else 0:.1f}px"></i><span class="hx">{num(b)}</span></div>')
    missing = len(by_coin[k]) - len(g)
    return (f'<div class="hist-wrap"><div class="scroll"><div class="hist k-{k}" style="--n:{len(bins)}">{"".join(cols)}</div></div>'
            f'<p class="hlegend">години рецензентів v6 · світла смуга — час цього номіналу{f" · без годин: {missing}" if missing else ""}</p></div>')


def gtile(c) -> str:
    h = hours.get(c["slug"])
    return (f'<button class="t {"core" if c["core"] else "ask"}{" off" if off(c) else ""}" data-s="{esc(c["slug"])}">'
            f'{esc(c["title"])}{" ★" if c["core"] else ""}'
            f'{f"<small>{hrs(h)}</small>" if h is not None else ""}{"<em>⚠</em>" if off(c) else ""}{"<i class=ed>✎</i>" if edited(c) else ""}</button>')


def gallery() -> str:
    bins = sorted({hours[c["slug"]] for c in priced if c["slug"] in hours})
    band = " · ".join(f'{COINS[k][0]} {"до " + num(COINS[k][5][1]) if not COINS[k][5][0] else num(COINS[k][5][0]) + "–" + num(COINS[k][5][1]) if COINS[k][5][1] else "від " + num(COINS[k][5][0])}'
                      for k in ORDER)
    secs = []
    for k in ORDER:
        icon, name, w, time, _, _ = COINS[k]
        g = by_coin[k]
        core = sum(c["core"] for c in g)
        if not g:
            secs.append(f'<section class="gsec k-{k} empty"><h3><span class="gico">{icon}</span>{name} · {w} 🌱<small>⏱ {time} · карток нема</small></h3></section>')
            continue
        strips = []
        for z in ZK:
            zc = sorted((c for c in g if c["zone"] == z), key=lambda c: (c["slug"] not in hours, hours.get(c["slug"], 0), c["title"]))
            zi = ZONES[z]
            if not zc:
                strips.append(f'<div class="strip z-{z} none"><div class="sl"><span>{zi["icon"]}</span>{esc(zi["title"])}<b class="sc">0</b></div><div class="st"></div></div>')
                continue
            strips.append(f'<div class="strip z-{z}"><div class="sl"><span>{zi["icon"]}</span>{esc(zi["title"])}<b class="sc">{len(zc)}</b></div>'
                          f'<div class="st">{"".join(gtile(c) for c in zc)}</div></div>')
        nw, ne = sum(off(c) for c in g), sum(edited(c) for c in g)
        secs.append(f"""<section class="gsec k-{k}">
<h3><span class="gico">{icon}</span>{name} · {w} 🌱<small>⏱ {time} · <b class="gcount">{len(g)}</b> {pl(len(g), 'картка', 'картки', 'карток')} · ★ {core}{f" · ⚠ {nw}" if nw else ""}{f" · ✎ {ne}" if ne else ""}</small></h3>
{histogram(k, bins)}
{"".join(strips)}
</section>""")
    lab_off = sum(off(c) for c in priced if any(t.startswith("lab") for t in c["tags"] or []))
    n_ed = sum(edited(c) for c in priced)
    return f"""
<h2 id="gallery"><span class="num">4</span>Галерея за номіналами</h2>
<p class="lead">Кожна картка — плитка у смузі своєї категорії, за годинами від менших. Суцільна ★ — основа, контурна — за запитом, праворуч — години рецензентів. ⚠ — години не вкладаються в номінал ({band} год). Клік по плитці — опис.</p>
<p class="note">Картки тем лаб поставлено на сходинку дешевше за їхній час свідомо (рішення T398) — з них ⚠ має {lab_off}.</p>
<div class="gal" data-show="all">
  {f'<p class="edcount"><b>✎ уточнено описів: {n_ed}</b> з {N} — опис картки не той, що був до аудиту; що сказав аудит — у спливній картці.</p>' if n_ed else ""}
  <div class="show" role="group" aria-label="Які картки показати"><span>показати:</span>
    <button data-v="all" aria-pressed="true">усі</button><button data-v="core" aria-pressed="false">★ основа</button><button data-v="ask" aria-pressed="false">за запитом</button></div>
  {"".join(secs)}
</div>"""


def changes() -> str:
    old = {c["slug"]: c for c in before}
    lab = lambda c: any(t.startswith("lab") for t in c["tags"] or [])
    groups = {g: [] for g in ("labs-down", "labs-up", "gold", "repeat", "neighbor", "down", "up", "archived", "back", "new", "title", "text")}
    moves = {}
    for c in after:
        o = old.get(c["slug"])
        if not o:
            groups["new"].append((None, c))
            continue
        if o["status"] != c["status"]:
            groups["archived" if c["status"] == "archived" else "back"].append((o, c))
            continue
        if c["status"] != "active":
            continue
        rep = (tiers(o), o["max_count"]) != (tiers(c), c["max_count"])
        if o["coin"] != c["coin"] and o["coin"] in COINS and c["coin"] in COINS:
            moves[(o["coin"], c["coin"])] = moves.get((o["coin"], c["coin"]), 0) + 1
            down = COINS[c["coin"]][2] < COINS[o["coin"]][2]
            if rep:
                groups["repeat"].append((o, c))
            elif lab(c):
                groups["labs-down" if down else "labs-up"].append((o, c))
            elif COINS[o["coin"]][2] >= 16:
                groups["gold"].append((o, c))
            elif "price" in flags(c):
                groups["neighbor"].append((o, c))
            else:
                groups["down" if down else "up"].append((o, c))
        elif rep:
            groups["repeat"].append((o, c))
        elif o["title"] != c["title"]:
            groups["title"].append((o, c))
        elif o["description"] != c["description"]:
            groups["text"].append((o, c))
    names = {"labs-down": ("Теми лаб подешевшали", "▼"), "labs-up": ("Теми лаб подорожчали", "▲"),
             "gold": ("Золото лишилось алгоритмам", "▼"), "repeat": ("Повтори зі сходинками", "↻"),
             "neighbor": ("За сусідом тієї ж роботи (аудит)", "⇄"),
             "down": ("Інше подешевшало", "▼"), "up": ("Інше подорожчало", "▲"), "archived": ("Знято в архів", "✕"),
             "back": ("Повернуто з архіву", "↺"), "new": ("Нові картки", "＋"), "title": ("Нова назва", "✎"), "text": ("Переписано опис", "✎")}

    def chg(o, c) -> str:
        if o and o["coin"] != c["coin"]:
            arrow = f'{coin_chip(o["coin"])}<span class="arr">→</span>{coin_chip(c["coin"])}'
        else:
            arrow = coin_chip(c["coin"])
        extra = ""
        if o and (tiers(o), o["max_count"]) != (tiers(c), c["max_count"]):
            extra = f'<small>{"раз на гру" if not repeatable(o) else steps_text(o)} → {steps_text(c)}</small>'
        elif o and c["status"] == "archived" and o["status"] == "active":
            into = next((pt.get("into") for _, pt in patched.get(c["slug"], []) if pt.get("into")), "") or (reviews.get(c["slug"]) or {}).get("into", "")
            extra = f'<small>влито в «{esc(title_of.get(into, into))}»</small>' if into else ""
        elif o and o["title"] != c["title"]:
            extra = f'<small>було: {esc(o["title"])}</small>'
        if o and o["coin"] != c["coin"] and "price" in flags(c) and (reviews.get(c["slug"]) or {}).get("why"):
            extra += f'<small class="why">аудит: {esc(reviews[c["slug"]]["why"])}</small>'
        return f'<button class="chg" data-s="{esc(c["slug"])}"><span class="arrs">{arrow}</span><span class="ctl">{esc(c["title"])}</span>{extra}</button>'

    boxes = []
    for g, items in groups.items():
        if not items:
            continue
        title, mark = names[g]
        body = "".join(chg(o, c) for o, c in items)
        if g == "text" and len(items) > 30:
            body = f'<details><summary>{cards_w(len(items))} — показати</summary>{body}</details>'
        boxes.append(f'<div class="cbox g-{g}"><h4><span class="mk">{mark}</span>{title}<span class="chip off">{len(items)}</span></h4><div class="chgs">{body}</div></div>')
    if not boxes:
        return '<h2 id="changes"><span class="num">5</span>Що змінилось у цінах</h2><p class="lead">Каталог «до» і «після» однаковий.</p>'
    grid = ""
    if moves:
        hdr = "".join(f'<th>{COINS[k][0]}</th>' for k in ORDER)
        top = max(moves.values())
        trs = []
        for a in ORDER:
            if not any((a, b) in moves for b in ORDER):
                continue
            tds = []
            for b in ORDER:
                n = moves.get((a, b), 0)
                cls = "" if not n else " dn" if COINS[b][2] < COINS[a][2] else " up"
                tds.append(f'<td class="mv{cls}" style="--a:{0.25 + 0.75 * n / top:.2f}">{n or ""}</td>' if n else '<td class="mv"></td>')
            trs.append(f'<tr><th>{COINS[a][0]} {COINS[a][1]}</th>{"".join(tds)}</tr>')
        grid = (f'<div class="moves"><div class="scroll"><table class="mvt"><thead><tr><th>було ↓ · стало →</th>{hdr}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
                f'<p class="hlegend">синє — подешевшало, помаранчеве — подорожчало; число — скільки карток перейшло</p></div>')
    n_coin = sum(moves.values())
    return f"""
<h2 id="changes"><span class="num">5</span>Що змінилось у цінах</h2>
<p class="lead">Каталог до задачі проти нинішнього: {cards_w(n_coin)} змінили монетку. Плитка — «стара монетка → нова» і назва.</p>
{grid}
<div class="cboxes">{"".join(boxes)}</div>"""


def y2024() -> str:
    old = legacy["coins"]
    total_old = sum(old.get(k, 0) for k in ORDER)
    now = {k: len(by_coin[k]) for k in ORDER}

    def bar(counts, total, label) -> str:
        segs = "".join(f'<i class="k-{k}" style="flex:{counts.get(k, 0)}" title="{COINS[k][1]}: {counts.get(k, 0)}">'
                       f'{f"<span>{COINS[k][0]} {pct(counts.get(k, 0), total)} %</span>" if pct(counts.get(k, 0), total) >= 9 else ""}</i>'
                       for k in ORDER if counts.get(k, 0))
        small = " · ".join(f'{COINS[k][0]} {counts.get(k, 0)} ({pct(counts.get(k, 0), total)} %)' for k in ORDER if counts.get(k, 0))
        return f'<div class="sbar"><p class="sbl"><b>{label}</b> · {total} {pl(total, "завдання", "завдання", "завдань") if "2024" in label else pl(total, "картка", "картки", "карток")}</p><div class="sb">{segs}</div><p class="sbs">{small}</p></div>'

    cols = []
    for k in ORDER:
        seen, names = set(), []
        for s in legacy.get("samples", {}).get(k, []):
            if s not in seen:
                seen.add(s)
                names.append(s)
        names = names[:6]
        body = "".join(f"<li>{esc(s)}</li>" for s in names) or "<li class='none'>—</li>"
        cols.append(f'<div class="lcol k-{k}"><h4>{COINS[k][0]} {COINS[k][1]} <span>{old.get(k, 0)}</span></h4><ul>{body}</ul></div>')
    rec = {r["name"]: r for r in RECIPE}
    sample_coin = {s: k for k, ss in legacy.get("samples", {}).items() for s in ss}
    pairs = []
    for name24, rname in PAIRS_2024:
        k, r = sample_coin.get(name24), rec.get(rname)
        if not k or not r:
            continue
        tiles = '<span class="plus">+</span>'.join(ctile(i["card"], i["w"]) for i in r["items"] if i["card"])
        pairs.append(f"""<div class="pair24">
  <div class="p24"><span class="yr">2024</span><span class="ct k-{k} solo"><span class="ci">{COINS[k][0]}</span>{esc(name24)}<small>{COINS[k][2]}</small></span><b>{COINS[k][2]} 🌱</b></div>
  <div class="pnow"><span class="yr">тепер</span><span class="rtiles">{tiles}</span><b>{num(r["sum"])} 🌱</b></div>
</div>""")
    b24 = old.get("bronze", 0)
    all24 = legacy.get("total", total_old)
    return f"""
<h2 id="y2024"><span class="num">6</span>2024 проти тепер</h2>
<p class="lead">Частки монеток у таблицях завдань {legacy.get("year", 2024)} року і в нинішньому каталозі. У 2024 кожна фішка була однією бронзовою карткою — 4 🌱 ({pct(b24, total_old)} % усіх завдань були 🥉). Тепер вона розкладена на слово опису, механіку й правило: рецепти розділу 3 дають {RANGE} 🌱.</p>
{bar(old, total_old, f"{legacy.get('year', 2024)}")}
{f'<p class="note">У таблицях {legacy.get("year", 2024)} року {all24} {pl(all24, "завдання", "завдання", "завдань")}, монетку мають {total_old} — частки рахуються від них.</p>' if all24 != total_old else ""}
{bar(now, N, "тепер")}
<div class="lcols">{"".join(cols)}</div>
{f'<h3>Та сама фішка: 2024 і тепер</h3><div class="pairs24">{"".join(pairs)}</div>' if pairs else ""}"""


def repeats() -> str:
    reps = [c for c in cards if repeatable(c)]
    if not reps:
        return '<h2 id="repeats"><span class="num">7</span>Повтори</h2><p class="lead">Карток із повторами нема.</p>'
    claims = lambda c: [wood(c) * factor(c, n) for n in range(1, 13)]
    smax = max([sum(claims(c)) for c in reps if c["coin"] in COINS] + [1])  # one scale for every card: they compare
    W, H, L, R, T, B = 560, 200, 30, 8, 18, 40
    bw, area = (W - L - R) / 12, H - T - B
    y = lambda v: T + area * (1 - v / smax)
    boxes = []
    for c in sorted(reps, key=lambda c: (c["coin"] not in COINS, c["title"])):
        zi = ZONES.get(c["zone"], {})
        head = (f'<h4><button class="ct k-{c["coin"] if c["coin"] in COINS else "none"}{" core" if c["core"] else ""} solo" data-s="{esc(c["slug"])}">'
                f'<span class="ci">{COINS[c["coin"]][0] if c["coin"] in COINS else "∅"}</span>{esc(c["title"])}{" ★" if c["core"] else ""}</button>'
                f'<span class="where">{zi.get("icon", "")} {esc(zi.get("title", ""))}</span></h4>')
        if c["coin"] not in COINS:
            boxes.append(f'<div class="rep">{head}<p class="note">Без монетки, заявок {"без межі" if not cap(c) else f"до {cap(c)}"}. {esc(c["description"])}</p></div>')
            continue
        vals, run, total = claims(c), [], 0
        for v in vals:
            total += v
            run.append(total)
        # a staircase: a column is the running total, its filled top — what this claim adds
        parts = [f'<path class="axis" d="M{L},{H - B}H{W - R}"/>']
        for i, (v, r) in enumerate(zip(vals, run)):
            x = L + i * bw
            if r:
                parts.append(f'<rect class="rbase" x="{x + 3:.1f}" y="{y(r):.1f}" width="{bw - 6:.1f}" height="{H - B - y(r):.1f}"/>')
            if v:
                parts.append(f'<rect class="rb" x="{x + 3:.1f}" y="{y(r):.1f}" width="{bw - 6:.1f}" height="{y(r - v) - y(r):.1f}"/>')
            parts.append(f'<text class="rv" x="{x + bw / 2:.1f}" y="{y(r) - 4:.1f}" text-anchor="middle">{"+" + num(v) if v else "0"}</text>')
            parts.append(f'<text class="rx" x="{x + bw / 2:.1f}" y="{H - B + 15}" text-anchor="middle">{i + 1}</text>')
            parts.append(f'<text class="rs" x="{x + bw / 2:.1f}" y="{H - B + 31}" text-anchor="middle">{num(r)}</text>')
        parts.append(f'<text class="rx" x="{L - 6}" y="{H - B + 15}" text-anchor="end">№</text><text class="rs" x="{L - 6}" y="{H - B + 31}" text-anchor="end">Σ</text>')
        boxes.append(f"""<div class="rep k-{c["coin"]}">{head}
<p class="steps">{steps_text(c)}{"" if cap(c) else " · без межі"} · <b>12 заявок = {num(run[-1])} 🌱</b></p>
<div class="scroll"><svg class="rsvg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(c["title"])}: ціна кожної заявки і сума">{"".join(parts)}</svg></div>
</div>""")
    return f"""
<h2 id="repeats"><span class="num">7</span>Повтори</h2>
<p class="lead">{cards_w(len(reps))} можна заявляти кілька разів. Сходинка — сума після 1-ї, 2-ї … 12-ї заявки, залита верхівка і «+» над нею — скільки додала ця заявка, рядок Σ — сума. Масштаб у всіх однаковий.</p>
<div class="reps">{"".join(boxes)}</div>"""


def popover_data() -> str:
    out = {}
    for c in cards:
        z = ZONES.get(c["zone"], {})
        sub = z.get("subzones", {}).get(c["subzone"])
        out[c["slug"]] = {
            "t": c["title"], "k": c["coin"] if c["coin"] in COINS else "", "w": wood(c), "core": c["core"],
            "z": f'{z.get("icon", "")} {z.get("title", c["zone"])}', "s": f"{sub[1]} {sub[0]}" if sub else c["subzone"],
            "zc": z.get("color", "#888"), "h": hours.get(c["slug"]), "off": c["coin"] in COINS and off(c),
            "d": c["description"], "p": title_of.get(c["parent"], "") if c["parent"] else "",
            "r": steps_text(c) if repeatable(c) and c["coin"] in COINS else "",
            "e": edited(c), "a": (reviews.get(c["slug"]) or {}).get("why", ""), "f": flags(c),
            "cl": [[name, pt.get("why", "")] for name, pt in patched.get(c["slug"], []) if pt.get("why")],
        }
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")


# ---------- style ----------
LIGHT = """--bg: #f6f4f1; --surface: #ffffff; --ink: #1c2024; --muted: #5a6068; --line: #e3ded6;
  --accent: #c94f18; --accent-soft: #fbe8dd; --brown: #b85a18;
  --ok: #1d7448; --ok-soft: #e2f2e8; --warn: #96580a; --warn-soft: #f9eedb;
  --bad: #b3302a; --bad-soft: #f9e3e1; --info: #2d5aa6; --info-soft: #e6edf8;
  --code: #f1eee9; --lift: 0%;
  --c-wood: #4f8a1f; --c-tin: #4f7a99; --c-bronze: #a3561f; --c-silver: #7d8790; --c-gold: #a67c00; --c-crown: #5e35b1;"""
DARK = """--bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b;
    --accent: #ff7f45; --accent-soft: #3a2418; --brown: #e0874a;
    --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14;
    --bad: #ff8277; --bad-soft: #3d1c1a; --info: #8fb3f0; --info-soft: #1b2638;
    --code: #181b1f; --lift: 38%; color-scheme: dark;
    --c-wood: #a5d66f; --c-tin: #a9c7dc; --c-bronze: #e8b07a; --c-silver: #cfd6db; --c-gold: #ffd54f; --c-crown: #c3b0ea;"""
FILLS = {"wood": "#a5d66f", "tin": "#a9c7dc", "bronze": "#e2a872", "silver": "#dde2e6", "gold": "#ffd54f", "crown": "#c3b0ea"}

CSS = """
:root { %(light)s
  --font-head: "Manrope", "Segoe UI", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { %(dark)s } }
:root[data-theme="dark"] { %(dark)s }
%(coins)s
%(zones)s
.k-none { --c: var(--muted); --f: var(--code); }
.ct.core.k-none { color: var(--ink); }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.6 var(--font-body); }
.page { max-width: 1120px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 28px 72px; }
h1, h2, h3, h4 { font-family: var(--font-head); text-wrap: balance; line-height: 1.25; }
h1 { font-size: clamp(1.7rem, 4vw, 2.4rem); margin: 0 0 6px; letter-spacing: -0.01em; }
h2 { font-size: 1.5rem; margin: 60px 0 8px; display: flex; gap: 12px; align-items: baseline; }
h3 { font-size: 1.12rem; margin: 28px 0 8px; }
h4 { font-size: 0.98rem; margin: 0 0 6px; }
p { margin: 0 0 10px; }
a { color: var(--accent); }
button { font: inherit; color: inherit; }
.num { font-family: var(--font-mono); font-size: 0.9rem; color: var(--surface); background: var(--brown); border-radius: 6px; padding: 2px 9px; }
.sub { color: var(--muted); margin: 0 0 18px; }
.lead { color: var(--muted); max-width: 84ch; }
.note { color: var(--muted); font-size: 0.86rem; }
.kicker { text-transform: uppercase; letter-spacing: 0.07em; font-size: 0.72rem; color: var(--muted); margin: 0 0 4px; font-weight: 600; }
.verdict { border: 1px solid var(--line); border-left: 5px solid var(--ok); background: var(--surface); border-radius: 10px; padding: 16px 20px; }
.verdict > p:first-child { font-size: 1.02rem; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; margin: 16px 0 0; }
.tile { background: var(--ok-soft); border-radius: 10px; padding: 10px 14px; }
.tile b { display: block; font: 800 clamp(1.45rem, 5.5vw, 1.9rem)/1.1 var(--font-head); color: var(--ok); font-variant-numeric: tabular-nums; }
.tile span { font-size: 0.88rem; }
.tile.warn { background: var(--warn-soft); } .tile.warn b { color: var(--warn); }
nav.toc { margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.92rem; }
nav.toc a { text-decoration: none; border-bottom: 1px dashed currentColor; }
.chip { display: inline-block; font-size: 0.75rem; font-weight: 600; border-radius: 999px; padding: 1px 9px; white-space: nowrap; }
.chip.ok { background: var(--ok-soft); color: var(--ok); }
.sub .chip { white-space: normal; }
.chip.warn { background: var(--warn-soft); color: var(--warn); }
.chip.off { background: var(--code); color: var(--muted); }
.scroll { overflow-x: auto; max-width: 100%%; }
.legend, .hlegend { font-size: 0.8rem; color: var(--muted); margin: 6px 0 0; }
.legend span { margin-right: 10px; white-space: nowrap; }
footer { margin-top: 56px; color: var(--muted); font-size: 0.85rem; border-top: 1px solid var(--line); padding-top: 12px; }
/* coin chip and coin tile */
.cc { display: inline-grid; place-items: center; width: 1.7em; height: 1.7em; border-radius: 50%%; background: color-mix(in srgb, var(--f) 55%%, var(--surface)); border: 1.5px solid var(--c); font-size: 0.82rem; line-height: 1; flex: none; }
.ct { display: inline-flex; align-items: center; gap: 5px; border: 2px solid var(--c); border-radius: 8px; padding: 3px 8px; font-size: 0.84rem; line-height: 1.25; background: var(--surface); cursor: pointer; text-align: left; }
.ct.core { background: var(--f); color: #1c2024; font-weight: 600; }
.ct small { font: 600 0.72rem var(--font-mono); color: var(--c); margin-left: 2px; }
.ct.core small { color: #1c2024; opacity: 0.75; }
.ct .ci { font-size: 0.95rem; }
.ct.ghost { opacity: 0.45; border-style: dashed; text-decoration: line-through; }
.ct.gone { --c: var(--bad); color: var(--bad); border-style: dashed; cursor: default; }
.ct:focus-visible, .t:focus-visible, .chg:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
/* header: the catalog as squares */
.units { display: flex; flex-wrap: wrap; gap: 3px; margin: 16px 0 0; }
.units i { width: 11px; height: 11px; border-radius: 3px; border: 1.5px solid var(--c); background: color-mix(in srgb, var(--f) 30%%, var(--surface)); }
.units i.core { background: var(--c); }
/* 1 · ladder */
.ladder { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 0 12px; margin: 22px 0 6px; align-items: end; }
.riser { grid-row: 1; grid-column: var(--i); height: var(--h); position: relative; border: 2px solid var(--c); border-bottom: 0; border-radius: 10px 10px 0 0;
  background: color-mix(in srgb, var(--f) 40%%, var(--surface)); display: flex; flex-direction: column; align-items: center; justify-content: space-between; padding: 8px 6px; }
.riser em { position: absolute; top: -12px; left: -22px; font: 700 0.72rem var(--font-mono); font-style: normal; background: var(--surface); color: var(--muted); border: 1px solid var(--line); border-radius: 999px; padding: 1px 6px; }
.riser .ico { font-size: 1.7rem; line-height: 1; }
.riser .dots { display: flex; flex-wrap: wrap-reverse; gap: 3px; justify-content: center; max-width: 69px; }
.riser .dots i { width: 9px; height: 9px; border-radius: 50%%; background: var(--c-wood); box-shadow: inset 0 0 0 1px color-mix(in srgb, #000 18%%, transparent); }
.info { grid-row: 2; grid-column: var(--i); align-self: start; border-top: 4px solid var(--c); padding: 8px 2px 0; min-width: 0; }
.info .cn { display: block; font: 800 1rem var(--font-head); color: var(--c); }
.info .val { font: 800 1.35rem var(--font-head); margin-right: 8px; }
.info .time { display: block; font-size: 0.85rem; font-weight: 600; }
.info .what { font-size: 0.8rem; color: var(--muted); line-height: 1.35; margin: 4px 0 6px; min-height: 3.3em; }
.info .cnt { font-size: 0.82rem; margin: 0 0 4px; line-height: 1.35; }
.info .cnt b { font: 800 1.25rem var(--font-head); }
.info .cnt span { color: var(--muted); }
.share { display: flex; height: 10px; background: var(--code); border-radius: 5px; overflow: hidden; }
.share i { display: block; height: 100%%; }
.share i.core { background: var(--c); }
.share i.ask { background: color-mix(in srgb, var(--c) 30%%, transparent); box-shadow: inset 0 0 0 1.5px var(--c); }
.info small { font-size: 0.75rem; color: var(--muted); }
/* 2 · map */
table.zmap { border-collapse: separate; border-spacing: 0; width: 100%%; min-width: 700px; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; font-variant-numeric: tabular-nums; }
.zmap th, .zmap td { padding: 6px 4px; text-align: center; vertical-align: middle; border-bottom: 1px solid var(--line); }
.zmap tbody tr:last-child th, .zmap tbody tr:last-child td { border-bottom: 2px solid var(--line); }
.zmap tfoot th, .zmap tfoot td { border-bottom: 0; }
.zmap thead th { font: 700 0.8rem var(--font-head); color: var(--c); }
.zmap thead th small, .zmap tfoot small { display: block; color: var(--muted); font: 400 0.72rem var(--font-mono); }
.zmap .cico { display: block; font-size: 1.3rem; }
.zmap th.zt { text-align: left; font: 700 0.86rem var(--font-head); color: var(--zt); padding-left: 12px; white-space: nowrap; border-left: 5px solid var(--z); }
.zmap tfoot th.zt { border-left-color: transparent; color: var(--ink); }
.zmap th.zt span { margin-right: 6px; }
.zmap td { height: 84px; width: 12%%; }
.zmap td.zero { color: var(--line); font-size: 1.4rem; }
.bub { width: var(--d); height: var(--d); margin: 0 auto 3px; border-radius: 50%%; border: 2px solid var(--zt); background: color-mix(in srgb, var(--z) 16%%, transparent); display: grid; place-items: center; }
.bub i { width: var(--k); height: var(--k); border-radius: 50%%; background: var(--z); }
.zmap td small { display: block; font-size: 0.74rem; color: var(--muted); line-height: 1.2; }
.zmap td small b { color: var(--ink); font-size: 0.86rem; }
.zmap td.tot { width: 16%%; text-align: left; padding-left: 10px; font-size: 0.8rem; }
.zmap td.tot b { font: 800 1.05rem var(--font-head); }
.zmap td.tot small { display: inline; color: var(--muted); }
.zmap td.tot small:last-child { display: block; }
.wbar { display: block; height: 7px; background: var(--code); border-radius: 4px; margin: 3px 0 1px; overflow: hidden; }
.wbar i { display: block; height: 100%%; background: var(--z); }
.zmap tfoot td b { font: 800 1rem var(--font-head); color: var(--c, var(--ink)); }
/* 3 · recipes */
.bigline { display: flex; gap: 16px; align-items: center; flex-wrap: wrap; background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--c-bronze); border-radius: 10px; padding: 12px 18px; margin: 6px 0 12px; }
.bigline b { font: 800 2.2rem/1 var(--font-head); white-space: nowrap; }
.bigline span { flex: 1 1 280px; }
.recipes { display: grid; gap: 8px; }
.recipe { display: grid; grid-template-columns: 220px 1fr 72px; gap: 4px 14px; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 10px 14px; }
.recipe.algo { border-color: var(--c-gold); }
.recipe.again { background: transparent; border-style: dashed; }
.rname b { font-family: var(--font-head); font-size: 0.95rem; display: block; line-height: 1.3; }
.rnote { display: block; color: var(--muted); font-size: 0.76rem; line-height: 1.3; margin-top: 2px; }
.rtiles { display: flex; flex-wrap: wrap; gap: 5px; align-items: center; min-width: 0; }
.plus { color: var(--muted); font-weight: 700; }
.rsum { text-align: right; white-space: nowrap; }
.rsum b { font: 800 1.6rem var(--font-head); }
.rbar { grid-column: 2 / 4; height: 8px; }
.rbar span { display: flex; height: 8px; gap: 2px; }
.rbar i { display: block; height: 100%%; background: var(--c); border-radius: 2px; }
/* 4 · gallery */
.show { position: sticky; top: 0; z-index: 5; display: flex; gap: 6px; align-items: center; flex-wrap: wrap; background: var(--bg); padding: 8px 0; margin: 4px 0 6px; font-size: 0.85rem; color: var(--muted); }
.show button { font: 600 0.82rem var(--font-head); border: 1px solid var(--line); background: var(--surface); color: var(--ink); border-radius: 999px; padding: 4px 14px; cursor: pointer; }
.show button[aria-pressed="true"] { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.gsec { margin: 26px 0 0; }
.gsec h3 { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; margin: 0 0 8px; padding: 8px 14px; border-radius: 10px; color: #1c2024;
  background: var(--f); border-left: 6px solid color-mix(in srgb, var(--f), #000 30%%); font-size: 1.25rem; }
.gsec h3 small { font: 600 0.86rem var(--font-body); opacity: 0.85; }
.gsec h3 .gico { font-size: 1.5rem; }
.gsec.empty h3 { opacity: 0.6; }
.hist-wrap { margin: 0 0 8px; }
.hist { display: grid; grid-template-columns: repeat(var(--n), minmax(26px, 1fr)); min-width: calc(var(--n) * 28px); align-items: end; height: 92px; }
.hc { display: flex; flex-direction: column; align-items: center; justify-content: flex-end; height: 100%%; }
.hc.in { background: color-mix(in srgb, var(--f) 26%%, transparent); }
.hc i { display: block; width: 62%%; border-radius: 3px 3px 0 0; }
.hc i.ok { background: var(--c); }
.hc i.out { background: repeating-linear-gradient(135deg, var(--bad) 0 2px, transparent 2px 5px); box-shadow: inset 0 0 0 1.5px var(--bad); }
.hn { font: 600 0.7rem var(--font-mono); color: var(--ink); min-height: 1em; }
.hx { font: 0.66rem var(--font-mono); color: var(--muted); border-top: 1px solid var(--line); width: 100%%; text-align: center; padding-top: 2px; }
.hlegend { margin-top: 2px; }
.strip { display: grid; grid-template-columns: 150px 1fr; gap: 8px; align-items: start; padding: 6px 8px; margin: 3px 0; border-radius: 8px; border-left: 4px solid var(--z); background: color-mix(in srgb, var(--z) 6%%, var(--surface)); }
.strip.none { opacity: 0.45; padding-block: 2px; }
.sl { font: 700 0.84rem var(--font-head); color: var(--zt); padding-top: 3px; display: flex; gap: 6px; align-items: baseline; }
.sl .sc { margin-left: auto; font: 700 0.8rem var(--font-mono); color: var(--muted); }
.st { display: flex; flex-wrap: wrap; gap: 4px; min-width: 0; }
.t { display: inline-flex; align-items: baseline; gap: 5px; border: 1.5px solid var(--zt); border-radius: 6px; padding: 2px 7px; font-size: 0.8rem; line-height: 1.3; background: var(--surface); cursor: pointer; text-align: left; max-width: 100%%; }
.t.core { background: var(--z); color: #fff; font-weight: 600; }
.t small { font: 0.68rem var(--font-mono); color: var(--muted); white-space: nowrap; }
.t.core small { color: #fff; opacity: 0.85; }
.t em { font-style: normal; color: var(--warn); font-weight: 700; }
.t.core em { color: #fff3c4; }
.t.off { box-shadow: 0 0 0 2px var(--warn-soft); }
.t .ed { font-style: normal; color: var(--info); font-weight: 700; }
.t.core .ed { color: #fff; }
.edcount { margin: 6px 0 0; font-size: 0.88rem; color: var(--muted); }
.edcount b { color: var(--info); font-family: var(--font-head); font-size: 1rem; margin-right: 4px; }
.aline { margin: 10px 0 0; padding: 8px 12px; background: var(--info-soft); border-radius: 8px; font-size: 0.95rem; }
.chg small.why { color: var(--info); }
.gal[data-show="core"] .t.ask, .gal[data-show="ask"] .t.core { display: none; }
/* 5 · changes */
.moves { margin: 10px 0 14px; }
table.mvt { border-collapse: collapse; background: var(--surface); font-variant-numeric: tabular-nums; }
.mvt th, .mvt td { border: 1px solid var(--line); padding: 5px 10px; text-align: center; font-size: 0.86rem; }
.mvt thead th { font-size: 1.05rem; }
.mvt thead th:first-child, .mvt tbody th { font: 600 0.78rem var(--font-body); color: var(--muted); text-align: left; white-space: nowrap; }
.mvt td { width: 46px; font: 800 0.95rem var(--font-head); }
.mvt td.dn { background: color-mix(in srgb, var(--info) calc(var(--a) * 55%%), transparent); }
.mvt td.up { background: color-mix(in srgb, var(--accent) calc(var(--a) * 55%%), transparent); }
.cboxes { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 12px; }
.cboxes > * { min-width: 0; }
.cbox { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; }
.cbox h4 { display: flex; gap: 8px; align-items: center; }
.cbox .mk { font-family: var(--font-mono); color: var(--info); }
.cbox.g-labs-up .mk, .cbox.g-up .mk { color: var(--accent); }
.chgs { display: flex; flex-direction: column; gap: 4px; }
.chg { display: grid; grid-template-columns: auto 1fr; align-items: center; gap: 2px 10px; border: 0; background: var(--code); border-radius: 8px; padding: 4px 8px; font-size: 0.84rem; cursor: pointer; text-align: left; }
.chg .arr { color: var(--muted); font-weight: 700; }
.chg .arrs { display: flex; align-items: center; gap: 4px; }
.chg small { grid-column: 1 / -1; color: var(--muted); font-size: 0.75rem; padding-left: 2px; }
details summary { cursor: pointer; color: var(--accent); font-weight: 600; font-size: 0.86rem; }
/* 6 · 2024 */
.sbar { margin: 12px 0; }
.sbl { margin: 0 0 4px; font-size: 0.9rem; }
.sbl b { font-family: var(--font-head); }
.sb { display: flex; height: 38px; border-radius: 8px; overflow: hidden; gap: 2px; }
.sb i { display: flex; align-items: center; justify-content: center; background: var(--f); color: #1c2024; font: 700 0.8rem var(--font-head); font-style: normal; min-width: 3px; white-space: nowrap; overflow: hidden; }
.sbs { font-size: 0.76rem; color: var(--muted); margin: 3px 0 0; }
.lcols { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; margin: 14px 0; }
.lcol { background: var(--surface); border: 1px solid var(--line); border-top: 4px solid var(--c); border-radius: 10px; padding: 8px 10px; min-width: 0; }
.lcol h4 { font-size: 0.86rem; color: var(--c); }
.lcol h4 span { color: var(--muted); font: 600 0.78rem var(--font-mono); }
.lcol ul { margin: 0; padding: 0; list-style: none; }
.lcol li { font-size: 0.76rem; line-height: 1.3; padding: 3px 0; border-bottom: 1px dashed var(--line); overflow-wrap: anywhere; }
.lcol li:last-child { border-bottom: 0; }
.lcol li.none { color: var(--muted); }
.pairs24 { display: grid; gap: 10px; }
.pair24 { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 10px 14px; display: grid; gap: 6px; }
.p24, .pnow { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.p24 > b, .pnow > b { margin-left: auto; font: 800 1.15rem var(--font-head); white-space: nowrap; }
.yr { font: 600 0.72rem var(--font-mono); color: var(--muted); width: 44px; flex: none; }
.ct.solo { cursor: default; }
button.ct.solo { cursor: pointer; }
/* 7 · repeats */
.reps { display: grid; grid-template-columns: repeat(auto-fit, minmax(440px, 1fr)); gap: 12px; }
.reps > * { min-width: 0; }
.rep { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; }
.rep h4 { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; }
.rep .where { font: 600 0.78rem var(--font-body); color: var(--muted); }
.rep .steps { font-size: 0.82rem; margin: 0 0 4px; }
.rsvg { display: block; width: 100%%; min-width: 420px; height: auto; }
.rsvg .axis { stroke: var(--line); fill: none; }
.rsvg .rb { fill: var(--c); }
.rsvg .rbase { fill: color-mix(in srgb, var(--f) 45%%, var(--surface)); }
.rsvg .rv { fill: var(--ink); font: 600 11px var(--font-mono); }
.rsvg .rx { fill: var(--muted); font: 10px var(--font-mono); }
.rsvg .rs { fill: var(--ink); font: 600 10.5px var(--font-mono); }
/* popover */
#pop { position: fixed; z-index: 20; width: min(420px, calc(100vw - 24px)); background: var(--surface); border: 1px solid var(--line); border-top: 5px solid var(--pz, var(--accent)); border-radius: 12px; padding: 12px 16px 14px; box-shadow: 0 12px 40px rgba(0, 0, 0, 0.25); font-size: 0.9rem; }
#pop h4 { margin: 0 24px 4px 0; font-size: 1.05rem; }
#pop .pm { display: flex; flex-wrap: wrap; gap: 4px 8px; align-items: center; font-size: 0.8rem; color: var(--muted); margin: 0 0 8px; }
#pop .pd { margin: 0; line-height: 1.5; }
#pop .pa p { margin: 8px 0 0; padding: 6px 10px; background: var(--info-soft); border-radius: 8px; font-size: 0.82rem; line-height: 1.45; }
#pop .pa b { color: var(--info); }
#pop { max-height: calc(100vh - 24px); overflow-y: auto; }
#pop .px { position: absolute; top: 8px; right: 10px; border: 0; background: none; font-size: 1.2rem; cursor: pointer; color: var(--muted); }
@media (max-width: 760px) {
  .ladder { grid-template-columns: 96px 1fr; gap: 10px 14px; align-items: stretch; }
  .riser { grid-row: var(--i); grid-column: 1; height: auto; min-height: 76px; border-bottom: 2px solid var(--c); border-radius: 10px; width: var(--w); min-width: 44px; justify-self: start; }
  .riser .dots { max-width: 46px; gap: 2px; } .riser .dots i { width: 8px; height: 8px; }
  .riser em { left: auto; right: -12px; top: -10px; }
  .info { grid-row: var(--i); grid-column: 2; border-top: 0; border-left: 4px solid var(--c); padding: 0 0 0 10px; }
  .info .what { min-height: 0; }
  .recipe { grid-template-columns: 1fr auto; }
  .rname { grid-column: 1 / 3; }
  .rtiles { grid-column: 1; }
  .rbar { grid-column: 1 / 3; }
  .strip { grid-template-columns: 1fr; gap: 4px; }
  .lcols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .reps { grid-template-columns: 1fr; }
}
"""

JS = """
const D = JSON.parse(document.getElementById("cards-data").textContent);
const COIN = %(coins)s;
const pop = document.getElementById("pop");
const fmt = (x) => String(Math.round(x * 100) / 100).replace(".", ",");
function show(el) {
  const c = D[el.dataset.s]; if (!c) return;
  const k = COIN[c.k];
  pop.style.setProperty("--pz", c.zc);
  pop.innerHTML = `<button class="px" aria-label="закрити">×</button><h4></h4><p class="pm"></p><p class="pd"></p><div class="pa"></div>`;
  pop.querySelector("h4").textContent = (k ? k[0] + " " : "") + c.t + (c.core ? " ★" : "");
  const meta = [k ? `${k[1]} · ${fmt(c.w)} 🌱` : "без монетки", c.core ? "★ основа" : "за запитом", `${c.z} › ${c.s}`,
    c.h != null ? `${fmt(c.h)} год${c.off ? " ⚠ поза номіналом" : ""}` : "годин нема", c.p ? `сімʼя «${c.p}»` : "", c.r ? `повтори: ${c.r}` : ""];
  pop.querySelector(".pm").textContent = meta.filter(Boolean).join(" · ");
  pop.querySelector(".pd").textContent = c.d;
  const pa = pop.querySelector(".pa"), line = (b, t) => { const p = document.createElement("p"); p.innerHTML = `<b></b> `; p.firstChild.textContent = b; p.append(t); pa.append(p); };
  if (c.e) line("✎", "опис уточнено аудитом");
  if (c.a) line("аудит" + (c.f.length ? ` (${c.f.join(", ")})` : "") + ":", c.a);
  for (const [n, w] of c.cl) line(`кластер «${n}»:`, w);
  pop.hidden = false;
  const r = el.getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight;
  let x = Math.min(Math.max(12, r.left), innerWidth - w - 12), y = r.bottom + 8;
  if (y + h > innerHeight - 12) y = Math.max(12, r.top - h - 8);
  pop.style.left = x + "px"; pop.style.top = y + "px";
}
document.addEventListener("click", (e) => {
  const el = e.target.closest("[data-s]");
  if (el) { show(el); return; }
  if (!e.target.closest("#pop") || e.target.closest(".px")) pop.hidden = true;
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape") pop.hidden = true; });
addEventListener("scroll", () => { pop.hidden = true; }, { passive: true });
const gal = document.querySelector(".gal");
gal.querySelectorAll(".show button").forEach((b) => b.addEventListener("click", () => {
  gal.dataset.show = b.dataset.v;
  gal.querySelectorAll(".show button").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
  const sel = { all: ".t", core: ".t.core", ask: ".t.ask" }[b.dataset.v];
  gal.querySelectorAll(".gsec").forEach((s) => {
    let total = 0;
    s.querySelectorAll(".strip").forEach((st) => {
      const n = st.querySelectorAll(sel).length; total += n;
      st.querySelector(".sc").textContent = n; st.classList.toggle("none", !n);
    });
    const g = s.querySelector(".gcount"); if (g) g.textContent = total;
  });
}));
"""


def page() -> str:
    coins_css = "\n".join(f".k-{k} {{ --c: var(--c-{k}); --f: {FILLS[k]}; }}" for k in ORDER)
    zones_css = "\n".join(f'.z-{z} {{ --z: {ZONES[z]["color"]}; --zt: color-mix(in srgb, var(--z), #fff var(--lift)); }}' for z in ZK)
    css = CSS % {"light": LIGHT, "dark": DARK, "coins": coins_css, "zones": zones_css}
    js = JS % {"coins": json.dumps({k: [v[0], v[1]] for k, v in COINS.items()}, ensure_ascii=False)}
    body = header() + ladder() + zmap() + recipes() + gallery() + changes() + y2024() + repeats()
    foot = ('<footer>Дані: <code>.dev/.drafts/T398/data/</code> — cards.after.json (ціни), cards.before.json (різниця), hours.json (години рецензентів v6), '
            'legacy2024.json. Зібрано <code>build.py</code> з цієї теки; числа рахуються з даних при кожному запуску.</footer>')
    return f"""<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Монетки за номіналами #398</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=Manrope:wght@600;700;800&display=swap">
<style>{css}</style>
</head>
<body>
<div class="page">
{body}
{foot}
</div>
<div id="pop" hidden></div>
<script type="application/json" id="cards-data">{popover_data()}</script>
<script>{js}</script>
</body>
</html>
"""


OUT.write_text(page())
print(f"{OUT}: {N} cards, {len(heads)} family heads left out, {len(coinless)} without a coin")
