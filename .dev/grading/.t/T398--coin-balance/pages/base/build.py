"""T398 · «База гри #398»: the core cards (`core: true`) as pictures — a treemap, the game page, the labs close up,
the simplest game, the etalons' coverage, what is rarely used, the audit's clusters, what changed.
Read-only: every number comes from .dev/.drafts/T398/data, data/catalog and app/api; writes page.html beside itself.
~/.venvs/python-labs/bin/python .dev/grading/.t/T398--coin-balance/pages/base/build.py"""
import difflib
import html
import json
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
DATA = ROOT / ".dev/.drafts/T398/data"
sys.path.insert(0, str(ROOT / "app/api"))
from grading import SCALE, WOOD, grade  # noqa: E402
from zones import ZONES, default_kind  # noqa: E402

load = lambda name: json.loads((DATA / name).read_text())  # noqa: E731
before = {c["slug"]: c for c in load("cards.before.json")}
after_list = load("cards.after.json")
after = {c["slug"]: c for c in after_list}
active = {s: c for s, c in after.items() if c["status"] == "active"}
hours, lad, audit = load("hours.json"), load("ladder.after.json"), load("audit.json")
games = {str(g["slug"]): g for g in yaml.safe_load((ROOT / "data/catalog/games.yaml").read_text())}
templates = {p.stem: yaml.safe_load(p.read_text()) for p in sorted((ROOT / "data/catalog/templates").glob("*.yaml"))}
STUDENTS = {"snake": 9, "maze": 9, "sokoban": 6, "pac-man": 5, "battle-city": 4, "2048": 3, "pvz-lite": 3, "paper-puzzles": 2,
            "chess": 2, "inertia": 2, "boulder-dash": 2, "minesweeper": 2, "bomberman": 2, "frogger": 1, "mined-out": 1,
            "lode-runner": 1}  # who picked which base game — given in PAGES.md, not in the catalog
SIMPLE = [  # «лабіринт із призами» from PAGES.md: (step, what, slugs)
    ("🗺️", "Поле", "властивості поля", ["grid-square", "view-top-down", "time-turn", "control-direct"]),
    ("👾", "Сутності", "типи сутностей і параметри", ["role-player", "role-static", "role-pickup", "role-enemy", "role-zone",
                                                     "stat-lives", "stat-value"]),
    ("🎲", "Правила", "таски", ["move-4dir", "impassable-cells", "item-pickup", "touch-death", "collect-all", "reach-exit",
                               "player-death", "event-points", "game-pause"]),
    ("🕹️", "Вікна", "типи вікон", ["main-menu", "game-screen", "end-screen"]),
]
COINS = {"wood": ("🌱", "деревʼяна"), "tin": ("📎", "оловʼяна"), "bronze": ("🥉", "бронзова"), "silver": ("🥈", "срібна"),
         "gold": ("🥇", "золота"), "crown": ("👑", "корона")}
GAP_EXAMPLES = ["item-pickup", "game-pause"]  # base cards every maze-like game has, yet few etalons claim them
ZONE_ORDER = ["field", "entities", "game-logic", "levels", "interface", "code", "support"]
LAB_RE = re.compile(r"^(Обов.язкове|Додаткове) в лабі (\d)")
esc = html.escape


# ---------- small helpers ----------

def w(c) -> float:
    return WOOD.get(c["coin"], 0) * float(c["amount"] or 0) if c and c["coin"] else 0


def num(x) -> str:
    x = round(float(x), 1)
    return str(int(x)) if x == int(x) else str(x).replace(".", ",")


def gr(x) -> str:
    g = grade(x)
    return "< 60" if g < 60 else f"{g:.1f}".replace(".", ",").replace(",0", "")


def pct(a, b) -> str:
    return f"{round(100 * a / b)}" if b else "0"


def plural(n, forms=("картка", "картки", "карток")) -> str:
    n = int(n)
    k = 0 if n % 10 == 1 and n % 100 != 11 else 1 if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else 2
    return f"{n} {forms[k]}"


def strip_md(s: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s or "")


def zone_key(c):
    z = c["zone"]
    subs = list(ZONES.get(z, {}).get("subzones", {}))
    return (ZONE_ORDER.index(z) if z in ZONE_ORDER else 99, subs.index(c["subzone"]) if c["subzone"] in subs else 99, c["order"] or 0)


def kind(c) -> str:
    return c["kind"] or default_kind(c["zone"], c["subzone"], c["tags"] or [])


def word(c) -> bool:  # the same test as ladder.py: a word of the description, not a task
    return bool(c["zone"] == "field" and c["opt"]) or c["subzone"] in ("roles", "params") or "window" in (c["tags"] or []) or c["kind"] == "window"


def lab_info(c):
    """(lab number, 'must' | 'extra', flags) of a lab card; (0, '', flags) for the rest."""
    tag = next((int(t[3:]) for t in c["tags"] or [] if t.startswith("lab") and t[3:].isdigit()), 0)
    m = LAB_RE.match(c["description"] or "")
    said = int(m.group(2)) if m else 0
    flags = []
    if c["zone"] == "code":
        if said and not tag:
            flags.append(f"опис каже «лаба {said}», а тегу lab{said} нема — ladder.py її не рахує")
        if tag and not said:
            flags.append(f"тег lab{tag}, а опис не починається з «Обовʼязкове / Додаткове в лабі {tag}»")
        if tag and said and tag != said:
            flags.append(f"тег lab{tag}, а опис каже «лаба {said}»")
    n = tag or said
    return n, ("must" if (c["description"] or "").startswith("Обов") else "extra") if n else "", flags


def zcolor(z) -> str:
    return f"var(--c-{z if z in ZONES else 'code'})"


def coin_chip(coin, was=None) -> str:
    if not coin:
        return '<span class="coin none" title="без монетки">—</span>'
    arrow = ""
    if was is not None and was != coin:
        up = WOOD.get(coin, 0) > WOOD.get(was, 0)
        arrow = (f'<span class="was {"up" if up else "down"}" title="було {COINS.get(was, ("—",))[0]}">'
                 f'{COINS[was][0] if was else "—"}<i>{"↑" if up else "↓"}</i></span>')
    return f'{arrow}<span class="coin c-{coin}" title="{COINS[coin][1]} · {WOOD[coin]} 🌱">{COINS[coin][0]}</span>'


# ---------- the core and its parts ----------

core = sorted((c for c in after_list if c["core"] and c["status"] == "active"), key=zone_key)
core_slugs = {c["slug"] for c in core}
heads = {c["parent"] for c in active.values() if c["parent"]}
LAB = {c["slug"]: lab_info(c) for c in after_list}
flags = {c["slug"]: LAB[c["slug"]][2] + (["без монетки — ціну уточнює викладач"] if not c["coin"] else []) for c in core}
code = [c for c in core if c["zone"] == "code"]
game = [c for c in core if c["zone"] != "code"]
W_ALL, W_CODE, W_GAME = sum(map(w, core)), sum(map(w, code)), sum(map(w, game))

SUB_KIND = {"roles": "role", "params": "stat"}
by_opt = {}
for c in active.values():
    if c["opt"]:
        by_opt.setdefault(("fieldopt" if c["zone"] == "field" else SUB_KIND.get(c["subzone"], ""), c["opt"]), c["slug"])


def ref(x):
    return x if isinstance(x, str) else x.get("slug", "")


def used(t: dict) -> set:  # copied from .dev/.drafts/T398/ladder.py (it runs on import)
    out = set()
    for k, v in (t.get("field") or {}).items():
        for one in v if isinstance(v, list) else [v]:
            if s := by_opt.get(("fieldopt", f"{k}:{one}")):
                out.add(s)
    for e in t.get("entities") or []:
        if s := by_opt.get(("role", e.get("role", ""))):
            out.add(s)
        for st in e.get("stats") or []:
            if s := by_opt.get(("stat", st.get("key", ""))):
                out.add(s)
        out |= {ref(x) for x in e.get("claims") or []}
    for part in ("windows", "levels", "rules"):
        for it in t.get(part) or []:
            out |= {it.get("task", "")} | {ref(x) for x in it.get("claims") or []}
    out |= {ref(x) for x in t.get("claims") or []}
    return {s for s in out if s in active}


USED = {g: used(t) for g, t in templates.items()}
G_ORDER = sorted(USED, key=lambda g: (-STUDENTS.get(g, 0), games.get(g, {}).get("title", g)))
N_ET = len(USED)
in_et = {s: [g for g in G_ORDER if s in USED[g]] for s in active}
gtitle = lambda g: str(games.get(g, {}).get("title", g))  # noqa: E731
gicon = lambda g: games.get(g, {}).get("icon", "🎮")  # noqa: E731

etalons = {e["game"]: e for e in lad["etalons"]}
shares = {g: e["core"] / e["all"] for g, e in etalons.items() if e["all"]}
P_MED = statistics.median(shares.values()) if shares else 0
rare_cut = 1
rare = [c for c in game if len(in_et[c["slug"]]) <= rare_cut]

lab_cards = {}  # lab number → list of code cards
for c in code:
    n, _, _ = LAB[c["slug"]]
    if n:
        lab_cards.setdefault(n, []).append(c)
lab_other = {}  # lab number → core cards of other zones with the lab's tag
for c in game:
    n = next((int(t[3:]) for t in c["tags"] or [] if t.startswith("lab") and t[3:].isdigit()), 0)
    if n:
        lab_other.setdefault(n, []).append(c)
lab_head = {n: active.get(f"lab{n}") for n in range(1, 6)}
code_rest = [c for c in code if not LAB[c["slug"]][0]]


