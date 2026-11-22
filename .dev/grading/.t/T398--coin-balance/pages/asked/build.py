"""T398 · the page «За запитом #398»: what the cards outside the core are, the way of a request, the map of them with the
audit's marks, the counts, what the audit found, the clusters, the opening queue, the questions. Read-only.
From the repository root:  build.py [--data DIR] [--out FILE]   (data — .dev/.drafts/T398/data, out — page.html here).
Every number comes from the data; an empty audit.json gives «аудит ще йде» states, a filled one brings them to life."""
import argparse
import difflib
import html
import json
import math
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, "app/api")
from grading import GOLD, SCALE, WOOD  # noqa: E402
from zones import ZONES  # noqa: E402

HERE = Path(__file__).parent
ap = argparse.ArgumentParser()
ap.add_argument("--data", default=".dev/.drafts/T398/data")
ap.add_argument("--out", default=str(HERE / "page.html"))
args = ap.parse_args()
D = Path(args.data)


def load(name, empty=None):
    p = D / name
    return json.loads(p.read_text()) if p.exists() and p.read_text().strip() else empty


before = {c["slug"]: c for c in load("cards.before.json")}
after = {c["slug"]: c for c in load("cards.after.json")}
hours = load("hours.json", {})
central = set(json.loads((D.parent / "prices.json").read_text())) if (D.parent / "prices.json").exists() else set()  # T398's central price decisions
audit = load("audit.json", {}) or {}
reviews = dict(audit.get("reviews") or {})
clusters = audit.get("clusters") or []
questions = audit.get("questions") or []

COINS = ["wood", "tin", "bronze", "silver", "gold", "crown"]
ICON = {"wood": "🌱", "tin": "📎", "bronze": "🥉", "silver": "🥈", "gold": "🥇", "crown": "👑", "": "∅"}
COIN_NAME = {"wood": "деревʼяна", "tin": "оловʼяна", "bronze": "бронзова", "silver": "срібна", "gold": "золота", "crown": "корона"}
LAW = {"wood": "до пів години", "tin": "близько години", "bronze": "2–3 години", "silver": "5–6 годин", "gold": "10–12 годин", "crown": "20+ годин"}
LAW_H = {"wood": (0, 0.5), "tin": (0.75, 1.5), "bronze": (2, 3), "silver": (5, 6), "gold": (10, 12), "crown": (20, 24)}
LADDER_H = [0.4, 1, 2.5, 5.5, 11, 22]  # the middle of each coin's time, for the scale in the card's popup
# the audit's marks on a tile: key, glyph, words, chip class
MARKS = [("keep", "✓", "без змін", "ok"), ("edit", "✎", "опис уточнено", "info"), ("bound", "⇄", "названо межу з сусідом", "violet"),
         ("price", "💱", "змінено ціну", "warn"), ("merged", "⤵", "влито в іншу", "off"), ("quality", "⚑", "за запитом назавжди", "bad"),
         ("ask", "?", "питання тобі", "warn"), ("core", "★", "перейшла в основу", "ok"), ("wait", "·", "аудит ще не дійшов", "off")]
MARK = {k: (g, w, cls) for k, g, w, cls in MARKS}
# the audit's flags: the check of RULES.md it fails, a name and what it means
FLAGS = [("vague", 1, "нечітка", "ознаку не видно на гіфці чи в рядку коду"), ("elastic", 2, "гумова", "заглушка за 5 хв і система на 10 год під однією назвою"),
         ("overlap", 3, "перетин", "ту саму роботу можна заявити ще й іншою карткою"), ("price", 4, "ціна", "не за законом часу чи не як у сусіда"),
         ("small", 5, "замала", "не тягне на окрему картку"), ("big", 5, "завелика", "кілька фішок під однією назвою"),
         ("one-game", 6, "одна гра", "слова підходять лише одній грі"), ("quality", 7, "оцінка якості", "«цікавий», «гарний» — не перевірити однаково"),
         ("title", 8, "назва", "незрозуміла без сімʼї чи збігається з іншою")]
ACTIONS = [("keep", "лишити", "ok"), ("edit", "уточнити", "info"), ("merge", "влити", "warn"), ("archive", "в архів", "bad")]
VERDICTS = {"boundary": ("⇄ межа", "violet"), "merge": ("⤵ злиття", "warn"), "family": ("👪 сімʼя", "info"), "fine": ("✓ все гаразд", "ok")}
QUEUE = [  # the decided opening plan (T398) — what to open first and who asks for it; not catalog data
    ("Рендери", "попросять майже всі", None, ["GUI-рендер", "Консольний рендер"]),
    ("Параметр «Тривалість»", "попросять", 29, ["Тривалість"]),
    ("Snake", "обрали цю гру", 9, ["Автоматичний рух, ввід змінює напрям", "Гра пришвидшується", "Спавн у випадковій клітині",
                                   "Тіло-черга", "Зіткнення з власним тілом", "Заборона розвороту на 180°", "Хвіст / сегмент"]),
    ("Maze", "обрали цю гру", 9, ["Ключ і двері", "Туман війни"]),
    ("Sokoban", "обрали цю гру", 6, ["Штовхання", "Лічильник ходів", "Усі обʼєкти на цілях", "Один крок назад"]),
]
SHOW_TEXT = {"Рендери": "Обидві тепер мають лічильні ознаки — що має бути на екрані й у вводі, і межу з лабою 1. Тому їх можна відкрити всім: "
                        "зараховується однаково для всіх."}  # queue steps whose new descriptions are shown in place
GOLD_STORY = ["ai-minimax", "dungeon-generation", "maze-generation", "unique-puzzle-generation", "deadlock-detection", "realtime-ai"]
VC = {"boundary": "var(--violet)", "merge": "var(--warn)", "family": "var(--info)", "fine": "var(--ok)"}
UNSURE = ' <span class="chip warn">? питання</span>'
STUDENTS = 113  # on the course this term
MOCK = "Тіло-черга"  # the card in the pictures of a request's way


def esc(s) -> str:
    return html.escape(str(s or ""), quote=True)


def num(x) -> str:
    return f"{x:g}".replace(".", ",")


def plural(n, one, few, many) -> str:
    n = abs(int(n))
    return one if n % 10 == 1 and n % 100 != 11 else few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many


def w(c) -> float:
    return WOOD.get(c["coin"], 0) * (c.get("amount") or 1) if c and c.get("coin") else 0


def asked(cards) -> set:
    act = [c for c in cards.values() if c["status"] == "active"]
    heads = {c["parent"] for c in act if c["parent"]}
    return {c["slug"] for c in act if not c["core"] and c["slug"] not in heads}


A0, A1 = asked(before), asked(after)
U = A0 | A1
card = lambda s: after.get(s) or before.get(s)  # noqa: E731
patch, patch_of = {}, {}
for cl in clusters:
    for s, p in (cl.get("patches") or {}).items():
        patch.setdefault(s, p or {})
        patch_of.setdefault(s, cl.get("name", ""))


def review(s) -> dict:
    """The reviewer's verdict with the cluster's patch over it: clusters decide across categories, after the reviewers."""
    r, p = dict(reviews.get(s) or {}), patch.get(s) or {}
    if not p:
        return r
    if p.get("action") in ("merge", "archive") or (p.get("action") == "edit" and r.get("action", "keep") == "keep"):
        r["action"] = p["action"]
    for k in ("into", "description", "title", "coin"):
        if p.get(k):
            r[k] = p[k]
    if p.get("certainty") == "unsure":
        r["certainty"] = "unsure"
    r["cwhy"], r["cname"] = p.get("why", ""), patch_of[s]
    return r


in_cluster = {s for cl in clusters for s in cl.get("cards") or []}
bound = {s for cl in clusters if cl.get("verdict") == "boundary" for s in cl.get("cards") or []}
asked_q = {s for q in questions for s in q.get("cards") or []}
seen = set(reviews) | set(patch) | in_cluster
audited = bool(seen)
PRICE, TEXT = ("coin", "amount", "tiers", "max_count"), ("title", "description", "parent")


def changed(s, keys) -> bool:
    b, a = before.get(s), after.get(s)
    return bool(b and a) and any((b.get(k) or None) != (a.get(k) or None) for k in keys)


def central_price(s) -> bool:
    """A price set by T398's central decisions (prices.json, the repeats' steps), not by the audit."""
    return s in central or (changed(s, ("tiers", "max_count")) and not changed(s, ("coin",)))


def marks(s) -> list:
    b, a, r = before.get(s), after.get(s), review(s)
    sure = r.get("certainty") != "unsure"
    out = []
    if (b and a and b["status"] == "active" and a["status"] != "active") or (sure and r.get("action") in ("merge", "archive")):
        out.append("merged")
    if a and b and a["core"] and not b["core"]:
        out.append("core")
    if changed(s, TEXT) or (sure and r.get("action") == "edit" and (r.get("description") or r.get("title"))):
        out.append("edit")
    if s in bound:
        out.append("bound")
    if changed(s, PRICE) or (sure and r.get("coin") and r["coin"] != (b or a or {}).get("coin")):
        out.append("price")
    if "quality" in (r.get("flags") or []) and not changed(s, TEXT):  # a quality word left as it was: request-only for good
        out.append("quality")
    if not sure or s in asked_q:
        out.append("ask")
    return out or ["keep" if s in seen else "wait"]


TOK = re.compile(r"\s+|\S+\s*")  # a word with its trailing spaces: changed runs stay whole


def diff2(old: str, new: str):
    """Two texts with the changed words marked: (old with <del>, new with <ins>, how much changed 0…1)."""
    a, b = TOK.findall(old or ""), TOK.findall(new or "")
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    o, n = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        x, y = esc("".join(a[i1:i2])), esc("".join(b[j1:j2]))
        if op == "equal":
            o.append(x), n.append(y)
            continue
        o.append(f"<del>{x}</del>" if x.strip() else x)
        n.append(f"<ins>{y}</ins>" if y.strip() else y)
    return "".join(o), "".join(n), 1 - sm.ratio()


def zone_of(c):
    z = ZONES.get(c["zone"]) or {"title": c["zone"], "icon": "", "color": "#888", "subzones": {}}
    sub = z["subzones"].get(c["subzone"]) or (c["subzone"], "", "")
    return z, sub


def hx(h) -> float:
    """Where `h` hours sit on the coin ladder of the popup, % of its width."""
    if h is None:
        return -1
    h = max(h, 0.1)
    L = [math.log(x) for x in LADDER_H]
    lh = math.log(h)
    if lh <= L[0]:
        pos = max(-0.45, (lh - L[0]) / (L[1] - L[0]))
    elif lh >= L[-1]:
        pos = min(5.45, 5 + (lh - L[-1]) / (L[-1] - L[-2]))
    else:
        i = next(i for i in range(5) if L[i] <= lh <= L[i + 1])
        pos = i + (lh - L[i]) / (L[i + 1] - L[i])
    return round((pos + 0.5) / 6 * 100, 1)


def repeats(c) -> str:
    if c.get("tiers"):
        return "сходинки: " + " · ".join(f"{'далі' if n == 0 else f'до {n}'} ×{num(k)}" for n, k in c["tiers"])
    if c.get("max_count") not in (1, None):
        return "без межі повторів" if c["max_count"] == 0 else f"до {c['max_count']} разів"
    return ""


heads_after = {c["parent"] for c in after.values() if c["status"] == "active" and c["parent"]}


def family(c) -> str:
    p = c.get("parent")
    return (card(p) or {}).get("title", p) if p else ""


def info(s) -> dict:
    """What a tile's popup shows."""
    a, b, r = card(s), before.get(s) or card(s), review(s)
    z, sub = zone_of(a)
    d = {"t": a["title"], "zt": z["title"], "zi": z["icon"], "zc": z["color"], "st": sub[0], "si": sub[1], "c": a["coin"],
         "w": w(a), "h": hours.get(s), "hx": hx(hours.get(s)), "f": family(a), "core": a["core"], "m": marks(s), "law": LAW.get(a["coin"], "")}
    if b["coin"] != a["coin"]:
        d["c0"], d["w0"] = b["coin"], w(b)
    if b["title"] != a["title"]:
        d["t0"] = b["title"]
    if (rep := repeats(a)) or repeats(b):
        d["rep"], d["rep0"] = rep, (repeats(b) if repeats(b) != rep else "")
    if b["description"] != a["description"]:
        d["d0"], d["d1"], _ = diff2(b["description"], a["description"])
    else:
        d["d1"] = esc(a["description"])
        if r.get("certainty") == "unsure" and r.get("description") and r["description"].strip() != a["description"].strip():
            _, d["dp"], _ = diff2(a["description"], r["description"])
    if r:
        d["why"], d["fl"], d["act"], d["unsure"] = r.get("why", ""), r.get("flags") or [], r.get("action", ""), r.get("certainty") == "unsure"
        if r.get("cwhy"):
            d["cwhy"], d["cname"] = r["cwhy"], r.get("cname", "")
        if r.get("into"):
            d["into"] = (card(r["into"]) or {}).get("title", r["into"])
    if a["status"] != "active":
        d["gone"] = True
    if changed(s, PRICE) and central_price(s):
        d["cp"] = "центральне рішення про ціни T398"
    return d


def tile(s, z=False) -> str:
    """A card as a contour tile (за запитом) or a solid one with ★ (the core); `z` — a stripe of its category."""
    c = card(s)
    if not c:
        return f'<span class="tl ghost">«{esc(s)}» — нема в каталозі</span>'
    m = marks(s)
    zc = zone_of(c)[0]["color"]
    cls = " core" if c["core"] and c["status"] == "active" else ""
    cls += " gone" if c["status"] != "active" else ""
    cls += " z" if z else ""
    mk = "".join(f'<i class="mk {k if k in ("keep", "price") else MARK[k][2]}" title="{esc(MARK[k][1])}">{MARK[k][0]}</i>' for k in m if k != "wait")
    star = "<i class='st'>★</i>" if "core" in cls else ""
    return (f'<button type="button" class="tl{cls}" data-slug="{esc(s)}" data-coin="{esc(c["coin"])}" data-marks="{" ".join(m)}" '
            f'style="--cc:var(--c-{c["coin"] or "none"});--zc:{zc}"><i class="cn">{ICON.get(c["coin"], "∅")}</i>{star}<span>{esc(c["title"])}</span>{mk}</button>')


def by_title(title):
    """A card by its title in the plan: exact, then a substring, then the closest."""
    pool = [c for c in after.values() if c["status"] == "active"] + [c for c in after.values() if c["status"] != "active"]
    t = title.casefold()
    for test in (lambda c: c["title"].casefold() == t, lambda c: t in c["title"].casefold() or c["title"].casefold() in t):
        if hit := next((c for c in pool if test(c)), None):
            return hit["slug"]
    close = difflib.get_close_matches(title, [c["title"] for c in pool], n=1, cutoff=0.55)
    return next(c["slug"] for c in pool if c["title"] == close[0]) if close else None


# ── numbers ──────────────────────────────────────────────────────────────────────────────────────────────────────────
now = [after[s] for s in sorted(A1, key=lambda s: after[s]["order"] or 0)]
total = sum(w(c) for c in now)
n_coin = {k: sum(c["coin"] == k for c in now) for k in COINS}
core_rich = sum(c["coin"] in ("silver", "gold", "crown") for c in after.values() if c["status"] == "active" and c["core"])
fams = {}
for c in now:
    if c["parent"]:
        fams.setdefault(c["parent"], []).append(c["slug"])
TOP_WOOD = SCALE[-1][0]
mark_n = {k: sum(k in marks(s) for s in U) for k, *_ in MARKS}
used_marks = [k for k, *_ in MARKS if mark_n[k] or k not in ("core", "wait")]  # «core» and «wait» only when there are such
mentioned = U | in_cluster | asked_q | {x for s in U if (x := review(s).get("into"))}
queue = [(name, who, n, [(t, by_title(t)) for t in titles]) for name, who, n, titles in QUEUE]
mentioned |= {s for *_, cs in queue for _, s in cs if s}
mock = by_title(MOCK) or (now[0]["slug"] if now else None)
mentioned |= {mock} if mock else set()
DATA = {s: info(s) for s in sorted(mentioned) if card(s)}