def popup(c) -> str:
    """The card's popup, pre-rendered."""
    s, z = c["slug"], ZONES.get(c["zone"], {})
    sub = z.get("subzones", {}).get(c["subzone"], ("", ""))
    b = before.get(s)
    chips = [f'<span class="chip {"star" if c["core"] else "ask"}">{"★ основа" if c["core"] else "за запитом"}</span>']
    if c["coin"]:
        chips.append(f'<span class="chip coinchip c-{c["coin"]}">{COINS[c["coin"]][0]} {COINS[c["coin"]][1]} · {num(w(c))} 🌱</span>')
    else:
        chips.append('<span class="chip off">без монетки</span>')
    if b and b["coin"] != c["coin"]:
        chips.append(f'<span class="chip warn">було {COINS[b["coin"]][0] if b["coin"] else "—"} → стало {COINS[c["coin"]][0] if c["coin"] else "—"}</span>')
    if s in hours:
        h = hours[s]
        chips.append(f'<span class="chip info">⏱ {"≈ " + str(round(h * 60)) + " хв" if h < 1 else "≈ " + num(h) + " год"} · рецензенти</span>')
    n, mk, _ = LAB[s]
    if n and c["zone"] == "code":
        chips.append(f'<span class="chip off">лаба {n} · {"обовʼязкове" if mk == "must" else "додаткове"}</span>')
    if c["zone"] != "code":
        chips.append(f'<span class="chip off">в {len(in_et[s])} з {N_ET} еталонів</span>')
    et = "".join(f'<span title="{esc(gtitle(g))}">{gicon(g)}</span>' for g in in_et[s]) if c["zone"] != "code" else ""
    fl = "".join(f'<p class="flag">⚠ {esc(f)}</p>' for f in flags.get(s, []))
    return (f'<div class="pop-card" style="--c:{zcolor(c["zone"])}"><button class="x" aria-label="Закрити">×</button>'
            f'<p class="kicker">{z.get("icon", "")} {esc(z.get("title", c["zone"]))} · {sub[1]} {esc(sub[0])}</p>'
            f'<h4>{c["icon"] + " " if c["icon"] else ""}{esc(c["title"])}</h4><div class="pop-chips">{"".join(chips)}</div>'
            f'<p class="pop-d">{esc(strip_md(c["description"]))}</p>{f"<p class=pop-et>{et}</p>" if et else ""}{fl}</div>')


POPS = {}


def tile(c, cls="", lab_no=False, zone_mark=False, block=False, was=True) -> str:
    """A card tile: solid with ★ for the core, outlined for the rest; click opens the popup."""
    s = c["slug"]
    POPS[s] = popup(c)
    b = before.get(s)
    kind_cls = "core" if c["core"] else "ask"
    lab = f'<span class="labno">{LAB[s][0]}</span>' if lab_no and LAB[s][0] else ""
    zm = (f'<span class="zm" title="{esc(ZONES[c["zone"]]["title"])}">{ZONES[c["zone"]]["icon"]}</span>'
          if zone_mark and c["zone"] in ZONES else "")
    fl = '<span class="fl" title="дрібниця в даних">⚠</span>' if flags.get(s) else ""
    star = '<span class="star">★</span>' if c["core"] else ""
    icon = f'<span class="ic">{c["icon"]}</span>' if c["icon"] else ""
    return (f'<button type="button" class="ct {kind_cls} {cls}{" blk" if block else ""}" data-s="{esc(s)}" style="--c:{zcolor(c["zone"])}"'
            f' title="{esc(c["title"])}">{star}{lab}{zm}{icon}<span class="tt">{esc(c["title"])}</span>{fl}'
            f'{coin_chip(c["coin"], b["coin"] if b and was else None)}</button>')


# ---------- 2 · the treemap ----------

def leaf(name, cards, color, cls=""):
    return {"name": name, "cards": cards, "value": sum(map(w, cards)), "color": color, "cls": cls}


def group(name, kids, color, icon=""):
    kids = [k for k in kids if k["cards"] or k.get("kids")]
    return {"name": name, "kids": kids, "value": sum(k["value"] for k in kids), "color": color, "icon": icon,
            "cards": [c for k in kids for c in k["cards"]]}


def build_tree():
    code_kids = []
    for n in sorted(lab_cards):
        cs = sorted(lab_cards[n], key=lambda c: c["order"] or 0)
        title = f"Лаба {n}{'*' if lab_head[n] and '*' in lab_head[n]['title'] else ''}"
        code_kids.append(group(title, [leaf("обовʼязкове", [c for c in cs if LAB[c["slug"]][1] == "must"], zcolor("code"), "must"),
                                       leaf("додаткове", [c for c in cs if LAB[c["slug"]][1] == "extra"], zcolor("code"), "extra")], zcolor("code")))
    subs = ZONES["code"]["subzones"]
    rest = [leaf(subs[sz][0], [c for c in code_rest if c["subzone"] == sz], zcolor("code"), "soft") for sz in subs]
    code_kids.append(group("Інше про код", rest, zcolor("code")))
    words = [("Типи сутностей", lambda c: c["subzone"] == "roles", "entities"),
             ("Параметри", lambda c: c["subzone"] == "params", "entities"),
             ("Властивості поля", lambda c: c["zone"] == "field" and c["opt"], "field"),
             ("Типи вікон", lambda c: "window" in (c["tags"] or []) or c["kind"] == "window", "interface")]
    wl, seen = [], set()
    for name, test, z in words:
        cs = [c for c in game if word(c) and test(c) and c["slug"] not in seen]
        seen |= {c["slug"] for c in cs}
        wl.append(leaf(name, cs, zcolor(z)))
    tasks = [("Механіки", "mechanic"), ("Правила", "rule"), ("Рівні", "level"), ("Елементи вікон", "element"),
             ("Гра загалом", "game"), ("Про поле", "field")]
    tl = []
    for name, k in tasks:
        cs = [c for c in game if not word(c) and kind(c) == k]
        tally = {}
        for c in cs:
            tally[c["zone"]] = tally.get(c["zone"], 0) + w(c)
        tl.append(leaf(name, cs, zcolor(max(tally, key=tally.get)) if tally else zcolor("game-logic")))
    left = [c for c in game if c["slug"] not in {x["slug"] for lf in wl + tl for x in lf["cards"]}]
    if left:
        tl.append(leaf("Інше", left, zcolor("game-logic")))
    return group("", [group("Код", code_kids, zcolor("code"), "💻"),
                      group("Гра", [group("Слова опису", wl, "var(--ink)"), group("Таски", tl, "var(--ink)")], "var(--ink)", "🎮")], "")


def squarify(vals, x, y, wd, ht):
    if not vals:
        return []
    tot, out, i = sum(vals), [], 0
    areas = [v * wd * ht / tot for v in vals]

    def worst(row, side):
        s = sum(row)
        return max(max(side * side * r / (s * s), s * s / (side * side * r)) for r in row)

    while i < len(areas):
        side, row, j = min(wd, ht), [areas[i]], i + 1
        while j < len(areas) and worst(row + [areas[j]], side) <= worst(row, side):
            row.append(areas[j])
            j += 1
        s = sum(row)
        if wd >= ht:
            cw, yy = s / ht, y
            for a in row:
                out.append((x, yy, cw, a / cw))
                yy += a / cw
            x, wd = x + cw, wd - cw
        else:
            rh, xx = s / wd, x
            for a in row:
                out.append((xx, y, a / rh, rh))
                xx += a / rh
            y, ht = y + rh, ht - rh
        i = j
    return out


def treemap(root, W, H, cls) -> str:
    """Nested squarified treemap down to the cards: halves → groups → parts → one cell per card, area = 🌱."""
    parts = []

    def box(x, y, wd, ht, gap):
        return (f"left:{100 * (x + gap) / W:.3f}%;top:{100 * (y + gap) / H:.3f}%;"
                f"width:{100 * (wd - 2 * gap) / W:.3f}%;height:{100 * (ht - 2 * gap) / H:.3f}%")

    def rec(node, x, y, wd, ht, d):
        if "slug" in node:  # a card
            POPS[node["slug"]] = popup(node)
            parts.append(f'<div class="tm-c {node["_cls"]}" data-s="{esc(node["slug"])}" style="{box(x, y, wd, ht, 1)};--c:{zcolor(node["zone"])}"'
                         f' title="{esc(node["title"])} · {num(w(node))} 🌱"><span>{esc(node["title"])}</span></div>')
            return
        leafy = "kids" not in node
        kids = [dict(c, _cls=node.get("cls", "")) for c in node["cards"] if w(c) > 0] if leafy else [k for k in node["kids"] if k["value"] > 0]
        if not leafy and d >= 1:
            kids.sort(key=lambda k: -k["value"])
        cnt, v = len(node["cards"]), node["value"]
        tip = esc(f"{node['name']} · {plural(cnt)} · {num(v)} 🌱")
        if d == 1:
            parts.append(f'<div class="tm-n d1" style="{box(x, y, wd, ht, 3)};--c:{node["color"]}" title="{tip}"><div class="tm-h">'
                         f'<b>{node["icon"]} {esc(node["name"])}</b><small>{plural(cnt)} · {num(v)} 🌱 · {pct(v, W_ALL)} %</small></div></div>')
        elif d >= 2:
            parts.append(f'<div class="tm-n {"leaf " + node.get("cls", "") if leafy else "d2"}" style="{box(x, y, wd, ht, 2)};--c:{node["color"]}" '
                         f'title="{tip}"><div class="tm-h2"><b>{esc(node["name"])}</b> <small><span class="tm-cnt">{plural(cnt)} · </span>{num(v)} 🌱</small></div></div>')
        if not kids:
            return
        head = {1: 34}.get(d, 20 if d >= 2 else 0)
        pad = {0: 0, 1: 5}.get(d, 3)
        if leafy:
            kids.sort(key=lambda c: -w(c))
        rects = squarify([w(k) if leafy else k["value"] for k in kids], x + pad, y + head + pad, wd - 2 * pad, ht - head - 2 * pad)
        for k, r in zip(kids, rects):
            rec(k, *r, d + 1)

    rec(root, 0, 0, W, H, 0)
    return f'<div class="tm {cls}" style="aspect-ratio:{W}/{H}">{"".join(parts)}</div>'


# ---------- sections ----------