CSS = """
:root {
  --bg: #f6f4f1; --surface: #ffffff; --ink: #1c2024; --muted: #5a6068; --line: #e3ded6;
  --accent: #c94f18; --accent-soft: #fbe8dd; --brown: #b85a18;
  --ok: #1d7448; --ok-soft: #e2f2e8; --warn: #96580a; --warn-soft: #f9eedb;
  --bad: #b3302a; --bad-soft: #f9e3e1; --info: #2d5aa6; --info-soft: #e6edf8; --violet: #6b3fb0; --violet-soft: #eee7f8;
  --code: #f1eee9; --scrim: rgba(20, 22, 25, 0.72);
  --c-wood: #2e7d32; --c-tin: #3f7fa6; --c-bronze: #a65f28; --c-silver: #a2abb2; --c-gold: #c18b00; --c-crown: #7b1fa2; --c-none: #9aa0a6;
  --zmix: 0%;
  --font-head: "Manrope", "Segoe UI", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b;
    --accent: #ff7f45; --accent-soft: #3a2418; --brown: #e0874a;
    --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14;
    --bad: #ff8277; --bad-soft: #3d1c1a; --info: #8fb3f0; --info-soft: #1b2638; --violet: #c3a6f5; --violet-soft: #2a2238;
    --code: #24282d; --scrim: rgba(8, 9, 10, 0.8); color-scheme: dark;
    --c-wood: #6cc070; --c-tin: #6fb0d8; --c-bronze: #dd9658; --c-silver: #d3d9dd; --c-gold: #f0c234; --c-crown: #cf8fe8; --c-none: #7d838a;
    --zmix: 38%;
  }
}
:root[data-theme="dark"] {
  --bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b;
  --accent: #ff7f45; --accent-soft: #3a2418; --brown: #e0874a;
  --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14;
  --bad: #ff8277; --bad-soft: #3d1c1a; --info: #8fb3f0; --info-soft: #1b2638; --violet: #c3a6f5; --violet-soft: #2a2238;
  --code: #24282d; --scrim: rgba(8, 9, 10, 0.8); color-scheme: dark;
  --c-wood: #6cc070; --c-tin: #6fb0d8; --c-bronze: #dd9658; --c-silver: #d3d9dd; --c-gold: #f0c234; --c-crown: #cf8fe8; --c-none: #7d838a;
  --zmix: 38%;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.6 var(--font-body); }
.page { max-width: 1120px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 28px 72px; }
h1, h2, h3, h4 { font-family: var(--font-head); text-wrap: balance; line-height: 1.25; }
h1 { font-size: clamp(1.7rem, 4vw, 2.4rem); margin: 0 0 6px; letter-spacing: -0.01em; }
h2 { font-size: 1.5rem; margin: 60px 0 6px; display: flex; gap: 12px; align-items: baseline; }
h3 { font-size: 1.12rem; margin: 28px 0 8px; }
h4 { font-size: 0.98rem; margin: 0 0 6px; }
p { margin: 0 0 10px; }
a { color: var(--accent); }
code { font-family: var(--font-mono); font-size: 0.86em; background: var(--code); padding: 0.05em 0.35em; border-radius: 4px; overflow-wrap: anywhere; }
.num { font-family: var(--font-mono); font-size: 0.9rem; color: var(--surface); background: var(--brown); border-radius: 6px; padding: 2px 9px; }
.sub { color: var(--muted); margin: 0 0 18px; }
.lead { color: var(--muted); max-width: 78ch; margin-bottom: 12px; }
.kicker { text-transform: uppercase; letter-spacing: 0.07em; font-size: 0.72rem; color: var(--muted); margin: 0 0 4px; font-weight: 600; }
.verdict { border: 1px solid var(--line); border-left: 5px solid var(--accent); background: var(--surface); border-radius: 10px; padding: 16px 20px; }
.verdict > p { font-size: 1.02rem; max-width: 84ch; }
.verdict ul { margin: 6px 0 0; padding-left: 20px; }
.verdict li { margin: 3px 0; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; margin: 16px 0 0; }
.tile { --tc: var(--ok); background: color-mix(in srgb, var(--tc) 13%, var(--surface)); border-radius: 10px; padding: 10px 14px; }
.tile b { display: block; font: 800 1.9rem/1.1 var(--font-head); color: var(--tc); font-variant-numeric: tabular-nums; }
.tile span { font-size: 0.86rem; }
.tile.wood { --tc: var(--c-wood); } .tile.gold { --tc: var(--c-gold); } .tile.fam { --tc: var(--info); } .tile.aud { --tc: var(--warn); } .tile.cards { --tc: var(--accent); }
nav.toc { margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.92rem; }
nav.toc a { text-decoration: none; border-bottom: 1px dashed currentColor; }
.chip { display: inline-block; font-size: 0.75rem; font-weight: 600; border-radius: 999px; padding: 1px 9px; white-space: nowrap; }
.chip.ok { background: var(--ok-soft); color: var(--ok); } .chip.warn { background: var(--warn-soft); color: var(--warn); }
.chip.bad { background: var(--bad-soft); color: var(--bad); } .chip.info { background: var(--info-soft); color: var(--info); }
.chip.off { background: var(--code); color: var(--muted); } .chip.violet { background: var(--violet-soft); color: var(--violet); }
.box { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px; min-width: 0; }
.scroll { overflow-x: auto; max-width: 100%; }
footer { margin-top: 56px; color: var(--muted); font-size: 0.85rem; border-top: 1px solid var(--line); padding-top: 12px; }
.zone, .tl, .zchips a, .zstrip a, .ex, .pop { --zk: color-mix(in srgb, var(--zc), #fff var(--zmix)); }

/* a card: contour — за запитом, solid with ★ — the core; the frame is its coin */
.tl { display: inline-flex; align-items: center; gap: 4px; max-width: 100%; font: 500 0.78rem/1.25 var(--font-body); color: var(--ink);
  background: var(--surface); border: 1.5px solid var(--cc); border-radius: 7px; padding: 3px 7px 3px 5px; cursor: pointer; text-align: left; }
.tl > span { min-width: 0; overflow-wrap: anywhere; }
.tl .cn, .tl .st { font-style: normal; font-size: 0.86em; }
.tl .st { color: var(--cc); font-weight: 800; }
.tl:hover { background: color-mix(in srgb, var(--cc) 14%, var(--surface)); }
.tl:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.tl.core { background: color-mix(in srgb, var(--cc) 26%, var(--surface)); }
.tl.gone { border-style: dashed; opacity: 0.6; }
.tl.gone > span { text-decoration: line-through; }
.tl.z { border-left: 5px solid var(--zk); }
.tl.dim { opacity: 0.16; }
.tl.ghost { border: 1.5px dashed var(--line); color: var(--muted); cursor: default; }
.mk { font-style: normal; font-size: 0.7rem; font-weight: 700; border-radius: 999px; min-width: 1.15rem; height: 1.15rem; display: inline-grid; place-items: center; padding: 0 3px; line-height: 1; }
.mk.ok { background: var(--ok-soft); color: var(--ok); } .mk.info { background: var(--info-soft); color: var(--info); }
.mk.violet { background: var(--violet-soft); color: var(--violet); } .mk.warn { background: var(--warn-soft); color: var(--warn); }
.mk.off { background: var(--code); color: var(--muted); } .mk.bad { background: var(--bad-soft); color: var(--bad); }
.mk.price { background: #f6e3a6; }
.mk.keep { background: none; color: var(--ok); opacity: 0.75; min-width: 0.8rem; padding: 0; }
.tls { display: flex; flex-wrap: wrap; gap: 5px; }
.coinkey { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 0.82rem; color: var(--muted); margin: 8px 0 0; }
.coinkey span { display: inline-flex; align-items: center; gap: 5px; }
.coinkey i { display: inline-block; width: 16px; height: 12px; border-radius: 4px; border: 2px solid var(--cc); }
.coinkey i.solid { background: color-mix(in srgb, var(--cc) 26%, var(--surface)); }

/* 2 · the way of a request */
.flow { list-style: none; padding: 0; margin: 18px 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 30px; }
.flow > li { position: relative; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 12px 14px; display: flex; flex-direction: column; gap: 8px; min-width: 0; }
.flow > li:not(:last-child)::after { content: "→"; position: absolute; right: -25px; top: 46%; font: 800 1.35rem var(--font-head); color: var(--accent); }
.flow > li.end { border-color: var(--ok); background: color-mix(in srgb, var(--ok) 8%, var(--surface)); }
.flow > li.teach { border-color: var(--warn); }
.flow .n { width: 26px; height: 26px; border-radius: 50%; background: var(--brown); color: var(--surface); display: grid; place-items: center; font: 700 0.85rem var(--font-mono); flex: none; }
.flow header { display: flex; gap: 8px; align-items: center; }
.flow h4 { margin: 0; font-size: 0.93rem; }
.flow p { font-size: 0.8rem; color: var(--muted); margin: 0; line-height: 1.4; }
.who-tag { font: 700 0.66rem var(--font-head); text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
.mcard { border: 1.5px solid var(--cc); border-radius: 9px; padding: 7px 8px; display: flex; gap: 6px; align-items: center; font-size: 0.8rem; background: var(--surface); }
.mcard.pale { opacity: 0.5; border-style: dashed; }
.mcard b { font-weight: 600; flex: 1; min-width: 0; }
.plus { width: 22px; height: 22px; border-radius: 6px; background: var(--accent); color: #fff; display: grid; place-items: center; font-weight: 800; flex: none; box-shadow: 0 0 0 3px var(--accent-soft); }
.minput { border: 1px solid var(--line); border-radius: 7px; padding: 6px 8px; font-size: 0.78rem; font-style: italic; background: var(--code); line-height: 1.35; }
.minput small { display: block; font-style: normal; color: var(--ok); font-weight: 600; margin-top: 3px; }
.qchip { font: 700 0.66rem var(--font-body); background: var(--warn-soft); color: var(--warn); border-radius: 999px; padding: 1px 7px; }
.wal { display: flex; justify-content: space-between; align-items: baseline; gap: 6px; font-size: 0.8rem; border-radius: 7px; padding: 4px 8px; background: var(--code); }
.wal b { font-family: var(--font-mono); }
.wal.ok { background: var(--ok-soft); color: var(--ok); }
.abtn { display: flex; flex-direction: column; gap: 4px; }
.abtn span { font-size: 0.74rem; font-weight: 600; border-radius: 6px; padding: 3px 8px; border: 1px solid var(--line); line-height: 1.3; }
.abtn .a1 { background: var(--ok); color: var(--surface); border-color: var(--ok); }
.abtn .a2 { color: var(--ok); border-color: var(--ok); }
.abtn .a3 { color: var(--bad); border-color: var(--bad); }
.three { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 12px; margin: 10px 0 0; }
.three .box { display: grid; grid-template-columns: 2.2rem 1fr; gap: 2px 10px; align-items: start; }
.three .box > i { font-style: normal; font-size: 1.6rem; line-height: 1.2; grid-row: span 2; }
.three h4 { margin: 0; }
.three p { margin: 0; font-size: 0.88rem; color: var(--muted); }

/* 3 · the map */
.zstrip { display: flex; height: 30px; border-radius: 8px; overflow: hidden; margin: 12px 0 6px; gap: 2px; }
.zstrip a { background: var(--zc); flex: var(--n) 1 0; min-width: 0; color: #fff; font: 700 0.78rem var(--font-head); display: grid; place-items: center; text-decoration: none; overflow: hidden; white-space: nowrap; }
.zchips { display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 0.86rem; margin: 0 0 6px; }
.zchips a { color: var(--ink); text-decoration: none; display: inline-flex; align-items: center; gap: 6px; }
.zchips a i { width: 11px; height: 11px; border-radius: 3px; background: var(--zk); display: inline-block; }
.zchips small { color: var(--muted); font-family: var(--font-mono); }
.filters { position: sticky; top: 0; z-index: 5; background: color-mix(in srgb, var(--bg) 93%, transparent); backdrop-filter: blur(6px); padding: 10px 0 8px; display: grid; gap: 6px; border-bottom: 1px solid var(--line); }
.frow { display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }
.frow > b { font: 700 0.76rem var(--font-head); color: var(--muted); width: 5.4rem; text-transform: uppercase; letter-spacing: 0.05em; }
button.f { font: 600 0.78rem var(--font-body); border: 1px solid var(--line); background: var(--surface); color: var(--ink); border-radius: 999px; padding: 2px 10px; cursor: pointer; }
button.f.on { border-color: var(--accent); background: var(--accent-soft); color: var(--accent); }
button.f small { color: var(--muted); font-family: var(--font-mono); margin-left: 3px; }
button.f.nil { opacity: 0.5; border-style: dashed; }
button.f:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
#shown { font-size: 0.8rem; color: var(--muted); }
.pending { display: flex; gap: 12px; align-items: center; border: 1.5px dashed var(--warn); background: var(--warn-soft); border-radius: 12px; padding: 10px 16px; margin: 12px 0; font-size: 0.9rem; }
.pending > i { font-style: normal; font-size: 1.5rem; }
.zone { background: var(--surface); border: 1px solid var(--line); border-top: 5px solid var(--zk); border-radius: 12px; padding: 12px 16px 12px; margin: 16px 0; }
.zone > header { display: flex; flex-wrap: wrap; gap: 4px 14px; align-items: center; }
.zone h3 { margin: 0; color: var(--zk); font-size: 1.3rem; }
.zone .zn { color: var(--muted); font-size: 0.86rem; }
.zone .zm { display: flex; flex-wrap: wrap; gap: 4px; }
.cbar { display: flex; height: 10px; border-radius: 5px; overflow: hidden; flex: 1 1 140px; max-width: 320px; margin-left: auto; gap: 1px; }
.cbar i { background: var(--cc); }
.subs { columns: 2 330px; column-gap: 26px; margin-top: 6px; }
.sz { break-inside: avoid; padding: 9px 0 7px; border-top: 1px dashed var(--line); }
.sz h4 { font-size: 0.86rem; margin: 0 0 6px; color: var(--ink); display: flex; gap: 6px; align-items: baseline; }
.sz h4 small { color: var(--muted); font: 600 0.78rem var(--font-mono); }
.fbox { border: 1px dashed color-mix(in srgb, var(--zk) 60%, var(--line)); border-radius: 9px; padding: 4px 7px 7px; margin-top: 7px; }
.fbox > b { display: block; font-size: 0.72rem; color: var(--zk); margin-bottom: 4px; }

/* the popup */
.scrim { position: fixed; inset: 0; background: var(--scrim); z-index: 40; display: grid; place-items: center; padding: 16px; }
.scrim[hidden] { display: none; }
.pop { background: var(--surface); color: var(--ink); border-radius: 14px; width: min(620px, 100%); max-height: calc(100vh - 32px); overflow: auto; padding: 14px 20px 18px; border-top: 6px solid var(--zk); box-shadow: 0 18px 50px rgba(0, 0, 0, 0.35); }
.pop header { display: flex; gap: 10px; align-items: flex-start; }
.pop h3 { margin: 0; flex: 1; font-size: 1.25rem; }
.pop .x { border: 0; background: var(--code); color: var(--ink); border-radius: 8px; width: 32px; height: 32px; font-size: 1.2rem; cursor: pointer; flex: none; }
.pop .pm { display: flex; flex-wrap: wrap; gap: 5px; margin: 6px 0 10px; }
.prow { display: grid; grid-template-columns: 4.6rem 1fr; gap: 4px 10px; font-size: 0.88rem; margin: 6px 0; align-items: baseline; }
.prow > b { color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; }
.cb { display: inline-block; border: 1.5px solid var(--cc); border-radius: 999px; padding: 0 9px; font-weight: 600; font-size: 0.84rem; white-space: nowrap; }
.lad { position: relative; display: grid; grid-template-columns: repeat(6, 1fr); gap: 2px; margin: 6px 0 2px; }
.lad span { text-align: center; font-size: 0.8rem; padding: 3px 0 2px; border-radius: 5px; background: color-mix(in srgb, var(--cc) 12%, var(--surface)); border-bottom: 3px solid color-mix(in srgb, var(--cc) 40%, transparent); }
.lad span.on { background: color-mix(in srgb, var(--cc) 30%, var(--surface)); border-bottom-color: var(--cc); font-weight: 700; }
.lad small { display: block; font-size: 0.62rem; color: var(--muted); }
.lad .hm { position: absolute; top: -7px; width: 0; height: 0; border-left: 7px solid transparent; border-right: 7px solid transparent; border-top: 9px solid var(--ink); transform: translateX(-50%); }
.txt { font-size: 0.88rem; line-height: 1.55; border-radius: 8px; padding: 8px 12px; margin: 8px 0 0; background: var(--code); border-left: 4px solid var(--line); }
.txt > b { display: block; font: 700 0.68rem var(--font-head); text-transform: uppercase; letter-spacing: 0.07em; color: var(--muted); margin-bottom: 2px; }
.txt.was { border-left-color: var(--bad); } .txt.now { border-left-color: var(--ok); } .txt.prop { border-left-color: var(--warn); }
del { background: color-mix(in srgb, var(--bad) 20%, transparent); color: var(--bad); border-radius: 3px; }
ins { background: color-mix(in srgb, var(--ok) 22%, transparent); color: var(--ok); text-decoration: none; border-radius: 3px; font-weight: 600; }
.pwhy { font-size: 0.88rem; margin: 10px 0 0; }
.pwhy > b { color: var(--muted); margin-right: 6px; }

/* 4 · counts */
table.mx { border-collapse: separate; border-spacing: 0; width: 100%; min-width: 660px; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; overflow: hidden; font-variant-numeric: tabular-nums; }
.mx th, .mx td { padding: 6px 8px; text-align: center; border-bottom: 1px solid var(--line); vertical-align: middle; }
.mx thead th { font: 700 0.8rem var(--font-head); background: var(--code); }
.mx thead th small { display: block; font: 600 0.68rem var(--font-mono); color: var(--muted); }
.mx tbody th { text-align: left; white-space: nowrap; font: 700 0.88rem var(--font-head); color: var(--zk); }
.mx tbody th i { font-style: normal; margin-right: 4px; }
.mx tfoot td, .mx tfoot th { background: var(--code); font: 700 0.84rem var(--font-mono); border-bottom: 0; }
.mx tfoot th { text-align: left; font-family: var(--font-head); }
.mx td.t { font: 700 0.95rem var(--font-mono); }
.mx td.wcol { text-align: left; min-width: 150px; }
.bub { display: inline-grid; place-items: center; width: var(--d); height: var(--d); border-radius: 50%; background: var(--cc); color: #fff; font: 700 0.76rem var(--font-mono); text-shadow: 0 0 3px rgba(0, 0, 0, 0.55); }
.zero { color: var(--line); }
.bub.silver, .bub.gold, .wstack i.silver, .wstack i.gold { color: #1c2024; text-shadow: none; }
.wb2 { display: flex; align-items: center; gap: 8px; font: 600 0.84rem var(--font-mono); }
.wb2 i { display: block; height: 10px; border-radius: 5px; background: var(--zk); }
.mx tr > * { --zk: color-mix(in srgb, var(--zc, var(--muted)), #fff var(--zmix)); }
.wstack { display: flex; height: 34px; border-radius: 9px; overflow: hidden; gap: 2px; margin: 14px 0 6px; }
.wstack i { background: var(--cc); display: grid; place-items: center; color: #fff; font: 700 0.78rem var(--font-mono); font-style: normal; text-shadow: 0 0 3px rgba(0, 0, 0, 0.55); overflow: hidden; white-space: nowrap; min-width: 0; }
.wkey { display: flex; flex-wrap: wrap; gap: 4px 18px; font-size: 0.84rem; }
.wkey span b { font-family: var(--font-mono); }
.exp { display: grid; gap: 4px; margin: 10px 0; }
.ex { display: grid; grid-template-columns: minmax(0, 17rem) minmax(0, 7.5rem) minmax(0, 1fr) 9rem; gap: 12px; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: 9px; padding: 4px 10px; }
.ex .zl { font-size: 0.78rem; color: var(--zk); font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ex .hv { font: 600 0.8rem var(--font-mono); text-align: right; color: var(--muted); white-space: nowrap; }
.ex.axis { background: transparent; border-color: transparent; padding-block: 0; }
.ex.axis .hb { background: transparent; height: 16px; }
.ex.axis .hb span { position: absolute; transform: translateX(-50%); white-space: nowrap; font: 600 0.68rem var(--font-mono); color: var(--muted); }
.hb { position: relative; height: 14px; background: var(--code); border-radius: 7px; }
.hb .band { position: absolute; top: 0; bottom: 0; background: color-mix(in srgb, var(--cc) 38%, transparent); border-radius: 7px; }
.hb .dot { position: absolute; top: 50%; width: 13px; height: 13px; border-radius: 50%; background: var(--cc); border: 2px solid var(--surface); transform: translate(-50%, -50%); box-shadow: 0 0 0 1px var(--cc); }
.hb .was { position: absolute; top: 50%; width: 9px; height: 9px; border-radius: 50%; border: 2px dashed var(--muted); transform: translate(-50%, -50%); }
.exh { font: 700 0.9rem var(--font-head); margin: 16px 0 4px; display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }
.exh small { font: 400 0.82rem var(--font-body); color: var(--muted); }

/* 5 · what the audit found */
.fls { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 6px 16px; }
.fl { display: grid; grid-template-columns: 2.1rem minmax(0, 19rem) minmax(0, 1fr) 2.8rem; gap: 4px 12px; align-items: center; padding: 6px 0; border-bottom: 1px dashed var(--line); }
.fl:last-child { border-bottom: 0; }
.fl .cno { font: 700 0.78rem var(--font-mono); background: var(--code); border-radius: 6px; text-align: center; padding: 2px 0; color: var(--muted); }
.fl b { font-family: var(--font-head); font-size: 0.92rem; }
.fl small { display: block; color: var(--muted); font-size: 0.78rem; line-height: 1.3; }
.fl .bar { height: 16px; background: var(--code); border-radius: 8px; overflow: hidden; }
.fl .bar i { display: block; height: 100%; background: var(--accent); border-radius: 8px; }
.fl .v { font: 700 1rem var(--font-mono); text-align: right; }
.fls.off .bar i { background: var(--line); }
.fls.off .v { color: var(--muted); }
.acts { display: flex; height: 30px; border-radius: 8px; overflow: hidden; gap: 2px; margin: 12px 0 4px; }
.acts i { min-width: 4.6rem; display: grid; place-items: center; font: 700 0.78rem var(--font-body); font-style: normal; overflow: hidden; white-space: nowrap; min-width: 0; }
.acts .ok { background: var(--ok-soft); color: var(--ok); } .acts .info { background: var(--info-soft); color: var(--info); }
.acts .warn { background: var(--warn-soft); color: var(--warn); } .acts .bad { background: var(--bad-soft); color: var(--bad); }
.bas { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(460px, 100%), 1fr)); gap: 14px; margin: 14px 0; }
.ba { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; min-width: 0; }
.ba header { display: flex; flex-wrap: wrap; gap: 6px 8px; align-items: center; }
.ba .why { font-size: 0.86rem; margin: 8px 0 0; }
.ba .why b { color: var(--muted); margin-right: 6px; }
.empty { border: 1.5px dashed var(--line); border-radius: 12px; padding: 22px 18px; text-align: center; color: var(--muted); background: var(--surface); margin: 12px 0; }
.empty > i { display: block; font-style: normal; font-size: 2rem; margin-bottom: 4px; }

/* 6 · clusters */
.cls { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 14px; margin: 14px 0; }
.cl { background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--vc); border-radius: 12px; padding: 12px 16px; min-width: 0; }
.cl header { display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; align-items: baseline; }
.cl h4 { margin: 0; }
.cl .tls { margin: 8px 0; }
.cl p { font-size: 0.86rem; margin: 0 0 4px; }
.cl p b { color: var(--muted); margin-right: 6px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; }

.fl .bar { position: relative; }
.fl .bar i { position: absolute; left: 0; top: 0; }
.fl .bar i.all { background: color-mix(in srgb, var(--accent) 28%, transparent); }
.fl .v small { display: block; font: 600 0.68rem var(--font-mono); color: var(--muted); }
.fl { grid-template-columns: 2.1rem minmax(0, 19rem) minmax(0, 1fr) 3.4rem; }
.goldbox { border: 2px solid var(--c-gold); background: color-mix(in srgb, var(--c-gold) 8%, var(--surface)); border-radius: 14px; padding: 6px 18px 14px; margin: 14px 0 6px; }
.goldbox h3 { margin: 10px 0 2px; }
.goldbox .lead { margin-bottom: 4px; }
.sumline { display: flex; flex-wrap: wrap; gap: 6px; }
.clist { display: grid; gap: 5px; margin: 10px 0; }
.clr { background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--vc); border-radius: 9px; min-width: 0; }
.clr > summary, .fineg > summary, .qd > summary { list-style: none; cursor: pointer; display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: center; padding: 6px 12px; }
.clr > summary::-webkit-details-marker, .fineg > summary::-webkit-details-marker, .qd > summary::-webkit-details-marker { display: none; }
.clr .chip { min-width: 6.2rem; text-align: center; }
.cln { font: 700 0.9rem var(--font-head); flex: 1 1 280px; min-width: 0; }
.clm { font-size: 0.78rem; color: var(--muted); white-space: nowrap; }
.zd { display: inline-flex; gap: 3px; }
.zd i { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
.car { color: var(--muted); font-size: 0.8rem; transition: transform 0.15s; }
details[open] > summary .car { transform: rotate(180deg); }
.clb { padding: 8px 14px 12px; border-top: 1px dashed var(--line); }
.clb .tls { margin-bottom: 8px; }
.clb p { font-size: 0.86rem; margin: 0 0 6px; }
.clb p b { color: var(--muted); margin-right: 6px; font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.04em; }
ul.pt { margin: 6px 0 0; padding-left: 18px; font-size: 0.8rem; color: var(--muted); }
ul.pt li { margin: 2px 0; }
ul.pt b { color: var(--ink); font-weight: 600; }
.fineg { border: 1.5px dashed var(--ok); border-radius: 10px; margin: 10px 0; }
.fineg > .clist { padding: 0 10px 10px; margin: 0; }
.qgs { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(480px, 100%), 1fr)); gap: 14px; margin: 12px 0; align-items: start; }
.qg { background: var(--surface); border: 1px solid var(--line); border-top: 4px solid var(--warn); border-radius: 12px; padding: 10px 12px 8px; min-width: 0; }
.qg > h4 { margin: 0 0 6px; } .qg > h4 small { color: var(--muted); font-family: var(--font-mono); }
.qd { border-top: 1px dashed var(--line); }
.qd > summary { flex-wrap: nowrap; align-items: flex-start; padding: 7px 2px; }
.qn { font: 700 0.75rem var(--font-mono); background: var(--warn-soft); color: var(--warn); border-radius: 6px; padding: 1px 6px; flex: none; margin-top: 2px; }
.qt { flex: 1; min-width: 0; }
.qa { display: block; font-size: 0.86rem; line-height: 1.45; }
.qadv { display: block; font-size: 0.8rem; line-height: 1.4; color: var(--ok); background: var(--ok-soft); border-radius: 6px; padding: 2px 8px; margin-top: 4px; }
.qb { padding: 0 2px 10px 2.2rem; }
.qb ol { list-style: none; padding: 0; margin: 8px 0 0; display: grid; gap: 4px; }
.qb li { border: 1px solid var(--line); border-radius: 8px; padding: 4px 10px; font-size: 0.84rem; }
.qb li.adv { border-color: var(--ok); background: var(--ok-soft); }
.qb li.adv::after { content: "  ← порада"; color: var(--ok); font-weight: 700; font-size: 0.76rem; }
.ready { font-size: 0.84rem; color: var(--ok); font-weight: 600; margin: 10px 0 0; }
.stairs .txt { font-size: 0.82rem; }

/* 7 · the opening queue */
.stairs { list-style: none; padding: 0; margin: 16px 0; display: grid; gap: 10px; }
.stairs > li { margin-left: calc(var(--i) * 36px); display: grid; grid-template-columns: 3.2rem minmax(0, 1fr); background: var(--surface); border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
.stairs .sn { background: color-mix(in srgb, var(--brown) var(--a), var(--surface)); color: var(--surface); font: 800 1.5rem var(--font-head); display: grid; place-items: center; }
.stairs .sb { padding: 10px 14px 12px; min-width: 0; }
.stairs h4 { margin: 0; display: flex; flex-wrap: wrap; gap: 4px 12px; align-items: baseline; font-size: 1.02rem; }
.stairs h4 small { font: 600 0.82rem var(--font-mono); color: var(--muted); }
.who { display: flex; align-items: center; gap: 10px; font-size: 0.82rem; color: var(--muted); margin: 4px 0 8px; flex-wrap: wrap; }
.who .wb { flex: 0 1 240px; min-width: 120px; height: 8px; background: var(--code); border-radius: 4px; overflow: hidden; }
.who .wb i { display: block; height: 100%; background: var(--accent); border-radius: 4px; }
.stairs > li.next { border-style: dashed; background: transparent; }
.stairs > li.next .sn { color: var(--muted); background: transparent; }

/* 8 · questions */
.qs { display: grid; gap: 14px; margin: 14px 0; }
.q { background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--warn); border-radius: 12px; padding: 12px 16px; }
.q h4 { font-size: 1rem; margin: 2px 0 6px; }
.q ol { list-style: none; padding: 0; margin: 8px 0 0; display: grid; gap: 4px; }
.q li { border: 1px solid var(--line); border-radius: 8px; padding: 5px 10px; font-size: 0.88rem; }
.q li.adv { border-color: var(--ok); background: var(--ok-soft); }
.q li.adv::after { content: "  ← порада"; color: var(--ok); font-weight: 700; font-size: 0.78rem; }

@media (max-width: 960px) {
  .flow { grid-template-columns: 1fr; gap: 28px; }
  .flow > li:not(:last-child)::after { content: "↓"; right: auto; left: 50%; top: auto; bottom: -29px; transform: translateX(-50%); }
}
@media (max-width: 700px) {
  .ex { grid-template-columns: minmax(0, 1fr) 9rem; gap: 4px 10px; }
  .ex .zl { display: none; }
  .ex .hb { grid-column: 1 / -1; grid-row: 2; }
  .ex.axis .hb { grid-row: 1; }
  .fl { grid-template-columns: 2.1rem minmax(0, 1fr) 2.6rem; }
  .fl .bar { grid-column: 2 / 4; grid-row: 2; }
  .stairs > li { margin-left: calc(var(--i) * 8px); grid-template-columns: 2.4rem minmax(0, 1fr); }
  .prow { grid-template-columns: 1fr; gap: 2px; }
  .zone { padding: 10px 12px; }
  .cbar { margin-left: 0; flex-basis: 100%; max-width: none; }
  .filters { position: static; }
  .clr .chip { display: none; }
}
"""