def head_html() -> str:
    coins = {}
    for c in core:
        coins[c["coin"]] = coins.get(c["coin"], 0) + 1
    gcoins = [k for k in COINS if any(c["coin"] == k for c in game)]
    S = sum(w(active[s]) for *_, ss in SIMPLE for s in ss if s in active)
    must = lad["labs"]["must"]
    nflags = sum(1 for f in flags.values() if f)
    seen = sum(1 for c in core if REVIEWS.get(c["slug"]))
    coins_txt = " і ".join(COINS[k][0] for k in gcoins)
    mix = "".join(f'<span class="mixseg c-{k}" style="flex:{coins.get(k, 0)}" title="{COINS[k][1]}: {coins.get(k, 0)}">'
                  f'{COINS[k][0]} {coins.get(k, 0)}</span>' for k in COINS if coins.get(k))
    if coins.get(""):
        mix += f'<span class="mixseg none" style="flex:{coins[""]}" title="без монетки">— {coins[""]}</span>'
    verdict = (f"<b>База — {plural(len(core))} на {num(W_ALL)} 🌱; заявлена вся, вона дає {gr(W_ALL)}.</b> "
               f"Код — {plural(len(code))} ({num(W_CODE)} 🌱), гра — {plural(len(game))} ({num(W_GAME)} 🌱); у грі лише {coins_txt}. "
               f"Найпростіша гра з самої бази — {num(S)} 🌱, з обовʼязковим лаб 1–4 це {gr(S + must)}. "
               f"Медіанній класичній грі база дає {round(100 * P_MED)} % монеток, решта — фірмові механіки. "
               f"Аудит переглянув {'усі ' if seen == len(core) else ''}{seen} і уточнив {plural(len(EDITED))} бази. "
               f"Рідкісних в еталонах карток гри — {len(rare)}, дрібниць у даних — {nflags}.")
    return f"""
<header>
  <p class="kicker">python-labs · T398 · каталог карток · основа</p>
  <h1>База гри #398</h1>
  <p class="sub">картки з <code>core: true</code> — те, що студент заявляє сам, без запиту · дані <code>cards.after.json</code> від
  {datetime.fromtimestamp((DATA / "cards.after.json").stat().st_mtime):%d.%m.%Y %H:%M} · зібрано {datetime.now():%d.%m.%Y %H:%M}</p>
  <div class="verdict"><p>{verdict}</p>
    <div class="tiles">
      <div class="tile"><b>{len(core)}</b><span>{plural(len(core)).split(" ", 1)[1]} бази{f" · {coins.get('', 0)} без монетки" if coins.get("") else ""}</span></div>
      <div class="tile"><b>{num(W_ALL)} 🌱</b><span>разом · це оцінка <b class="inl">{gr(W_ALL)}</b></span></div>
      <div class="tile split"><b><span style="color:var(--c-code)">{len(code)}</span> · <span style="color:var(--c-entities)">{len(game)}</span></b>
        <span>про код · про гру</span><span class="bar2"><i style="flex:{len(code)};background:var(--c-code)"></i><i style="flex:{len(game)};background:var(--c-entities)"></i></span></div>
      <div class="tile"><b>{len(EDITED)}</b><span>{plural(len(EDITED)).split(" ", 1)[1]} бази уточнив аудит · переглянув {seen}</span></div>
      <div class="tile"><b class="coins">{"".join(f'<span class="c-{k}">{COINS[k][0]}</span>' for k in COINS if coins.get(k))}</b>
        <span>монетки бази; про гру — лише {coins_txt}</span><span class="mix">{mix}</span></div>
    </div>
  </div>
  <nav class="toc" aria-label="Зміст"><a href="#map">Одна картинка</a><a href="#page">Як сторінка гри</a><a href="#labs">Лаби</a>
  <a href="#simple">Найпростіша гра</a><a href="#enough">Чи вистачає</a><a href="#extra">Нічого зайвого</a><a href="#overlap">Без перетинів</a><a href="#changed">Що змінилось</a></nav>
</header>"""


def sec_map() -> str:
    root = build_tree()
    legend = (f'<div class="legend"><span><i class="sw must"></i>обовʼязкове в лабі</span><span><i class="sw extra"></i>додаткове</span>'
              f'<span><i class="sw soft"></i>інше про код</span>'
              + "".join(f'<span><i class="sw" style="background:{zcolor(z)}"></i>{ZONES[z]["title"]}</span>' for z in ZONE_ORDER[:5]
                        if any(c["zone"] == z for c in game))
              + '<span><i class="bk"></i> клітинка = картка, площа — її 🌱; клік — опис</span></div>')
    return f"""
<h2 id="map"><span class="num">1</span>База однією картинкою</h2>
<p class="lead">Площа — 🌱: код {pct(W_CODE, W_ALL)} %, гра {pct(W_GAME, W_ALL)} %. Кожна клітинка — картка; суцільна — обовʼязкове, смугаста — додаткове.</p>
<div class="tmbox">{treemap(root, 1088, 700, "tm-wide")}{treemap(root, 358, 1150, "tm-narrow")}</div>
{legend}"""


def sec_page() -> str:
    bands = []
    for z in ZONE_ORDER:
        cs = [c for c in core if c["zone"] == z]
        if not cs:
            continue
        zz, groups = ZONES[z], []
        for sz, (title, icon, _) in zz["subzones"].items():
            sc = [c for c in cs if c["subzone"] == sz]
            if z == "code" and sz == "labs":
                sc.sort(key=lambda c: (LAB[c["slug"]][0], LAB[c["slug"]][1] != "must", c["order"] or 0))
            if sc:
                groups.append(f'<div class="grp"><span class="gl">{icon} {esc(title)}</span>'
                              + "".join(tile(c, "extra" if z == "code" and LAB[c["slug"]][1] == "extra" else "", lab_no=z == "code") for c in sc) + "</div>")
        other = [c for c in cs if c["subzone"] not in zz["subzones"]]
        if other:
            groups.append('<div class="grp"><span class="gl">інше</span>' + "".join(tile(c) for c in other) + "</div>")
        bands.append(f'<section class="band" style="--c:{zcolor(z)}"><header><span class="bi">{zz["icon"]}</span><b>{esc(zz["title"])}</b>'
                     f'<small>{plural(len(cs))} · {num(sum(map(w, cs)))} 🌱</small></header><div class="grps">{"".join(groups)}</div></section>')
    return f"""
<h2 id="page"><span class="num">2</span>База як сторінка гри</h2>
<p class="lead">Шість смуг — у порядку, як студент описує гру. Клік по плитці — опис, ціна, години. У коді цифра — номер лаби, смугаста — додаткове.</p>
<div class="bands">{"".join(bands)}</div>"""


def sec_labs() -> str:
    cols, notes = [], []
    for n in range(1, 6):
        cs = sorted(lab_cards.get(n, []), key=lambda c: c["order"] or 0)
        if not cs and not lab_other.get(n):
            continue
        h = lab_head[n]
        name, _, sub = (h["title"] if h else f"Лаба {n}").partition(":")
        bonus = "*" in name
        must, extra = [c for c in cs if LAB[c["slug"]][1] == "must"], [c for c in cs if LAB[c["slug"]][1] == "extra"]
        wm, we = sum(map(w, must)), sum(map(w, extra))
        w0 = sum(w(before.get(c["slug"])) for c in cs)
        ladder = lad["labs"]["by_lab"].get(str(n))
        if ladder is not None and abs(ladder - (wm + we)) > 1e-9:
            notes.append(f"лаба {n}: тут {num(wm + we)} 🌱, у <code>ladder.after.json</code> — {num(ladder)} 🌱")
        body = ""
        if must:
            body += f'<p class="lh">обовʼязкове · {len(must)} · {num(wm)} 🌱</p>' + "".join(tile(c, block=True) for c in must)
        if extra:
            body += f'<p class="lh">додаткове · {len(extra)} · {num(we)} 🌱</p>' + "".join(tile(c, "extra", block=True) for c in extra)
        if lab_other.get(n):
            oc = lab_other[n]
            body += (f'<p class="lh">з інших категорій · {len(oc)} · {num(sum(map(w, oc)))} 🌱</p>'
                     + "".join(tile(c, zone_mark=True, block=True) for c in oc))
        tot = wm + we
        cols.append(f'<div class="labcol{" bonus" if bonus else ""}"><header><b>{esc(name.replace("*", ""))}</b>'
                    f'{"<span class=bon>бонусна</span>" if bonus else ""}<small>{esc(sub.strip())}</small>'
                    f'<div class="big">{num(tot)} <span>🌱</span>{f"<s>{num(w0)}</s>" if abs(w0 - tot) > 1e-9 else ""}</div>'
                    f'<span class="bar2"><i style="flex:{wm or 0.0001}" class="m"></i><i style="flex:{we or 0.0001}" class="e"></i></span></header>{body}</div>')
    fl = [(c, f) for c in core for f in flags[c["slug"]] if "монетки" not in f]
    notes_html = ""
    if fl or notes:
        notes_html = ('<div class="box miss notes"><h4>⚠ Дрібниці в даних лаб</h4><ul>'
                      + "".join(f"<li>{tile(c)} {esc(f)}</li>" for c, f in fl) + "".join(f"<li>{x}</li>" for x in notes) + "</ul></div>")
    return f"""
<h2 id="labs"><span class="num">3</span>Лаби зблизька</h2>
<p class="lead">Суцільні — обовʼязкове, смугасті — додаткове. Велике число — 🌱 карток коду лаби, закреслене — скільки було до задачі. Стрілка на плитці — ціна змінилась.</p>
<div class="labs">{"".join(cols)}</div>{notes_html}"""


def sec_simple() -> str:
    rows, total, parts = [], 0, []
    for i, (icon, name, what, slugs) in enumerate(SIMPLE, 1):
        cs = [active[s] for s in slugs if s in active]
        miss = [s for s in slugs if s not in active]
        v = sum(map(w, cs))
        total += v
        parts.append((icon, name, v))
        rows.append(f'<li><span class="sn">{i}</span><div class="srow"><header><b>{icon} {name}</b><small>{what} · {num(v)} 🌱</small></header>'
                    f'<div class="tiles2">{"".join(tile(c) for c in cs)}{"".join(f"<span class=chip>⚠ нема {esc(s)}</span>" for s in miss)}</div></div></li>')
    must, extra = lad["labs"]["must"], lad["labs"]["extra"]
    steps = [("сама гра", total, 0, 0), ("+ обовʼязкове лаб 1–4", total, must, 0), ("+ усе додаткове лаб 1–4", total, must, extra)]
    top = (total + must + extra) * 1.12
    L, R, T, B, CW, CH = 44, 40, 34, 46, 640, 330
    pw, ph = CW - L - R, CH - T - B
    y = lambda v: T + ph - v / top * ph  # noqa: E731
    svg = [f'<path class="axis" d="M{L},{T}V{T + ph}H{L + pw}"/>']
    for wv, g in SCALE:
        if 0 < wv <= top:
            svg.append(f'<path class="gl" d="M{L},{y(wv):.1f}H{L + pw}"/><text class="tick" x="{L + pw + 4}" y="{y(wv) + 4:.1f}">{g}</text>'
                       f'<text class="tick" x="{L - 6}" y="{y(wv) + 4:.1f}" text-anchor="end">{wv}</text>')
    svg.append(f'<text class="tick" x="{L - 6}" y="{T + ph + 4}" text-anchor="end">0</text>'
               f'<text class="tick" x="{CW - 2}" y="{T - 10}" text-anchor="end">оцінка</text><text class="tick" x="{L - 6}" y="{T - 10}" text-anchor="end">🌱</text>')
    bw = pw / len(steps) * 0.5
    for i, (name, a, b, c) in enumerate(steps):
        cx = L + pw / len(steps) * (i + 0.5)
        x0, base = cx - bw / 2, 0
        for val, cls in ((a, "sg"), (b, "sm"), (c, "se")):
            if val:
                svg.append(f'<rect class="{cls}" x="{x0:.1f}" y="{y(base + val):.1f}" width="{bw:.1f}" height="{y(base) - y(base + val) - 2:.1f}" rx="3"/>')
                base += val
        svg.append(f'<text class="val" x="{cx:.1f}" y="{y(base) - 22:.1f}" text-anchor="middle">{gr(base)}</text>'
                   f'<text class="tick" x="{cx:.1f}" y="{y(base) - 7:.1f}" text-anchor="middle">{num(base)} 🌱</text>'
                   f'<text class="lab" x="{cx:.1f}" y="{T + ph + 18}" text-anchor="middle">{name}</text>')
    return f"""
<h2 id="simple"><span class="num">4</span>Найпростіша гра з самої бази</h2>
<p class="lead">Лабіринт із призами: збери все й дійди до фінішу, не торкнувшись ворога. Кожна плитка — картка бази.</p>
<ol class="pipe">{"".join(rows)}</ol>
<div class="pair">
  <div class="box now total"><p class="kicker">разом</p><div class="huge">{num(total)} 🌱</div><p>це оцінка <b>{gr(total)}</b> — лише гра, без коду</p>
    <div class="steps4">{"".join(f'<i style="flex:{v}" title="{n}: {num(v)} 🌱"><b>{num(v)}</b><small>{ic} {n}</small></i>' for ic, n, v in parts)}</div>
    <p class="muted">обовʼязкове лаб 1–4 — {num(must)} 🌱, додаткове — {num(extra)} 🌱 (з <code>ladder.after.json</code>)</p></div>
  <div class="chart"><svg viewBox="0 0 {CW} {CH}" role="img" aria-label="Три сходинки: гра, плюс обовʼязкове, плюс додаткове">{"".join(svg)}</svg>
    <div class="legend"><span><i class="sw" style="background:var(--c-entities)"></i>гра з бази</span><span><i class="sw must"></i>обовʼязкове лаб 1–4</span>
    <span><i class="sw extra"></i>додаткове лаб 1–4</span><span><i class="dash"></i>межі шкали оцінок</span></div></div>
</div>"""


def asked_tile(title) -> str:
    match = [c for c in active.values() if c["title"] == title and not c["core"]]
    if len(match) == 1:
        c = match[0]
        POPS[c["slug"]] = popup(c)
        return (f'<button type="button" class="ct ask mini" data-s="{esc(c["slug"])}" style="--c:{zcolor(c["zone"])}">'
                f'<span class="tt">{esc(title)}</span>{coin_chip(c["coin"])}</button>')
    return f'<span class="ct ask mini"><span class="tt">{esc(title)}</span></span>'


def sec_enough() -> str:
    rows = []
    mx = max((e["all"] for e in etalons.values()), default=1)
    for g in sorted(etalons, key=lambda g: (-STUDENTS.get(g, 0), -shares.get(g, 0))):
        e = etalons[g]
        seg = [("wc", e["words_core"], "слова опису з бази"), ("tc", e["base"], "таски бази"),
               ("wa", e["words"] - e["words_core"], "слова за запитом"), ("ta", e["asked"], "таски за запитом")]
        bar = "".join(f'<i class="{k}" style="width:{100 * v / mx:.2f}%" title="{t}: {num(v)} 🌱">{num(v) if v / mx > 0.045 else ""}</i>'
                      for k, v, t in seg if v > 0)
        st = STUDENTS.get(g, 0)
        rows.append(f'<div class="et"><div class="etn"><span class="gi">{gicon(g)}</span><b>{esc(gtitle(g))}</b>'
                    f'<span class="who" title="студентів обрали">{"👤 " + str(st) if st else "нікого"}</span></div>'
                    f'<div class="etb">{bar}</div><div class="ets"><b>{round(100 * shares.get(g, 0))} %</b><small>{num(e["core"])} з {num(e["all"])}</small></div>'
                    f'<div class="eta">{"".join(asked_tile(t) for t in e["asked_cards"])}</div></div>')
    lo = min(shares, key=shares.get) if shares else ""
    hi = max(shares, key=shares.get) if shares else ""
    return f"""
<h2 id="enough"><span class="num">5</span>Чи вистачає бази на класичну гру</h2>
<p class="callout">База покриває <b>{round(100 * P_MED)} %</b> 🌱 медіанного еталона; решта — фірмові механіки гри
  <span class="muted">(від {round(100 * shares.get(lo, 0))} % у «{esc(gtitle(lo))}» до {round(100 * shares.get(hi, 0))} % у «{esc(gtitle(hi))}»)</span></p>
<p class="lead">{N_ET} еталонів, згори — ті, що обрали більше студентів. Суцільне — база, контурне — картки за запитом; під смужкою — які саме.</p>
<div class="legend"><span><i class="sw wc"></i>слова опису з бази</span><span><i class="sw tc"></i>таски бази</span>
<span><i class="sw wa"></i>слова за запитом</span><span><i class="sw ta"></i>таски за запитом</span></div>
<div class="ets-list">{"".join(rows)}</div>"""


def sec_extra() -> str:
    half = N_ET // 2 + 1
    head = "".join(f'<span class="mh" title="{esc(gtitle(g))} · 👤 {STUDENTS.get(g, 0)}">{gicon(g)}</span>' for g in G_ORDER)

    def row(c):
        s, n = c["slug"], len(in_et[c["slug"]])
        cells = "".join(f'<span class="mc{" on" if s in USED[g] else ""}" title="{esc(gtitle(g))}"></span>' for g in G_ORDER)
        return f'<div class="mr" style="--c:{zcolor(c["zone"])}">{tile(c)}{cells}<span class="mn">{n}</span></div>'

    def block(title, cs, note=""):
        if not cs:
            return ""
        cs = sorted(cs, key=lambda c: (-len(in_et[c["slug"]]), zone_key(c)))
        return (f'<h3>{title} <span class="chip off">{len(cs)}</span></h3>{note}<div class="scroll"><div class="mx">'
                f'<div class="mr hd"><span></span>{head}<span class="mn">/{N_ET}</span></div>{"".join(row(c) for c in cs)}</div></div>')

    often = [c for c in game if len(in_et[c["slug"]]) >= half]
    mid = [c for c in game if rare_cut < len(in_et[c["slug"]]) < half]
    keys = " · ".join(f"{gicon(g)} {esc(gtitle(g))}" for g in G_ORDER)
    gaps = ", ".join(f"«{esc(active[s]['title'])}» — лише в {len(in_et[s])} з {N_ET}" for s in GAP_EXAMPLES if s in active)
    dist = [sum(1 for c in game if len(in_et[c["slug"]]) == k) for k in range(N_ET + 1)]
    mxd = max(dist) or 1
    hist = "".join(f'<div class="hb{" r" if k <= rare_cut else ""}" title="{k} з {N_ET}: {d}"><i style="height:{100 * d / mxd:.1f}%"></i>'
                   f'<b>{d or ""}</b><small>{k}</small></div>' for k, d in enumerate(dist))
    return f"""
<h2 id="extra"><span class="num">6</span>Нічого зайвого</h2>
<p class="lead">Кожна картка бази про гру — у скількох із {N_ET} еталонів вона є. Колонки — еталони, зліва ті, що обрали більше студентів.</p>
<div class="hist" aria-label="скільки карток у скількох еталонах">{hist}</div>
<p class="muted small">↑ скільки карток гри (стовпчик) трапляються в 0, 1, 2 … {N_ET} еталонах; червоне — рідкісні</p>
{block(f"У більшості еталонів (≥ {half})", often)}
{block(f"У частині (2–{half - 1})", mid)}
{block(f"Рідкісні (0–{rare_cut})", rare, '<p class="box miss small">Картки, яких нема в жодному еталоні чи є лише в одному. Це може бути слово, тримане в базі навмисно — щоб студент не обирав неточне сусіднє.</p>')}
<p class="gap">⚠ Рідкісність частково від прогалин в еталонах, а не від зайвого в базі: {gaps}.</p>
<p class="muted small keys">{keys}</p>"""


VERDICTS = {"boundary": ("warn", "межа"), "merge": ("bad", "злити"), "family": ("info", "сімʼя"), "fine": ("ok", "різна робота")}
ACTIONS = {"keep": "лишити", "edit": "уточнити", "merge": "злити", "archive": "в архів"}
FLAGS = {"elastic": "гумова", "overlap": "перетин", "vague": "розмита", "title": "назва", "price": "ціна", "quality": "якість",
         "small": "задрібна", "big": "завелика", "one-game": "одна гра"}
act = lambda a: ACTIONS.get(a, str(a))  # noqa: E731
REVIEWS = {s: r for s, r in (audit.get("reviews") or {}).items() if s in core_slugs}
EDITED = [c for c in core if REVIEWS.get(c["slug"], {}).get("action", "keep") != "keep"]
PATCHES = {}  # slug → [(cluster name, patch)]
for _c in audit.get("clusters") or []:
    for _s, _p in (_c.get("patches") or {}).items():
        PATCHES.setdefault(_s, []).append((_c.get("name", ""), _p))


def any_tile(s, cls="mini") -> str:
    c = active.get(s) or after.get(s)
    return tile(c, cls, was=False) if c else f'<span class="chip off">{esc(s)}</span>'