JS = r"""
const E = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmt = (x) => String(Math.round(x * 100) / 100).replace(".", ",");
const $ = (s) => document.querySelector(s);
const st = { coin: "", mark: "" };
function apply() {
  let n = 0, all = 0;
  document.querySelectorAll(".map .tl[data-slug]").forEach((t) => {
    const ok = (!st.coin || t.dataset.coin === st.coin) && (!st.mark || t.dataset.marks.split(" ").includes(st.mark));
    t.classList.toggle("dim", !ok); n += ok; all++;
  });
  $("#shown").textContent = st.coin || st.mark ? `яскраві — ${n} з ${all}` : `усі ${all}`;
}
document.querySelectorAll("button.f").forEach((b) => b.addEventListener("click", () => {
  const k = b.dataset.k;
  st[k] = b.dataset.v && st[k] !== b.dataset.v ? b.dataset.v : "";
  document.querySelectorAll(`button.f[data-k="${k}"]`).forEach((x) => x.classList.toggle("on", x.dataset.v === st[k]));
  apply();
}));
const coin = (c, w) => `<span class="cb" style="--cc:var(--c-${c || "none"})">${COIN[c] || "∅"} ${CNAME[c] || "без монетки"} · ${fmt(w)} 🌱</span>`;
const scrim = $("#scrim"), pop = $("#pop");
let back = null;
function open(s) {
  const d = CARDS[s];
  if (!d) return;
  let h = `<header><h3>${E(d.t)}</h3><button type="button" class="x" aria-label="Закрити">×</button></header>`;
  h += `<p class="kicker">${E(d.zi)} ${E(d.zt)} › ${E(d.si)} ${E(d.st)}${d.f ? ` · сімʼя «${E(d.f)}»` : ""} · ${d.core ? "основа ★" : "за запитом"}${d.gone ? " · в архіві" : ""}</p>`;
  if (d.t0) h += `<p class="kicker">назва була: «${E(d.t0)}»</p>`;
  h += `<div class="pm">${d.m.map((k) => `<span class="chip ${MARKS[k][2]}">${MARKS[k][0]} ${MARKS[k][1]}</span>`).join("")}${(d.fl || []).map((f) => `<span class="chip off">${E(FLAGS[f] || f)}</span>`).join("")}</div>`;
  h += `<div class="prow"><b>ціна</b><span>${d.c0 ? `${coin(d.c0, d.w0)} → ` : ""}${coin(d.c, d.w)}${d.rep ? ` · ${E(d.rep)}` : ""}${d.rep0 ? ` (було: ${E(d.rep0)})` : ""}</span></div>`;
  if (d.h != null) {
    h += `<div class="prow"><b>години</b><span>≈ ${fmt(d.h)} год першокурсника — так оцінили рецензенти 9 днів тому. Закон для ${COIN[d.c] || "∅"}: ${E(d.law)}.</span></div>`;
    h += `<div class="lad">${LADDER.map(([c, t]) => `<span class="${c === d.c ? "on" : ""}" style="--cc:var(--c-${c})">${COIN[c]}<small>${t}</small></span>`).join("")}<i class="hm" style="left:${d.hx}%"></i></div>`;
  } else h += `<div class="prow"><b>години</b><span>оцінки годин нема</span></div>`;
  h += d.d0 ? `<div class="txt was"><b>було</b>${d.d0}</div><div class="txt now"><b>стало</b>${d.d1}</div>` : `<div class="txt"><b>опис</b>${d.d1}</div>`;
  if (d.dp) h += `<div class="txt prop"><b>пропозиція аудиту — чекає твого слова</b>${d.dp}</div>`;
  if (d.into) h += `<p class="pwhy"><b>⤵ куди</b>влито в «${E(d.into)}»</p>`;
  if (d.why) h += `<p class="pwhy"><b>чому</b>${E(d.why)}</p>`;
  if (d.cp) h += `<p class="pwhy"><b>💱 ціна</b>${E(d.cp)}</p>`;
  if (d.cwhy) h +=`<p class="pwhy"><b>скупчення</b>«${E(d.cname)}»: ${E(d.cwhy)}</p>`;
  pop.innerHTML = h;
  pop.style.setProperty("--zc", d.zc);
  back = document.activeElement;
  scrim.hidden = false;
  pop.querySelector(".x").focus();
}
function close() { scrim.hidden = true; if (back) back.focus(); }
document.addEventListener("click", (e) => {
  const t = e.target.closest(".tl[data-slug]");
  if (t) return open(t.dataset.slug);
  if (e.target === scrim || e.target.closest(".x")) close();
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !scrim.hidden) close(); });
apply();
"""


# ── sections ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def chip(k, n=None) -> str:
    g, words, cls = MARK[k]
    return f'<span class="chip {cls}">{g} {esc(words)}{f" · {n}" if n is not None else ""}</span>'


def head() -> str:
    gs = n_coin["gold"] + n_coin["crown"]
    was = f" · до аудиту {len(A0)}" if len(A0) != len(A1) else ""
    kids = sum(len(v) for v in fams.values())
    rich = (f"Усі {gs} 🥇 і {n_coin['silver']} 🥈 каталогу — тут: в основі дорожчих за 🥉 нема. Тому частину оцінки понад {GOLD['over']} "
            f"(її відкривають {GOLD['cards']} 🥇) студент дістане лише запитом.") if not core_rich else \
        f"Серед них {gs} 🥇 і {n_coin['silver']} 🥈; частину оцінки понад {GOLD['over']} відкривають {GOLD['cards']} 🥇."
    aud = (f"<b>{len(seen & U)}</b><span>з {len(U)} карток переглянув аудит</span>" if audited else
           "<b>⏳</b><span>аудит ще йде: вісім перевірок на кожну картку</span>")
    line = ""
    if audited:
        txt = [s for s in U if changed(s, TEXT)]
        rev = sum(reviews.get(s, {}).get("action") == "edit" for s in txt)
        pr = sum(changed(s, ("coin",)) and not central_price(s) for s in U)
        gone = sum("merged" in marks(s) for s in U)
        wait = sum(review(s).get("certainty") == "unsure" for s in U)
        nq = len(questions)
        line = (f"<li><b>Що зробив аудит:</b> переглянув {len(seen & U)} з {len(U)} карток за запитом; {len(txt)} отримали точніший опис "
                f"({rev} — від рецензентів категорій, {len(txt) - rev} — рішеннями {len(clusters)} скупчень між категоріями), "
                f"{pr} — нову ціну, {gone} {plural(gone, 'картку', 'картки', 'карток')} влито в іншу; "
                f"{wait} {plural(wait, 'рішення', 'рішення', 'рішень')} і {nq} {plural(nq, 'питання', 'питання', 'питань')} чекають тебе.</li>")
    return f"""
<header id="what">
  <p class="kicker">python-labs · T398 · баланс монеток · картки за запитом</p>
  <h1>За запитом #398</h1>
  <p class="sub">каталог після задачі (<code>cards.after.json</code>) · зібрано {date.today():%d.%m.%Y}</p>
  <div class="verdict">
    <p><b>За запитом — це картки, яких нема в основі.</b> Студент бачить їх блідими, додає у свою гру з одним реченням
    «що саме в моїй грі це робить», а монетка чекає твого слова: зарахувати цьому студентові або відкрити картку всім.
    Хаосу не буде: кожна картка має одне місце (категорія › підкатегорія) і ціну за законом часу, аудит перевіряє межі між ними,
    а черга відкриття вже вирішена.</p>
    <ul>
      {line}
      <li>{rich}</li>
      <li>Що побачать студенти — <a href="#map">мапа</a>; порядок у картках — <a href="#found">аудит</a> і <a href="#clusters">скупчення</a>;
      що відкрити першим — <a href="#queue">черга</a>.</li>
    </ul>
    <div class="tiles">
      <div class="tile cards"><b>{len(A1)}</b><span>карток за запитом{was}</span></div>
      <div class="tile wood"><b>{num(total)} 🌱</b><span>усі разом; на 100 треба {num(TOP_WOOD)} 🌱</span></div>
      <div class="tile gold"><b>🥇 {gs} · 🥈 {n_coin['silver']}</b><span>золотих і срібних; решта — 🥉 і дешевші</span></div>
      <div class="tile fam"><b>{len(fams)}</b><span>сімей — у них {kids} {plural(kids, 'картка', 'картки', 'карток')}-варіант{'' if kids == 1 else 'и' if 2 <= kids % 10 <= 4 and not 12 <= kids % 100 <= 14 else 'ів'}</span></div>
      <div class="tile aud">{aud}</div>
    </div>
  </div>
  <nav class="toc" aria-label="Зміст">
    <a href="#way">Шлях запиту</a><a href="#map">Мапа</a><a href="#counts">Скільки чого</a><a href="#found">Що знайшов аудит</a>
    <a href="#clusters">Скупчення</a><a href="#queue">Черга відкриття</a><a href="#ask">Питання</a>
  </nav>
</header>"""