def cluster_row(c) -> str:
    k, label = VERDICTS.get(c.get("verdict", ""), ("off", c.get("verdict", "")))
    cards = c.get("cards", [])
    mine = [x for x in cards if x in core_slugs]
    patches = "".join(f'<li>{any_tile(s)} <span class="chip {"warn" if p.get("certainty") == "unsure" else "off"}">{esc(act(p.get("action", "")))}'
                      f'{" · не певно" if p.get("certainty") == "unsure" else ""}</span> {esc(str(p.get("why", "")))}</li>'
                      for s, p in (c.get("patches") or {}).items())
    others = len(cards) - len(mine)
    return (f'<details class="clr {k}"><summary><div class="clv"><span class="chip {k}">{label}</span><span class="clm">▸ ще</span></div>'
            f'<div class="clb"><b>{esc(c.get("name", ""))}</b> {"".join(any_tile(s) for s in mine)}'
            f'{f"<span class=clo>+ {others} за запитом</span>" if others else ""}<p class="dec">→ {esc(c.get("decision", ""))}</p></div></summary>'
            f'<div class="clx"><div class="tiles2">{"".join(any_tile(s) for s in cards)}</div>'
            f'{"<p><b>Що не так.</b> " + esc(c["problem"]) + "</p>" if c.get("problem") else ""}'
            f'<p><b>Вирішено.</b> {esc(c.get("decision", ""))}</p>{f"<ul class=patches>{patches}</ul>" if patches else ""}</div></details>')


def sec_overlap() -> str:
    cl = [c for c in audit.get("clusters") or [] if any(s in core_slugs for s in c.get("cards", []))]
    if not cl:
        return """
<h2 id="overlap"><span class="num">7</span>Без перетинів</h2>
<div class="empty"><span class="spin">⏳</span><div><b>Аудит ще йде.</b><p>Тут будуть скупчення схожих карток, де є хоч одна картка бази: що перетинається і що вирішено — межа, злиття, сімʼя чи «різна робота».</p></div></div>"""
    order = {"merge": 0, "family": 1, "boundary": 2}
    live = sorted((c for c in cl if c.get("verdict") != "fine"),
                  key=lambda c: (order.get(c.get("verdict"), 3), -sum(s in core_slugs for s in c.get("cards", []))))
    fine = [c for c in cl if c.get("verdict") == "fine"]
    tally = {}
    for c in cl:
        tally[c.get("verdict", "")] = tally.get(c.get("verdict", ""), 0) + 1
    chips = "".join(f'<span class="chip big {VERDICTS.get(v, ("off", v))[0]}">{VERDICTS.get(v, ("off", v))[1]} · {n}</span>' for v, n in
                    sorted(tally.items(), key=lambda kv: order.get(kv[0], 3)))
    asks = sum(1 for q in audit.get("questions") or [] if any(s in core_slugs for s in q.get("cards", [])))
    all_cl = len(audit.get("clusters") or [])
    fine_html = (f'<details class="fineg"><summary><span class="chip big ok">✓ перевірено: це різна робота · {len(fine)}</span>'
                 f'<span class="muted small">{" · ".join(esc(c.get("name", "")) for c in fine)}</span></summary>'
                 f'<div class="cls">{"".join(cluster_row(c) for c in fine)}</div></details>') if fine else ""
    return f"""
<h2 id="overlap"><span class="num">7</span>Без перетинів</h2>
<p class="lead">З {all_cl} скупчень схожих карток аудиту картки бази є в {len(cl)}. Рядок — скупчення: його картки бази, скільки ще за запитом і що вирішено; клік — усі картки, суть і правки.</p>
<div class="wait">{chips}{f'<span class="chip big off">питань до тебе про картки бази · {asks}</span>' if asks else ""}</div>
<div class="cls">{"".join(cluster_row(c) for c in live)}</div>
{fine_html}"""


def wdiff(a, b):
    ta, tb = re.findall(r"\S+|\s+", a or ""), re.findall(r"\S+|\s+", b or "")
    oa, ob, changed = [], [], 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        A, B = "".join(ta[i1:i2]), "".join(tb[j1:j2])
        if op == "equal":
            words = A.split(" ")
            short = esc(" ".join(words[:6]) + " … " + " ".join(words[-6:])) if len(words) > 16 else esc(A)
            oa.append(short)
            ob.append(short)
        else:
            changed += len(A.split()) + len(B.split())
            if A:
                oa.append(f"<del>{esc(A)}</del>")
            if B:
                ob.append(f"<ins>{esc(B)}</ins>")
    return "".join(oa), "".join(ob), changed


def why_of(s) -> tuple[str, list, str]:
    """(why, flags, certainty) of a changed card: its review, else the clusters' patch."""
    r = REVIEWS.get(s, {})
    if r.get("action", "keep") != "keep" and r.get("why"):
        return r["why"], r.get("flags") or [], r.get("certainty", "")
    ps = PATCHES.get(s, [])
    if ps:
        return " · ".join(f"{p.get('why', '')} (скупчення «{n}»)" for n, p in ps), [], ps[0][1].get("certainty", "")
    return "", r.get("flags") or [], ""


def diff_card(b, c, open_=True) -> str:
    ta, tb, _ = wdiff(b["title"], c["title"]) if b["title"] != c["title"] else (esc(c["title"]), esc(c["title"]), 0)
    da, db, _ = wdiff(strip_md(b["description"]), strip_md(c["description"]))
    why, fl, cert = why_of(c["slug"])
    chips = "".join(f'<span class="chip warn">{FLAGS.get(f, f)}</span>' for f in fl) + ('<span class="chip off">не певно</span>' if cert == "unsure" else "")
    body = (f'<div class="pair2"><div><p class="kicker">було</p><b>{ta}</b><p>{da}</p></div>'
            f'<div><p class="kicker">стало</p><b>{tb}</b><p>{db}</p></div></div>')
    head = f'{tile(c, was=False)}{chips}{f"<span class=why><b>чому:</b> {esc(why)}</span>" if why else ""}'
    if open_:
        return f'<div class="dif"><header>{head}</header>{body}</div>'
    return f'<details class="dif"><summary>{head}</summary>{body}</details>'


def pick_telling(texts, n=8):
    """The most telling rewrites: every flag shown at least once, then the biggest changes; audit's edits first."""
    def score(bc):
        b, c = bc
        return (c["slug"] in {x["slug"] for x in EDITED}, wdiff(strip_md(b["description"]), strip_md(c["description"]))[2])
    ranked = sorted(texts, key=score, reverse=True)
    out, seen = [], set()
    for f in sorted(FLAGS, key=lambda f: -sum(f in (why_of(c["slug"])[1]) for _, c in texts)):
        for bc in ranked:
            if f in why_of(bc[1]["slug"])[1] and bc not in out:
                out.append(bc)
                break
    for bc in ranked:
        if len(out) >= n:
            break
        if bc not in out:
            out.append(bc)
    return out[:n]


def sec_changed() -> str:
    was_core = {s for s, c in before.items() if c["core"] and c["status"] == "active"}
    now_core = core_slugs
    moves, texts, other = {}, [], []
    for c in core:
        b = before.get(c["slug"])
        if not b:
            continue
        if b["coin"] != c["coin"]:
            moves.setdefault((b["coin"], c["coin"]), []).append(c)
        if b["title"] != c["title"] or b["description"] != c["description"]:
            texts.append((b, c))
        for k, label in (("status", "статус"), ("max_count", "скільки разів"), ("tiers", "сходинки"), ("amount", "кількість монет"), ("tags", "теги")):
            x, y = b[k] or ([] if k in ("tiers", "tags") else b[k]), c[k] or ([] if k in ("tiers", "tags") else c[k])
            if x != y and not (k == "amount" and float(x or 0) == float(y or 0)):
                other.append((c, label, x, y))
    gone = [before[s] for s in was_core - now_core]
    new = [after[s] for s in now_core - was_core]
    w0 = sum(w(before[s]) for s in was_core)
    parts = []
    if moves:
        rows = []
        for (a, b), cs in sorted(moves.items(), key=lambda kv: (WOOD.get(kv[0][1], 0) - WOOD.get(kv[0][0], 0), -len(kv[1]))):
            up = WOOD.get(b, 0) > WOOD.get(a, 0)
            rows.append(f'<div class="mv {"up" if up else "down"}"><div class="mvh"><span class="coin c-{a}">{COINS[a][0] if a else "—"}</span>'
                        f'<i>{"↑" if up else "↓"}</i><span class="coin c-{b}">{COINS[b][0] if b else "—"}</span><small>{plural(len(cs))}</small></div>'
                        f'<div class="tiles2">{"".join(tile(c, lab_no=c["zone"] == "code", was=False) for c in cs)}</div></div>')
        dn = sum(len(cs) for (a, b), cs in moves.items() if WOOD.get(b, 0) < WOOD.get(a, 0))
        parts.append(f'<h3>Ціни <span class="chip info">↓ {dn}</span> <span class="chip warn">↑ {sum(map(len, moves.values())) - dn}</span></h3>{"".join(rows)}')
    if EDITED or texts:
        tally = {}
        for c in EDITED:
            for f in REVIEWS[c["slug"]].get("flags") or []:
                tally[f] = tally.get(f, 0) + 1
        mx = max(tally.values(), default=1)
        bars = "".join(f'<div class="fb"><span class="fbl">{FLAGS.get(f, f)}</span><span class="fbb"><i style="width:{100 * n / mx:.1f}%"></i></span><b>{n}</b>'
                       f'<small>{" · ".join(esc(c["title"]) for c in EDITED if f in (REVIEWS[c["slug"]].get("flags") or []))}</small></div>'
                       for f, n in sorted(tally.items(), key=lambda kv: -kv[1]))
        top = pick_telling(texts)
        rest = [bc for bc in texts if bc not in top]
        parts.append(f'<h3>Описи, які уточнив аудит <span class="chip warn">{len(EDITED)} карток бази</span> <span class="chip off">описів змінено · {len(texts)}</span></h3>'
                     f'<p class="lead">За що аудит правив картки бази (прапорці; у картки їх буває кілька):</p><div class="fbs">{bars}</div>'
                     f'<h3>Найпоказовіші «було → стало»</h3>{"".join(diff_card(b, c) for b, c in top)}'
                     + (f'<details class="more"><summary>Ще {plural(len(rest), ("зміна", "зміни", "змін"))} описів — клік</summary>'
                        f'{"".join(diff_card(b, c, False) for b, c in rest)}</details>' if rest else ""))
    if other:
        parts.append('<h3>Інше</h3><ul class="qs">' + "".join(f"<li>{tile(c)} {label}: <code>{esc(json.dumps(x, ensure_ascii=False))}</code> → "
                                                            f"<code>{esc(json.dumps(y, ensure_ascii=False))}</code></li>" for c, label, x, y in other) + "</ul>")
    if new or gone:
        parts.append("<h3>Увійшли в базу й вийшли з неї</h3>" + (f'<p>увійшли: {"".join(tile(c) for c in new)}</p>' if new else "")
                     + (f'<p>вийшли: {"".join(tile(c) for c in gone)}</p>' if gone else ""))
    if not parts:
        parts.append('<div class="empty"><span class="spin">✓</span><div><b>Картки бази не змінились.</b></div></div>')
    n_moves = sum(map(len, moves.values()))
    return f"""
<h2 id="changed"><span class="num">8</span>Що змінилось у базі цією задачею</h2>
<div class="tiles wide"><div class="tile"><b>{num(w0)} → {num(W_ALL)} 🌱</b><span>уся база · оцінка {gr(w0)} → {gr(W_ALL)}</span></div>
<div class="tile"><b>{len(was_core)} → {len(now_core)}</b><span>карток бази</span></div>
<div class="tile"><b>{n_moves}</b><span>{plural(n_moves, ("ціна змінилась", "ціни змінились", "цін змінилось")).split(" ", 1)[1]}</span></div>
<div class="tile"><b>{len(EDITED)}</b><span>карток уточнив аудит · описів змінено {len(texts)}</span></div></div>
{"".join(parts)}"""