def way() -> str:
    c = card(mock)
    cc, ic, val = c["coin"], ICON.get(c["coin"], "∅"), num(w(c))
    mc = f'style="--cc:var(--c-{cc})"'
    return f"""
<h2 id="way"><span class="num">1</span>Шлях запиту</h2>
<p class="lead">Пʼять кроків від блідої картки до монетки в гаманці. Приклад — «{esc(c['title'])}», {ic} {COIN_NAME.get(cc, '')}.</p>
<ol class="flow">
  <li><header><span class="n">1</span><h4>Бачить бліду картку</h4></header><span class="who-tag">студент · «Таски»</span>
    <div class="mcard pale" {mc}><span>{ic}</span><b>{esc(c['title'])}</b></div>
    <p>Картки за запитом стоять у каталозі поруч з основою, але бліді й контурні.</p></li>
  <li><header><span class="n">2</span><h4>«＋» і одне речення</h4></header><span class="who-tag">студент · своя гра</span>
    <div class="mcard" {mc}><span>{ic}</span><b>{esc(c['title'])}</b><span class="plus">＋</span></div>
    <div class="minput">«що саме в моїй грі це робить»<small>✓ від 20 знаків</small></div></li>
  <li><header><span class="n">3</span><h4>Стоїть у грі з міткою «запит»</h4></header><span class="who-tag">студент · гаманець</span>
    <div class="mcard" {mc}><span>{ic}</span><b>{esc(c['title'])}</b><span class="qchip">запит</span></div>
    <div class="wal"><span>заявлено</span><b>+{val} 🌱</b></div>
    <p>Монетка вже рахується в «заявлено» і в темпі.</p></li>
  <li class="teach"><header><span class="n">4</span><h4>Твоє слово на «Запитах»</h4></header><span class="who-tag">викладач · сторінка «Запити»</span>
    <div class="abtn"><span class="a1">✓ зарахувати — лише цьому студентові</span><span class="a2">★ Відкрити для всіх — картка йде в основу</span>
      <span class="a3">↩ повернути — з рядком, що виправити</span><span>⇢ перенести на іншу картку того ж типу</span></div></li>
  <li class="end"><header><span class="n">5</span><h4>Зараховано</h4></header><span class="who-tag">студент · гаманець</span>
    <div class="wal ok"><span>зараховано</span><b>+{val} 🌱</b></div>
    <p>Після «Відкрити для всіх» усі запити на картку стають звичайними заявками, а нові студенти заявляють її самі.</p></li>
</ol>
<div class="three">
  <div class="box"><i>💡</i><h4>Навіщо</h4><p>Ти бачиш, як студент розуміє картку, ще до того, як вона стане вільною. Те, що просять часто, відкриваєш усім одним кліком.</p></div>
  <div class="box"><i>🎓</i><h4>Що бачить студент</h4><p>Бліду картку з ціною; після «＋» — картку в грі з міткою «запит» і монетку в «заявлено»; далі — «зараховано» або твій рядок, що виправити.</p></div>
  <div class="box"><i>🧑‍🏫</i><h4>Що бачиш ти</h4><p>Сторінку «Запити»: картки з лічильником ігор, під кожною — речення студентів і чотири дії.</p></div>
</div>"""


def coinkey() -> str:
    parts = [f'<span><i style="--cc:var(--c-{k})"></i>{ICON[k]} {COIN_NAME[k]} · {WOOD[k]} 🌱</span>' for k in COINS if n_coin[k] or k != "crown"]
    return f'<div class="coinkey">{"".join(parts)}<span><i class="solid" style="--cc:var(--muted)"></i>суцільна з ★ — основа</span></div>'


def zone_blocks() -> str:
    out = []
    for zk, z in ZONES.items():
        cs = [card(s) for s in sorted(U) if card(s)["zone"] == zk]
        if not cs:
            continue
        live = [c for c in cs if c["slug"] in A1]
        subs = {}
        for c in cs:
            subs.setdefault(c["subzone"], []).append(c)
        rows = []
        for sk in list(z["subzones"]) + sorted(k for k in subs if k not in z["subzones"]):
            if sk not in subs:
                continue
            title, icon, _ = z["subzones"].get(sk, (sk, "", ""))
            items = sorted(subs[sk], key=lambda c: (-WOOD.get(c["coin"], 0), c["order"] or 0, c["title"]))
            solo = "".join(tile(c["slug"]) for c in items if not c["parent"])
            fam = {}
            for c in items:
                if c["parent"]:
                    fam.setdefault(c["parent"], []).append(c["slug"])
            fb = "".join(f'<div class="fbox"><b>сімʼя «{esc((card(p) or {}).get("title", p))}»</b><div class="tls">{"".join(tile(s) for s in ss)}</div></div>'
                         for p, ss in fam.items())
            n = sum(c["slug"] in A1 for c in items)
            rows.append(f'<div class="sz"><h4>{icon} {esc(title)} <small>{n}</small></h4><div class="tls">{solo}</div>{fb}</div>')
        bar = "".join(f'<i style="--cc:var(--c-{k});flex:{sum(c["coin"] == k for c in live)}" title="{ICON[k]} {sum(c["coin"] == k for c in live)}"></i>'
                      for k in COINS if any(c["coin"] == k for c in live))
        ms = [k for k, *_ in MARKS if k not in ("keep", "wait")]
        zm = "".join(chip(k, n) for k in ms if (n := sum(k in marks(c["slug"]) for c in cs)))
        nl = len(live)
        out.append(f"""<section class="zone" id="z-{zk}" style="--zc:{z['color']}">
  <header><h3>{z['icon']} {esc(z['title'])}</h3><span class="zn">{nl} {plural(nl, 'картка', 'картки', 'карток')} · {num(sum(w(c) for c in live))} 🌱</span>
  <span class="zm">{zm}</span><span class="cbar">{bar}</span></header>
  <div class="subs">{''.join(rows)}</div>
</section>""")
    return "\n".join(out)