# ---------- the page ----------

LIGHT = {"field": "#00897b", "entities": "#43a047", "game-logic": "#8e24aa", "levels": "#ef6c00", "interface": "#0288d1", "code": "#3949ab",
         "support": "#d81b60"}
DARK = {"field": "#4db6ac", "entities": "#7cc47f", "game-logic": "#c98ad6", "levels": "#ffad5c", "interface": "#4fc3f7", "code": "#97a3e6",
        "support": "#f48fb1"}
COIN_L = {"wood": "#3d9440", "tin": "#5f7f96", "bronze": "#a5652d", "silver": "#8a949e", "gold": "#c29200", "crown": "#7e4fd0"}
COIN_D = {"wood": "#7bcf7b", "tin": "#a2bacb", "bronze": "#dc9a5e", "silver": "#c8d0d8", "gold": "#f2c94c", "crown": "#b794f6"}


def vars_css(z, cn) -> str:
    return "".join(f"--c-{k}: {v}; " for k, v in z.items()) + "".join(f"--coin-{k}: {v}; " for k, v in cn.items())


DARK_BASE = ("--bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b; --accent: #ff7f45; --accent-soft: #3a2418; "
             "--brown: #e0874a; --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14; --bad: #ff8277; --bad-soft: #3d1c1a; "
             "--info: #8fb3f0; --info-soft: #1b2638; --code: #181b1f; --scrim: rgba(8, 9, 10, 0.72); color-scheme: dark; " + vars_css(DARK, COIN_D))

CSS = """
:root {
  --bg: #f6f4f1; --surface: #ffffff; --ink: #1c2024; --muted: #5a6068; --line: #e3ded6;
  --accent: #c94f18; --accent-soft: #fbe8dd; --brown: #b85a18;
  --ok: #1d7448; --ok-soft: #e2f2e8; --warn: #96580a; --warn-soft: #f9eedb;
  --bad: #b3302a; --bad-soft: #f9e3e1; --info: #2d5aa6; --info-soft: #e6edf8;
  --code: #f1eee9; --scrim: rgba(20, 22, 25, 0.55);
  --font-head: "Manrope", "Segoe UI", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, monospace;
  @@LIGHT@@
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { @@DARK@@ } }
:root[data-theme="dark"] { @@DARK@@ }
* { box-sizing: border-box; }
body { background: var(--bg); color: var(--ink); font: 15px/1.6 var(--font-body); margin: 0; }
.page { max-width: 1120px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 28px 72px; }
h1, h2, h3, h4 { font-family: var(--font-head); text-wrap: balance; line-height: 1.25; }
h1 { font-size: clamp(1.7rem, 4vw, 2.4rem); margin: 0 0 6px; letter-spacing: -0.01em; }
h2 { font-size: 1.5rem; margin: 56px 0 10px; display: flex; gap: 12px; align-items: baseline; }
h3 { font-size: 1.08rem; margin: 26px 0 8px; display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
h4 { font-size: 0.98rem; margin: 0 0 6px; }
p { margin: 0 0 10px; }
a { color: var(--accent); }
code { font-family: var(--font-mono); font-size: 0.86em; background: var(--code); padding: 0.05em 0.35em; border-radius: 4px; overflow-wrap: anywhere; }
.num { font-family: var(--font-mono); font-size: 0.9rem; color: var(--surface); background: var(--brown); border-radius: 6px; padding: 2px 9px; }
.sub { color: var(--muted); margin: 0 0 18px; }
.lead { color: var(--muted); max-width: 82ch; }
.muted { color: var(--muted); }
.small { font-size: 0.84rem; }
.kicker { text-transform: uppercase; letter-spacing: 0.07em; font-size: 0.72rem; color: var(--muted); margin: 0 0 4px; font-weight: 600; }
.verdict { border: 1px solid var(--line); border-left: 5px solid var(--ok); background: var(--surface); border-radius: 10px; padding: 16px 20px; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; margin: 16px 0 0; }
.tile { background: var(--ok-soft); border-radius: 10px; padding: 10px 14px; min-width: 0; }
.tile b { display: block; font: 800 1.9rem/1.15 var(--font-head); color: var(--ok); font-variant-numeric: tabular-nums; }
.tile b.inl { display: inline; font: 700 1rem var(--font-head); }
.tile > span { font-size: 0.88rem; }
.tile .bar2 { margin-top: 6px; }
.tile b.coins span { font-size: 1.5rem; margin-right: 4px; }
.tiles.wide .tile { background: var(--info-soft); }
.tiles.wide .tile b { color: var(--info); font-size: 1.5rem; }
.mix { display: flex; gap: 2px; margin-top: 6px; border-radius: 6px; overflow: hidden; font-size: 0.75rem; font-weight: 600; }
.mixseg { padding: 1px 4px; white-space: nowrap; font-size: 0.7rem; color: var(--surface); background: var(--coin-wood); min-width: max-content; }
.mixseg.c-tin { background: var(--coin-tin); } .mixseg.c-bronze { background: var(--coin-bronze); } .mixseg.c-silver { background: var(--coin-silver); }
.mixseg.c-gold { background: var(--coin-gold); } .mixseg.c-crown { background: var(--coin-crown); } .mixseg.none { background: var(--muted); }
.bar2 { display: flex; gap: 2px; height: 8px; border-radius: 4px; overflow: hidden; }
.bar2 i { display: block; }
.bar2 i.m { background: var(--c-code); }
.bar2 i.e { background: repeating-linear-gradient(135deg, var(--c-code) 0 3px, color-mix(in srgb, var(--c-code) 35%, var(--surface)) 3px 6px); }
nav.toc { margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.92rem; }
nav.toc a { text-decoration: none; border-bottom: 1px dashed currentColor; }
.chip { display: inline-block; font-size: 0.75rem; font-weight: 600; border-radius: 999px; padding: 1px 9px; white-space: nowrap; background: var(--code); color: var(--muted); }
.chip.ok { background: var(--ok-soft); color: var(--ok); } .chip.warn { background: var(--warn-soft); color: var(--warn); }
.chip.bad { background: var(--bad-soft); color: var(--bad); } .chip.info { background: var(--info-soft); color: var(--info); }
.chip.star { background: color-mix(in srgb, var(--c) 22%, var(--surface)); color: var(--ink); }
.chip.ask { background: transparent; border: 1px dashed var(--muted); }
.chip.coinchip { background: color-mix(in srgb, var(--cc) 18%, var(--surface)); color: var(--ink); }
.box { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px; min-width: 0; }
.box.miss { border-color: var(--warn); }
.box.now { border-color: var(--ok); }
.box ul { margin: 6px 0 0; padding-left: 18px; }
.pair { display: grid; grid-template-columns: minmax(220px, 1fr) minmax(0, 2fr); gap: 16px; align-items: stretch; margin: 14px 0; }
.pair > * { min-width: 0; }
.scroll { overflow-x: auto; max-width: 100%; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; margin: 14px 0; }
.cards > * { min-width: 0; }
.rough { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; }
.rough header { display: flex; justify-content: space-between; gap: 8px; align-items: center; flex-wrap: wrap; margin-bottom: 6px; }
.rough h4 { margin: 0; }
.rough p { font-size: 0.88rem; margin: 6px 0; }
.rough .do { color: var(--muted); font-size: 0.86rem; }
.gap { background: var(--warn-soft); color: var(--ink); border-radius: 10px; padding: 8px 14px; font-size: 0.9rem; margin: 10px 0; }
.cls { display: grid; gap: 6px; margin: 12px 0; }
details.clr { background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--warn); border-radius: 10px; }
details.clr.ok { border-left-color: var(--ok); } details.clr.bad { border-left-color: var(--bad); } details.clr.info { border-left-color: var(--info); }
details.clr > summary { list-style: none; cursor: pointer; display: grid; grid-template-columns: 100px minmax(0, 1fr); gap: 4px 10px; align-items: start; padding: 6px 12px; }
details.clr > summary::-webkit-details-marker { display: none; }
.clv { display: flex; flex-direction: column; gap: 2px; align-items: flex-start; padding-top: 3px; }
.clm { font-size: 0.72rem; color: var(--accent); }
details.clr[open] .clm { visibility: hidden; }
.clb { min-width: 0; }
.clb > b { font-family: var(--font-head); font-size: 0.92rem; margin-right: 4px; }
.clo { font-size: 0.74rem; color: var(--muted); white-space: nowrap; border: 1px dashed var(--line); border-radius: 6px; padding: 1px 6px; margin-left: 2px; }
.dec { margin: 1px 0 0; font-size: 0.82rem; color: var(--muted); display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 1; overflow: hidden; }
details.clr[open] .dec { display: none; }
.clx { padding: 0 14px 10px; font-size: 0.88rem; }
.clx p { margin: 6px 0; }
ul.patches li { margin: 4px 0; }
details.fineg { margin: 14px 0; }
details.fineg > summary { cursor: pointer; display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }
@media (max-width: 620px) { details.clr > summary { grid-template-columns: 1fr; } .clv { flex-direction: row; gap: 8px; align-items: baseline; } }
.fbs { display: grid; gap: 4px; margin: 8px 0 14px; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 10px 14px; }
.fb { display: grid; grid-template-columns: 90px minmax(80px, 260px) 34px minmax(0, 1fr); gap: 4px 10px; align-items: center; }
.fbl { font: 700 0.85rem var(--font-head); }
.fbb { height: 14px; background: color-mix(in srgb, var(--muted) 12%, var(--surface)); border-radius: 4px; overflow: hidden; }
.fbb i { display: block; height: 100%; background: var(--warn); border-radius: 4px; }
.fb b { font: 700 0.9rem var(--font-mono); text-align: right; }
.fb small { color: var(--muted); font-size: 0.74rem; line-height: 1.3; }
@media (max-width: 700px) { .fb { grid-template-columns: 80px minmax(0, 1fr) 30px; } .fb small { grid-column: 1 / -1; } }
.dif header { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 4px; }
.why { font-size: 0.84rem; color: var(--muted); flex-basis: 100%; }
details.dif > summary { cursor: pointer; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
details.dif[open] > summary { margin-bottom: 6px; }
.rough.rv header { justify-content: flex-start; }
details.more { margin: 12px 0; }
details.more > summary { cursor: pointer; font: 700 0.95rem var(--font-head); color: var(--accent); }
ul.patches { list-style: none; padding: 0; margin: 6px 0 0; font-size: 0.86rem; }
.rough.cl.bad { border-color: var(--bad); } .rough.cl.warn { border-color: var(--warn); }
ul.qs { list-style: none; margin: 14px 0; padding: 0; display: grid; gap: 6px; }
ul.qs li { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 7px 14px; font-size: 0.9rem; }
footer { margin-top: 56px; color: var(--muted); font-size: 0.85rem; border-top: 1px solid var(--line); padding-top: 12px; }
.legend { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 0.8rem; color: var(--muted); margin: 8px 0 0; align-items: center; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.sw { display: inline-block; width: 16px; height: 12px; border-radius: 3px; }
.sw.must { background: color-mix(in srgb, var(--c-code) 30%, var(--surface)); border: 1px solid var(--c-code); }
.sw.extra { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--c-code) 45%, var(--surface)) 0 3px, var(--surface) 3px 6px); border: 1px solid var(--c-code); }
.sw.soft { background: color-mix(in srgb, var(--c-code) 12%, var(--surface)); border: 1px solid color-mix(in srgb, var(--c-code) 40%, var(--surface)); }
.legend i.bk { display: inline-block; width: 12px; height: 12px; border: 1px solid var(--muted); border-radius: 3px; }
.legend i.dash { display: inline-block; width: 22px; border-top: 1.5px dashed var(--muted); }

/* card tile: solid with ★ — the core; outlined — asked for */
.ct { --c: var(--c-code); display: inline-flex; align-items: center; gap: 5px; margin: 2px; padding: 3px 7px 3px 6px; border-radius: 7px;
  font: 500 0.8rem/1.25 var(--font-body); color: var(--ink); text-align: left; cursor: pointer; max-width: 100%; vertical-align: middle;
  background: color-mix(in srgb, var(--c) 17%, var(--surface)); border: 1px solid color-mix(in srgb, var(--c) 50%, var(--surface)); }
.ct:hover { border-color: var(--c); box-shadow: 0 1px 6px color-mix(in srgb, var(--c) 30%, transparent); }
.ct:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.ct.extra { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--c) 20%, var(--surface)) 0 5px, var(--surface) 5px 9px); }
.ct.ask { background: var(--surface); border: 1.5px dashed color-mix(in srgb, var(--c) 70%, var(--surface)); }
.ct.mini { font-size: 0.72rem; padding: 1px 6px; }
.ct.blk { display: flex; width: calc(100% - 4px); }
.ct.blk .tt { flex: 1; }
.ct .star { color: var(--c); font-size: 0.68rem; }
.ct .tt { min-width: 0; overflow-wrap: anywhere; }
.ct .ic { font-size: 0.9rem; }
.ct .labno { font: 700 0.66rem var(--font-mono); color: var(--surface); background: var(--c); border-radius: 4px; padding: 0 4px; }
.ct .zm { font-size: 0.8rem; }
.ct .fl { color: var(--warn); font-size: 0.75rem; }
.coin { font-size: 0.85rem; line-height: 1; white-space: nowrap; }
.coin.none { color: var(--muted); font-weight: 700; }
.was { font-size: 0.72rem; white-space: nowrap; opacity: 0.85; }
.was i { font-style: normal; font-weight: 800; margin: 0 1px; }
.was.down i { color: var(--info); } .was.up i { color: var(--warn); }
.c-wood { --cc: var(--coin-wood); } .c-tin { --cc: var(--coin-tin); } .c-bronze { --cc: var(--coin-bronze); }
.c-silver { --cc: var(--coin-silver); } .c-gold { --cc: var(--coin-gold); } .c-crown { --cc: var(--coin-crown); }

/* 2 · treemap */
.tmbox { margin: 14px 0 0; }
.tm { position: relative; width: 100%; }
.tm-narrow { display: none; }
@media (max-width: 700px) { .tm-wide { display: none; } .tm-narrow { display: block; } }
.tm-n { position: absolute; border-radius: 8px; overflow: hidden; container-type: size; }
.tm-n.d1 { border: 2px solid var(--c); background: color-mix(in srgb, var(--c) 5%, var(--surface)); border-radius: 12px; }
.tm-n.d2 { border: 1px solid color-mix(in srgb, var(--c) 40%, var(--surface)); background: color-mix(in srgb, var(--c) 3%, var(--surface)); }
.tm-h { display: flex; gap: 10px; align-items: baseline; padding: 4px 10px; white-space: nowrap; overflow: hidden; }
.tm-h b { font: 800 1.05rem var(--font-head); color: var(--c); }
.tm-h small, .tm-h2 small { color: var(--muted); font-size: 0.74rem; }
.tm-h2 { padding: 2px 7px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; font: 700 0.78rem var(--font-head); }
.tm-n.leaf { background: color-mix(in srgb, var(--c) 7%, var(--surface)); border: 1px solid color-mix(in srgb, var(--c) 45%, var(--surface)); }
.tm-n.leaf .tm-h2 { font-size: 0.74rem; }
.tm-c { position: absolute; border-radius: 4px; overflow: hidden; container-type: size; cursor: pointer;
  background: color-mix(in srgb, var(--c) 30%, var(--surface)); border: 1px solid color-mix(in srgb, var(--c) 60%, var(--surface)); }
.tm-c.extra { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--c) 30%, var(--surface)) 0 5px, color-mix(in srgb, var(--c) 9%, var(--surface)) 5px 9px); }
.tm-c.soft { background: color-mix(in srgb, var(--c) 16%, var(--surface)); }
.tm-c:hover { border-color: var(--c); z-index: 2; box-shadow: 0 0 0 1px var(--c); }
.tm-c span { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 4; overflow: hidden; font: 500 0.64rem/1.18 var(--font-body); padding: 2px 3px; overflow-wrap: anywhere; hyphens: auto; }
@container (max-height: 40px) { .tm-c span { -webkit-line-clamp: 2; } }
@container (max-height: 26px) { .tm-c span { -webkit-line-clamp: 1; } }
@container (max-width: 24px) { .tm-c span { display: none; } }
@container (max-width: 150px) { .tm-cnt { display: none; } }

/* 3 · bands */
.bands { display: grid; gap: 8px; margin: 14px 0; }
.band { display: grid; grid-template-columns: 132px minmax(0, 1fr); background: var(--surface); border: 1px solid var(--line); border-left: 6px solid var(--c); border-radius: 10px; overflow: hidden; }
.band > header { padding: 8px 10px; background: color-mix(in srgb, var(--c) 9%, var(--surface)); display: flex; flex-direction: column; gap: 0; }
.band > header .bi { font-size: 1.4rem; line-height: 1.2; }
.band > header b { font: 800 1rem var(--font-head); color: var(--c); }
.band > header small { color: var(--muted); font-size: 0.76rem; }
.grps { padding: 6px 8px; display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: flex-start; }
.grp { display: flex; flex-wrap: wrap; align-items: center; gap: 0; padding: 2px 6px 2px 0; border-right: 1px dashed var(--line); }
.grp:last-child { border-right: 0; }
.gl { font: 600 0.7rem var(--font-head); text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin: 0 4px 0 2px; white-space: nowrap; }
@media (max-width: 620px) { .band { grid-template-columns: 1fr; } .band > header { flex-direction: row; gap: 8px; align-items: baseline; flex-wrap: wrap; } }

/* 4 · labs */
.labs { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; margin: 14px 0; align-items: start; }
@media (max-width: 980px) { .labs { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); } }
.labcol { background: var(--surface); border: 1px solid var(--line); border-top: 5px solid var(--c-code); border-radius: 10px; padding: 10px 8px; min-width: 0; }
.labcol.bonus { border-top-style: dashed; background: repeating-linear-gradient(135deg, var(--surface) 0 14px, color-mix(in srgb, var(--c-code) 4%, var(--surface)) 14px 28px); }
.labcol header { padding: 0 4px 6px; }
.labcol header b { font: 800 1.1rem var(--font-head); color: var(--c-code); }
.labcol header small { display: block; color: var(--muted); font-size: 0.78rem; line-height: 1.3; }
.bon { margin-left: 6px; font-size: 0.7rem; font-weight: 700; color: var(--warn); background: var(--warn-soft); border-radius: 999px; padding: 1px 8px; vertical-align: 3px; }
.labcol .big { font: 800 1.8rem/1.1 var(--font-head); margin: 6px 0 4px; font-variant-numeric: tabular-nums; }
.labcol .big span { font-size: 1.1rem; }
.labcol .big s { font-size: 0.95rem; color: var(--muted); margin-left: 8px; font-weight: 600; }
.lh { font: 700 0.7rem var(--font-head); text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin: 10px 4px 2px; }
.notes ul { list-style: none; padding: 0; } .notes li { margin: 4px 0; font-size: 0.88rem; }

/* 5 · simplest game */
ol.pipe { list-style: none; margin: 14px 0; padding: 0; position: relative; }
ol.pipe li { display: grid; grid-template-columns: 36px minmax(0, 1fr); gap: 10px; position: relative; padding-bottom: 10px; }
ol.pipe li:not(:last-child)::before { content: ""; position: absolute; left: 17px; top: 34px; bottom: 0; border-left: 2px dashed var(--line); }
.sn { width: 34px; height: 34px; border-radius: 50%; background: var(--ok); color: var(--surface); display: grid; place-items: center; font: 800 1rem var(--font-head); }
.srow { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 8px 12px; min-width: 0; }
.srow header { display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }
.srow header b { font-family: var(--font-head); }
.srow header small { color: var(--muted); }
.tiles2 { display: flex; flex-wrap: wrap; gap: 0; margin-top: 4px; }
.steps4 { display: flex; gap: 3px; margin: 12px 0 10px; }
.steps4 i { display: flex; flex-direction: column; font-style: normal; min-width: 0; }
.steps4 i b { display: block; background: var(--c-entities); color: var(--surface); font: 700 0.8rem var(--font-mono); padding: 4px 6px; border-radius: 4px; }
.steps4 i small { font-size: 0.7rem; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-top: 2px; }
.total .huge { font: 800 2.6rem/1.1 var(--font-head); color: var(--ok); margin: 2px 0 6px; }
.chart { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px 10px; min-width: 0; }
.chart svg { display: block; width: 100%; height: auto; max-height: 360px; }
.chart .axis { stroke: var(--line); stroke-width: 1; fill: none; }
.chart .gl { stroke: var(--muted); stroke-width: 1; stroke-dasharray: 4 4; opacity: 0.6; }
.chart .tick { fill: var(--muted); font: 11px var(--font-mono); }
.chart .lab { fill: var(--ink); font: 600 12px var(--font-body); }
.chart .val { fill: var(--ink); font: 800 18px var(--font-head); }
.chart .sg { fill: var(--c-entities); }
.chart .sm { fill: color-mix(in srgb, var(--c-code) 55%, var(--surface)); stroke: var(--c-code); }
.chart .se { fill: url(#hatch); stroke: var(--c-code); }
@media (max-width: 700px) { .pair { grid-template-columns: 1fr; } }

/* 6 · etalons */
.callout { font: 600 1.15rem/1.45 var(--font-head); background: var(--surface); border: 1px solid var(--line); border-left: 5px solid var(--info); border-radius: 10px; padding: 12px 16px; }
.callout b { color: var(--info); font-size: 1.5rem; }
.callout .muted { font: 400 0.85rem var(--font-body); }
.ets-list { display: grid; gap: 4px; margin: 12px 0; }
.et { display: grid; grid-template-columns: 210px minmax(0, 1fr) 74px; gap: 2px 12px; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 6px 12px; }
.etn { display: flex; align-items: center; gap: 6px; min-width: 0; }
.etn b { font: 700 0.92rem var(--font-head); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.etn .gi { font-size: 1.1rem; }
.who { margin-left: auto; font-size: 0.74rem; color: var(--muted); white-space: nowrap; }
.etb { display: flex; gap: 2px; height: 22px; }
.etb i { display: flex; align-items: center; justify-content: center; font: 600 0.7rem var(--font-mono); font-style: normal; border-radius: 4px; color: var(--ink); min-width: 3px; }
.wc, .sw.wc { background: color-mix(in srgb, var(--info) 55%, var(--surface)); }
.tc, .sw.tc { background: color-mix(in srgb, var(--ok) 55%, var(--surface)); }
.wa, .sw.wa { background: var(--surface); border: 1.5px dashed var(--info); }
.ta, .sw.ta { background: var(--surface); border: 1.5px dashed var(--ok); }
.ets { text-align: right; line-height: 1.1; }
.ets b { font: 800 1.15rem var(--font-head); display: block; }
.ets small { color: var(--muted); font-size: 0.7rem; white-space: nowrap; }
.eta { grid-column: 2 / 4; display: flex; flex-wrap: wrap; }
@media (max-width: 700px) { .et { grid-template-columns: minmax(0, 1fr) 64px; } .etn { grid-column: 1 / -1; } .eta { grid-column: 1 / -1; } }

/* 7 · matrix */
.hist { display: flex; gap: 3px; align-items: flex-end; height: 110px; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 18px 12px 22px; margin: 12px 0 4px; }
.hb { flex: 1; height: 100%; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; position: relative; }
.hb i { display: block; width: 100%; background: color-mix(in srgb, var(--ok) 60%, var(--surface)); border-radius: 3px 3px 0 0; min-height: 0; }
.hb.r i { background: color-mix(in srgb, var(--bad) 65%, var(--surface)); }
.hb b { position: absolute; font: 700 0.7rem var(--font-mono); bottom: calc(100% + 0px); }
.hb small { position: absolute; bottom: -18px; font: 0.68rem var(--font-mono); color: var(--muted); }
.mx { display: grid; gap: 2px; min-width: 560px; }
.mr { display: grid; grid-template-columns: minmax(170px, 270px) repeat(@@NET@@, 20px) 38px; gap: 2px; align-items: center; }
.mr .ct { margin: 0; justify-self: start; }
.mr.hd { position: sticky; top: 0; }
.mh { font-size: 0.85rem; text-align: center; }
.mc { height: 18px; border-radius: 4px; background: color-mix(in srgb, var(--muted) 13%, var(--surface)); }
.mc.on { background: var(--c); }
.mn { font: 700 0.8rem var(--font-mono); text-align: right; }
.keys { margin-top: 10px; }
@media (max-width: 700px) { .mx { min-width: 0; } .mr { grid-template-columns: minmax(96px, 1fr) repeat(@@NET@@, 12px) 22px; gap: 1px; } .mh { font-size: 0.6rem; } .mc { height: 14px; border-radius: 2px; } .mr .ct { font-size: 0.68rem; } .mr .ct .coin, .mr .ct .star, .mr .ct .was { display: none; } }

/* 8, 9 */
.empty { display: flex; gap: 14px; align-items: center; background: var(--surface); border: 1px dashed var(--line); border-radius: 12px; padding: 18px 20px; color: var(--muted); }
.empty .spin { font-size: 2rem; }
.empty b { color: var(--ink); font-family: var(--font-head); }
.empty p { margin: 4px 0 0; font-size: 0.9rem; }
.mv { display: grid; grid-template-columns: 150px minmax(0, 1fr); gap: 10px; align-items: start; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 8px 12px; margin: 6px 0; }
.mv.down { border-left: 5px solid var(--info); } .mv.up { border-left: 5px solid var(--warn); }
.mvh { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.mvh .coin { font-size: 1.5rem; }
.mvh i { font: 800 1.3rem var(--font-head); font-style: normal; }
.mv.down .mvh i { color: var(--info); } .mv.up .mvh i { color: var(--warn); }
.mvh small { width: 100%; color: var(--muted); font-size: 0.78rem; }
@media (max-width: 620px) { .mv { grid-template-columns: 1fr; } .mvh small { width: auto; } }
.dif { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 8px 12px; margin: 6px 0; }
.pair2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; font-size: 0.85rem; }
del { background: var(--bad-soft); color: var(--bad); }
ins { background: var(--ok-soft); color: var(--ok); text-decoration: none; }

/* popup */
.pop { position: fixed; inset: 0; z-index: 50; background: var(--scrim); display: grid; place-items: center; padding: 16px; }
.pop[hidden] { display: none; }
.pop-card { --c: var(--c-code); background: var(--surface); color: var(--ink); border-radius: 14px; border-top: 6px solid var(--c); padding: 16px 20px 18px; max-width: 520px; width: 100%; max-height: 86vh; overflow: auto; position: relative; box-shadow: 0 10px 40px rgba(0,0,0,.3); }
.pop-card h4 { font-size: 1.2rem; margin: 0 28px 8px 0; }
.pop-card .x { position: absolute; top: 8px; right: 10px; border: 0; background: none; font-size: 1.5rem; color: var(--muted); cursor: pointer; }
.pop-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; }
.pop-d { font-size: 0.92rem; }
.pop-et { font-size: 1.1rem; letter-spacing: 2px; }
.flag { color: var(--warn); font-size: 0.86rem; }
"""