def the_map() -> str:
    zs = [(zk, z, sum(card(s)["zone"] == zk for s in A1)) for zk, z in ZONES.items()]
    strip = "".join(f'<a href="#z-{zk}" style="--zc:{z["color"]};--n:{n}" title="{esc(z["title"])} · {n}">{z["icon"]} {n}</a>' for zk, z, n in zs if n)
    chips = "".join(f'<a href="#z-{zk}" style="--zc:{z["color"]}"><i></i>{esc(z["title"])} <small>{n}</small></a>' for zk, z, n in zs if n)
    cf = '<button type="button" class="f on" data-k="coin" data-v="">усі</button>' + "".join(
        f'<button type="button" class="f" data-k="coin" data-v="{k}">{ICON[k]} {COIN_NAME[k]}<small>{n_coin[k]}</small></button>' for k in COINS if n_coin[k])
    mf = '<button type="button" class="f on" data-k="mark" data-v="">усі</button>' + "".join(
        f'<button type="button" class="f{"" if mark_n[k] else " nil"}" data-k="mark" data-v="{k}"><b>{MARK[k][0]}</b> {esc(MARK[k][1])}<small>{mark_n[k]}</small></button>'
        for k in used_marks)
    pend = "" if audited else (f'<div class="pending"><i>⏳</i><span>Аудит ще йде: позначки ✓ ✎ ⇄ ⤵ ⚑ ? зʼявляться на плитках самі, коли він закінчиться. '
                               f'Уже видно 💱 — {mark_n["price"]} {plural(mark_n["price"], "картка", "картки", "карток")} з новою ціною за центральним рішенням.</span></div>')
    return f"""
<h2 id="map"><span class="num">2</span>Що чекає: мапа каталогу за запитом</h2>
<p class="lead">Плитка — картка: рамка і значок — монетка, блок — категорія, пунктир — сімʼя. Клік по плитці — опис, ціна, години й що змінив аудит.</p>
<div class="zstrip">{strip}</div>
<div class="zchips">{chips}</div>
{coinkey()}
{pend}
<div class="mapwrap">
  <div class="filters">
    <div class="frow"><b>монетка</b>{cf}</div>
    <div class="frow"><b>позначка</b>{mf}<span id="shown"></span></div>
  </div>
  <div class="map">{zone_blocks()}</div>
</div>"""


def counts() -> str:
    cols = [k for k in COINS if n_coin[k] or k != "crown"]
    cell = {(zk, k): sum(c["zone"] == zk and c["coin"] == k for c in now) for zk in ZONES for k in cols}
    big = max(cell.values() or [1]) or 1
    zw = {zk: sum(w(c) for c in now if c["zone"] == zk) for zk in ZONES}
    wmax = max(zw.values() or [1]) or 1
    rows = []
    for zk, z in ZONES.items():
        n = sum(c["zone"] == zk for c in now)
        if not n:
            continue
        tds = "".join(f'<td>{f"""<span class="bub {k}" style="--cc:var(--c-{k});--d:{18 + 30 * math.sqrt(v / big):.0f}px">{v}</span>""" if (v := cell[(zk, k)]) else "<span class=zero>·</span>"}</td>' for k in cols)
        rows.append(f'<tr style="--zc:{z["color"]}"><th><i>{z["icon"]}</i>{esc(z["title"])}</th>{tds}<td class="t">{n}</td>'
                    f'<td class="wcol"><span class="wb2"><i style="width:{zw[zk] / wmax * 100:.0f}px"></i>{num(zw[zk])}</span></td></tr>')
    head_ = "".join(f"<th>{ICON[k]}<small>{WOOD[k]} 🌱</small></th>" for k in cols)
    foot = "".join(f"<td>{n_coin[k]}</td>" for k in cols)
    footw = "".join(f"<td>{num(n_coin[k] * WOOD[k])}</td>" for k in cols)
    wsum = {k: sum(w(c) for c in now if c["coin"] == k) for k in cols}
    stack = "".join(f'<i class="{k}" style="--cc:var(--c-{k});flex:{wsum[k]} 1 0">{num(wsum[k])}</i>' for k in cols if wsum[k])
    wkey = "".join(f'<span>{ICON[k]} {n_coin[k]} × {WOOD[k]} = <b>{num(wsum[k])} 🌱</b> · {wsum[k] / total * 100:.0f}%</span>' for k in cols if wsum[k] and total)
    # the dear cards, by the hours of the reviewers against the coin's law
    dear = sorted((c for c in now if c["coin"] in ("crown", "gold", "silver")), key=lambda c: (-WOOD[c["coin"]], -(hours.get(c["slug"]) or 0), c["title"]))
    hmax = max([14] + [hours.get(c["slug"]) or 0 for c in dear])
    pct = lambda h: min(h, hmax) / hmax * 100  # noqa: E731
    ticks = list(range(0, int(hmax) + 1, 2))
    axis = "".join(f'<span style="left:{pct(t):.1f}%">{t}{" год" if t == ticks[-1] else ""}</span>' for t in ticks)
    groups = []
    for k in ("crown", "gold", "silver"):
        cs = [c for c in dear if c["coin"] == k]
        if not cs:
            continue
        lo, hi = LAW_H[k]
        lines = []
        for c in cs:
            z = zone_of(c)[0]
            h = hours.get(c["slug"])
            dot = f'<span class="dot" style="left:{pct(h):.1f}%"></span>' if h is not None else ""
            b = before.get(c["slug"])
            hint = f" · було {ICON[b['coin']]}" if b and b["coin"] != c["coin"] else ""
            lines.append(f'<div class="ex" style="--zc:{z["color"]};--cc:var(--c-{k})">{tile(c["slug"])}<span class="zl">{z["icon"]} {esc(z["title"])}</span>'
                         f'<div class="hb"><span class="band" style="left:{pct(lo):.1f}%;width:{pct(hi) - pct(lo):.1f}%"></span>{dot}</div>'
                         f'<span class="hv">{f"{num(h)} год" if h is not None else "—"}{hint}</span></div>')
        opens = f" Кожна з перших {GOLD['cards']} 🥇 відкриває чверть оцінки понад {GOLD['over']}." if k in ("gold", "crown") else ""
        groups.append(f'<p class="exh">{ICON[k]} {COIN_NAME[k].capitalize()} — {len(cs)} <small>закон: {LAW[k]} (смуга); крапка — години рецензентів.{opens}</small></p>'
                      f'<div class="exp"><div class="ex axis"><span></span><span class="zl"></span><div class="hb">{axis}</div><span></span></div>{"".join(lines)}</div>')
    return f"""
<h2 id="counts"><span class="num">3</span>Скільки чого</h2>
<p class="lead">Бульбашка — скільки карток цієї монетки в категорії. Праворуч — разом у картках і в 🌱.</p>
<div class="scroll"><table class="mx">
  <thead><tr><th></th>{head_}<th>карток</th><th>🌱</th></tr></thead>
  <tbody>{''.join(rows)}</tbody>
  <tfoot><tr><th>карток</th>{foot}<td>{len(now)}</td><td></td></tr><tr><th>🌱</th>{footw}<td></td><td>{num(total)}</td></tr></tfoot>
</table></div>
<p class="exh">Де лежать 🌱 <small>усі {num(total)} 🌱 за монетками</small></p>
<div class="wstack">{stack}</div>
<div class="wkey">{wkey}</div>
<h3>Дорогі картки поіменно</h3>
<p class="lead">Усі 🥇 і 🥈 за запитом. Смуга — час, якого вимагає закон для монетки, крапка — скільки годин дали рецензенти.</p>
{''.join(groups)}"""


def flag_name(f) -> str:
    return next((x[2] for x in FLAGS if x[0] == f), f)


def before_after(s, r, ch=None) -> str:
    """A card's description before and after, the changed words marked, and why."""
    o, n, c = diff2(before[s]["description"], after[s]["description"])
    fl = "".join(f'<span class="chip off">{esc(flag_name(f))}</span>' for f in r.get("flags") or [])
    why = "".join(f'<p class="why"><b>{lab}</b>{esc(t)}</p>' for lab, t in (("чому", r.get("why")), ("скупчення", r.get("cwhy"))) if t)
    return (f'<div class="ba"><header>{tile(s, z=True)}{fl}<span class="chip off">змінено {(ch if ch is not None else c) * 100:.0f}% слів</span></header>'
            f'<div class="txt was"><b>було</b>{o}</div><div class="txt now"><b>стало</b>{n}</div>{why}</div>')


def found() -> str:
    shown_in_queue = {s for name, _, _, cs in queue if name in SHOW_TEXT for _, s in cs if s}
    R = {s: review(s) for s in seen if s in U}
    fn = {k: sum(k in (r.get("flags") or []) for r in R.values()) for k, *_ in FLAGS}
    fa = {k: sum(k in (review(s).get("flags") or []) for s in seen) for k, *_ in FLAGS}
    top = max(fa.values() or [0]) or 1
    rows = "".join(f'<div class="fl"><span class="cno">{n}</span><span><b>{esc(name)}</b><small>{esc(what)}</small></span>'
                   f'<span class="bar"><i class="all" style="width:{fa[k] / top * 100:.0f}%"></i><i style="width:{fn[k] / top * 100:.0f}%"></i></span>'
                   f'<span class="v">{fn[k] if R else "—"}{f"<small>з {fa[k]}</small>" if R and fa[k] != fn[k] else ""}</span></div>'
                   for k, n, name, what in FLAGS)
    off = "" if R else " off"
    out = ["""
<h2 id="found"><span class="num">4</span>Що знайшов аудит</h2>
<p class="lead">Вісім перевірок на кожну картку (номер ліворуч). Яскравий стовпчик — картки за запитом, блідий — увесь каталог разом з основою.</p>"""]
    if not R:
        out.append('<div class="pending"><i>⏳</i><span>Аудит ще йде. Коли закінчиться, тут будуть лічильники, рішення і приклади «було → стало».</span></div>')
        out.append(f'<div class="fls{off}">{rows}</div>')
        return "".join(out)
    # the gold story first: the gold cards now ask for a real algorithm
    gold = [s for s in GOLD_STORY if s in before and s in after and before[s]["description"] != after[s]["description"]]
    more = sorted((s for s in A1 if after[s]["coin"] in ("gold", "crown") and s not in GOLD_STORY and before[s]["description"] != after[s]["description"]),
                  key=lambda s: after[s]["title"])
    if gold:
        tail = (f'<p class="exh">Ще {len(more)} 🥇 з новим описом <small>клік — було й стало</small></p><div class="tls">{"".join(tile(s, z=True) for s in more)}</div>'
                if more else "")
        out.append(f'<div class="goldbox"><h3>🥇 Золото тепер — справжній алгоритм</h3>'
                   f'<p class="lead">Раніше золоту картку можна було закрити підручниковою заготовкою за годину-дві. Тепер в описі — мінімум, '
                   f'що зараховується, і що не ця картка.</p><div class="bas">{"".join(before_after(s, review(s)) for s in gold)}</div>{tail}</div>')
    out.append(f'<p class="exh">Перевірки <small>скільки карток спіткнулось на кожній</small></p><div class="fls{off}">{rows}</div>')
    an = {k: sum(r.get("action", "keep") == k for r in R.values()) for k, *_ in ACTIONS}
    un = sum(r.get("certainty") == "unsure" for r in R.values())
    acts = "".join(f'<i class="{cls}" style="flex:{an[k]} 1 0" title="{esc(name)} {an[k]}">{esc(name)} {an[k]}</i>' for k, name, cls in ACTIONS if an[k])
    out.append(f'<p class="exh">Рішення <small>рецензентів і скупчень про {len(R)} {plural(len(R), "картку", "картки", "карток")} за запитом; '
               f'{un} з них — під питанням тобі</small></p><div class="acts">{acts}</div>')
    cand = []
    for s in R:
        if s in GOLD_STORY or s in shown_in_queue or s not in before or s not in after or before[s]["description"] == after[s]["description"]:
            continue
        ch = diff2(before[s]["description"], after[s]["description"])[2]
        cand.append((not ({"elastic", "overlap"} & set(R[s].get("flags") or [])), -ch, s, ch))
    pick = sorted(cand)[:12]
    if pick:
        out.append(f'<p class="exh">Було → стало <small>{len(pick)} найпоказовіших: гумові й з перетином, де опис змінився найбільше</small></p>'
                   f'<div class="bas">{"".join(before_after(s, R[s], ch) for *_, s, ch in pick)}</div>')
    return "".join(out)