JS = """
const POPS = @@POPS@@, pop = document.getElementById('pop');
document.addEventListener('click', (e) => {
  const t = e.target.closest('[data-s]');
  if (t && POPS[t.dataset.s]) { e.preventDefault(); pop.innerHTML = POPS[t.dataset.s]; pop.hidden = false; return; }
  if (!pop.hidden && (!e.target.closest('.pop-card') || e.target.closest('.x'))) pop.hidden = true;
});
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') pop.hidden = true; });
"""


def main():
    body = "".join([head_html(),
                    sec_map(), sec_page(), sec_labs(), sec_simple(), sec_enough(), sec_extra(), sec_overlap(), sec_changed()])
    css = (CSS.replace("@@LIGHT@@", vars_css(LIGHT, COIN_L)).replace("@@DARK@@", DARK_BASE).replace("@@NET@@", str(N_ET)))
    hatch = ('<svg width="0" height="0" style="position:absolute"><defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" '
             'patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--surface)"/><rect width="3" height="6" '
             'fill="color-mix(in srgb, var(--c-code) 55%, var(--surface))"/></pattern></defs></svg>')
    page = f"""<!doctype html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>База гри #398</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=Manrope:wght@600;700;800&display=swap">
<style>{css}</style></head>
<body>{hatch}<div class="page">
{body}
<footer>Зібрано <code>pages/base/build.py</code> з <code>.dev/.drafts/T398/data</code> (cards.before / after, ladder.after, hours, audit),
<code>data/catalog/games.yaml</code> і {N_ET} еталонів <code>data/catalog/templates</code>; шкала оцінок і ціни монеток — <code>app/api/grading.py</code>.
Скільки студентів обрали гру — з брифу T398.</footer>
</div>
<div id="pop" class="pop" hidden></div>
<script>{JS.replace("@@POPS@@", json.dumps(POPS, ensure_ascii=False))}</script>
</body></html>"""
    (HERE / "page.html").write_text(page.replace("ʼ", "’"))  # the web font has no U+02BC
    print(f"page.html: {len(page) // 1024} KB · {len(core)} core cards · {W_ALL:g} 🌱 · median share {P_MED:.2f} · rare {len(rare)}")


if __name__ == "__main__":
    main()