def cl_row(cl) -> str:
    v = cl.get("verdict", "")
    label, cls = VERDICTS.get(v, (v, "off"))
    cs = [s for s in cl.get("cards") or [] if card(s)]
    zs = list(dict.fromkeys(card(s)["zone"] for s in cs))
    dots = "".join(f'<i style="background:{ZONES[z]["color"]}" title="{esc(ZONES[z]["title"])}"></i>' for z in zs if z in ZONES)
    n_ask = sum(s in U for s in cs)
    pt = "".join(f'<li><b>«{esc(card(s)["title"])}»</b>{UNSURE if p.get("certainty") == "unsure" else ""} — {esc(p.get("why"))}</li>'
                 for s, p in (cl.get("patches") or {}).items() if card(s))
    return (f'<details class="clr" style="--vc:{VC.get(v, "var(--line)")}"><summary><span class="chip {cls}">{esc(label)}</span>'
            f'<b class="cln">{esc(cl.get("name"))}</b><span class="clm">{len(cs)} {plural(len(cs), "картка", "картки", "карток")} · '
            f'{n_ask} за запитом</span><span class="zd">{dots}</span><span class="car">▾</span></summary>'
            f'<div class="clb"><div class="tls">{"".join(tile(s, z=True) for s in cs)}</div>'
            f'<p><b>проблема</b>{esc(cl.get("problem"))}</p><p><b>вирішено</b>{esc(cl.get("decision"))}</p>'
            f'{f"<ul class=pt>{pt}</ul>" if pt else ""}</div></details>')


def cluster_cards() -> str:
    head_ = """
<h2 id="clusters"><span class="num">5</span>Скупчення між категоріями</h2>
<p class="lead">Картки з різних категорій, що платять за схожу роботу. Рядок — одне скупчення; клік — картки, проблема й рішення.</p>"""
    if not clusters:
        return head_ + '<div class="empty"><i>⏳</i>Аудит ще йде: скупчення зʼявляться тут, коли рецензенти звірять сусідні категорії.</div>'
    order = {"merge": 0, "family": 1, "boundary": 2}
    live = sorted((cl for cl in clusters if cl.get("verdict") != "fine"), key=lambda cl: (order.get(cl.get("verdict"), 3), -len(cl.get("cards") or [])))
    fine = [cl for cl in clusters if cl.get("verdict") == "fine"]
    vn = {}
    for cl in clusters:
        vn[cl.get("verdict", "")] = vn.get(cl.get("verdict", ""), 0) + 1
    sumline = " ".join(f'<span class="chip big {VERDICTS.get(v, (v, "off"))[1]}">{esc(VERDICTS.get(v, (v,))[0])} · {n}</span>'
                       for v, n in sorted(vn.items(), key=lambda x: order.get(x[0], 3)))
    fine_html = (f'<details class="fineg"><summary><span class="chip ok">✓ перевірено: це різна робота · {len(fine)}</span>'
                 f'<span class="clm">межі вже є, нічого не міняли</span><span class="car">▾</span></summary>'
                 f'<div class="clist">{"".join(cl_row(cl) for cl in fine)}</div></details>') if fine else ""
    return head_ + f'<p class="sumline">{sumline}<span class="clm">колір смужки ліворуч — те саме</span></p><div class="clist">{"".join(cl_row(cl) for cl in live)}</div>{fine_html}'


def stairs() -> str:
    lis = []
    for i, (name, who, n, cs) in enumerate(queue):
        found_ = [s for _, s in cs if s]
        ts = "".join(tile(s) if s else f'<span class="tl ghost">«{esc(t)}» — не знайдено</span>' for t, s in cs)
        wsum = sum(w(card(s)) for s in found_)
        opened = sum(card(s)["core"] for s in found_)
        share = 96 if n is None else n / STUDENTS * 100
        op = f'<span class="chip ok">★ відкрито {opened} з {len(found_)}</span>' if opened else ""
        texts = ""
        if name in SHOW_TEXT:
            new = [s for s in found_ if s in before and before[s]["description"] != after[s]["description"]]
            texts = "".join(f'<div class="txt now"><b>«{esc(after[s]["title"])}» тепер</b>{esc(after[s]["description"])}</div>'
                            for s in new)
            if new and len(new) == len(found_):
                texts = f'<p class="ready">✓ {SHOW_TEXT[name]}</p>' + texts
        lis.append(f'<li style="--i:{i};--a:{100 - i * 9}%"><span class="sn">{i + 1}</span><div class="sb"><h4>{esc(name)} '
                   f'<small>{len(found_)} {plural(len(found_), "картка", "картки", "карток")} · {num(wsum)} 🌱</small>{op}</h4>'
                   f'<div class="who"><span class="wb"><i style="width:{share:.0f}%"></i></span>'
                   f'<span>{esc(who) if n is None else f"<b>{n}</b> із {STUDENTS} студентів {esc(who)}"}</span></div>'
                   f'<div class="tls">{ts}</div>{texts}</div></li>')
    k = len(queue)
    lis.append(f'<li class="next" style="--i:{k}"><span class="sn">{k + 1}</span><div class="sb"><h4>Далі — за лічильником</h4>'
               f'<div class="who">що частіше просять на сторінці «Запити», те й відкривати наступним</div></div></li>')
    return f"""
<h2 id="queue"><span class="num">6</span>Черга відкриття</h2>
<p class="lead">Вирішений план: що відкрити всім першим, бо попросять багато хто. Смужка — скільки студентів, плитки — картки з їхніми монетками.</p>
<ol class="stairs">{''.join(lis)}</ol>"""


def group_name(g: str) -> str:
    """A reviewer's group in words: «code-support» → «Код і супровід», «entities-a» → «Сутності · a»."""
    words = {k: z["title"] for k, z in ZONES.items()} | {"logic": "Логіка", "скупчення": "Скупчення між категоріями"}
    parts = g.split("-")
    if g in words:
        return words[g]
    if all(p in words or len(p) == 1 for p in parts):
        names = [words[p] for p in parts if p in words]
        tail = [p for p in parts if len(p) == 1]
        return " і ".join([names[0]] + [x.lower() for x in names[1:]]) + (f" · {tail[0]}" if tail else "")
    return g


def asks() -> str:
    head_ = '\n<h2 id="ask"><span class="num">7</span>Питання тобі</h2>\n'
    if not questions:
        return head_ + f'<div class="empty"><i>🙂</i>Питань поки нема{"" if audited else " — аудит ще йде"}.</div>'
    groups = {}
    for i, q in enumerate(questions, 1):
        groups.setdefault(str(q.get("group") or ""), []).append((i, q))
    boxes = []
    for g, qs in sorted(groups.items(), key=lambda x: (x[0] != "скупчення", x[0])):
        items = []
        for i, q in qs:
            adv = str(q.get("advice") or "").strip()
            options = [str(o).strip() for o in q.get("options") or []]
            hit = [o for o in options if adv and (o == adv or o.startswith((adv + " ", adv + "—")))]
            opts = "".join(f'<li class="{"adv" if o in hit else ""}">{esc(o)}</li>' for o in options)
            say = f'<span class="qadv">✓ {esc(hit[0])}</span>' if hit else (f'<span class="qadv">✓ порада: {esc(adv)}</span>' if adv else "")
            items.append(f'<details class="qd"><summary><span class="qn">{i}</span><span class="qt"><span class="qa">{esc(q.get("ask"))}</span>{say}</span>'
                         f'<span class="car">▾</span></summary><div class="qb"><div class="tls">{"".join(tile(s, z=True) for s in q.get("cards") or [])}</div>'
                         f'<ol>{opts}</ol></div></details>')
        boxes.append(f'<div class="qg"><h4>{esc(group_name(g))} <small>{len(qs)}</small></h4>{"".join(items)}</div>')
    na = sum(1 for q in questions if str(q.get("advice") or "").strip())
    return head_ + (f'<p class="lead">{len(questions)} {plural(len(questions), "питання", "питання", "питань")}, '
                    f'які аудит не вирішив сам. Зелене — порада ({na} з {len(questions)}). Клік — картки й усі варіанти.</p>'
                    f'<div class="qgs">{"".join(boxes)}</div>')


page = f"""<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>За запитом #398</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=Manrope:wght@600;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<div class="page">
{head()}
{way()}
{the_map()}
{counts()}
{found()}
{cluster_cards()}
{stairs()}
{asks()}
<footer>Дані: <code>.dev/.drafts/T398/data/</code> — <code>cards.before.json</code>, <code>cards.after.json</code>, <code>hours.json</code>, <code>audit.json</code>.
Назви категорій — <code>app/api/zones.py</code>, ціни й шкала — <code>app/api/grading.py</code>. Зібрано <code>pages/asked/build.py</code>.</footer>
</div>
<div id="scrim" class="scrim" hidden><div id="pop" class="pop" role="dialog" aria-modal="true" aria-label="Картка"></div></div>
<script>
const CARDS = {json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")};
const MARKS = {json.dumps(MARK, ensure_ascii=False)};
const COIN = {json.dumps(ICON, ensure_ascii=False)}, CNAME = {json.dumps(COIN_NAME, ensure_ascii=False)};
const FLAGS = {json.dumps({k: name for k, _, name, _ in FLAGS}, ensure_ascii=False)};
const LADDER = {json.dumps([[k, LAW[k].replace("години", "год").replace("годин", "год").replace("до пів год", "≤ ½ год").replace("близько год", "~1 год")] for k in COINS], ensure_ascii=False)};
{JS}
</script>
</body>
</html>
"""
Path(args.out).write_text(page)
print(f"{args.out}: {len(U)} cards on the map, audit {'in' if audited else 'pending'}, {len(page) // 1024} KB")
