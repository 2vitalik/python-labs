"""T398 · the page «Баланс монеток #398 рев’ю»: how coins become a grade, what changed in the balance, the block by the
wallet, the answers, the online defence as a ceiling, the audit's counters, the checks. Read-only.
From the repository root:  build.py [--data DIR] [--out FILE]   (data — .dev/.drafts/T398/data, out — page.html here).
Every number of the catalog and the ladder comes from the data; the pictures of img/ go inside the page as data URIs."""
import argparse
import base64
import html
import json
import re
import statistics
import sys
from collections import Counter
from difflib import SequenceMatcher
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import yaml

sys.path.insert(0, "app/api")
from grading import BANDS, GOLD, LABS, SCALE, SINCE, TOP, WOOD, grade  # noqa: E402
from pricing import factor, worth  # noqa: E402

HERE = Path(__file__).parent
IMG = HERE.parents[1] / "img"
ap = argparse.ArgumentParser()
ap.add_argument("--data", default=".dev/.drafts/T398/data")
ap.add_argument("--out", default=str(HERE / "page.html"))
args = ap.parse_args()
D = Path(args.data)

# the neighbour pages: (title, address, icon, what is there); «#» until they are published
LINKS = {
    "coins": ("Монетки за номіналами", "https://claude.ai/artifact/5w3gWjazNYX1xYkgW2Jqmh", "🪙", "кожна монетка: скільки карток, за що, що подешевшало"),
    "base": ("База гри", "https://claude.ai/artifact/4kevknR4tFaRr6rvgu5ody", "★", "картки основи: з чого складається найпростіша гра"),
    "asked": ("За запитом", "https://claude.ai/artifact/PzfB4phSG7WpAjpfKSXg2B", "📨", "картки поза основою: шлях запиту, що відкрити всім"),
}
# how it was checked, what was not, what waits for the teacher — from the report (T398) and the choices (T399)
SMOKES = [("smoke_grading", "19/19"), ("smoke_tiers", "45/45"), ("smoke_games", "250/250"), ("smoke_asks", "73/73"), ("smoke_ai", "65/65"),
          ("smoke_sandbox", "32/32"), ("smoke_moments", "21/21"), ("smoke_states", "14/14"), ("smoke_proof", "31/31"),
          ("smoke_card_history", "19/19"), ("smoke_teacher_edit", "23/23")]
CHECKS = {
    "checked": [
        "Збірка фронту — після кожної правки.",
        "Блок біля гаманця — на основному дев-сайті, окремим headless Chrome: під викладачем (<code>demo.tanks</code>, <code>demo.chess</code>, "
        "<code>demo.rogue</code>) і під студентом (<code>demo.chess</code>, <code>demo.sketch</code>) з обома підказками; консоль чиста.",
        "«Бали» — знімок локальної сторінки гостем і викладачем.",
        "Вердикти рецензентів: <code>check.py</code> зелений для всіх семи файлів; вибірково звірено 8 латок скупчень і 11 правок — зміст збережено.",
        "<code>apply.py</code> удруге змінює 0 карток; <code>refs.py</code> — жодна назва в «ялинках» не веде на архівну чи перейменовану картку.",
        "Сторінки-огляди — знімки у світлій і темній темі на 1200 і 390 px.",
    ],
    "unchecked": [
        "Усі нові описи не прочитано — лише вибірку з девʼятнадцяти; повний список — на сторінці «За запитом» і в <code>/tasks/history</code>.",
        "Сервер: там нічого не змінено; каталог, «Бали» й блок оцінки — старі.",
        "Як блок читають справжні студенти — заявок на сервері майже нема.",
        "Стеля захисту й мінус 3 за дедлайн у числі оцінки не рахуються — лише нагадуються рядком.",
        "Еталони ігор не правлено — драбина рахує їх як є.",
        "Минулі дедлайни рахуються за нинішніми цінами й статусами карток.",
        "Safari, Firefox, справжній телефон.",
    ],
    # T399: the six main questions; everything already works by «a»
    "waits": [
        ("Q1", "Запити в «заявлено», в оцінці й у темпі", "одне число, запити всередині"),
        ("Q2", "Теми лаб — на сходинку дешевші", "так"),
        ("Q3", "Золото — лише алгоритмам", "так: золото однаково в усіх іграх"),
        ("Q4", "Онлайн-захист як стеля", "лише попереджати: список у «Зводі»"),
        ("Q5", "«Бали» на сервер", "чекаю твого слова, переношу однією командою"),
        ("Q17", "Рендери — назад в основу?", "лишити за запитом"),
    ],
    "next": [
        "<b>Ти:</b> погляд на сторінки; <code>http://localhost:5030/students/demo.chess</code> і <code>http://localhost:5030/score</code>; T399 — насамперед Q1–Q5 і Q17.",
        "<b>Деплой python</b> привезе все разом: каталог, блок оцінки, <code>GRADE_SCALE=open</code>. «Бали» на сервер — окремо, на твоє слово.",
        "<b>Нагадати про сотню</b> ближче до оцінювання: якщо сильні не доходять до 96+, зробити верх удвічі дешевшим.",
        "<b>Далі я, за словом:</b> «Бали» на сервер (XS) · список «темп від 80 без запису на захист» у «Зводі» (S) · еталони за списком аудиту (S) · "
        "«що далі для моєї гри» біля гаманця (S–M) · стеля захисту й мінус 3 у числі оцінки (S).",
    ],
}
# the audit's showcase: a card, what went wrong, the report's one line
HIGHLIGHTS = [
    ("ai-minimax", "Золото закривалось за годину", "у кожної золотої картки тепер мінімум-алгоритм"),
    ("gui-render", "Рендери", "лічильні ознаки замість «виглядає як гра»"),
    ("main-menu", "Вікна-заглушки", "екран із назвою й кнопкою «назад» більше не закриває тип вікна"),
    ("movement-animation", "Гумові ефекти", "названо мінімум: кадри, події, частинки"),
    ("stat-speed", "Картка основи за число", "«Швидкість» давала монетку за запис «1»"),
    ("extra-level", "Новий рівень", "лічильний критерій замість «не копія»"),
]
FLAG_NAME = {"elastic": "гумова: без мінімуму", "overlap": "перетин із сусідом", "vague": "нечіткий опис", "price": "ціна",
             "title": "назва", "quality": "оцінка якості в описі"}
STUDENTS = {"snake": 9, "maze": 9, "sokoban": 6, "pac-man": 5, "battle-city": 4, "2048": 3, "pvz-lite": 3, "paper-puzzles": 2,
            "chess": 2, "inertia": 2, "boulder-dash": 2, "minesweeper": 2, "bomberman": 2, "frogger": 1, "mined-out": 1, "lode-runner": 1}
COINS = list(WOOD)
ICON = {"wood": "🌱", "tin": "📎", "bronze": "🥉", "silver": "🥈", "gold": "🥇", "crown": "👑"}
COIN_NAME = {"wood": "деревʼяна", "tin": "оловʼяна", "bronze": "бронзова", "silver": "срібна", "gold": "золота", "crown": "корона"}
COIN_WHAT = {"wood": "слово опису, одна умова, лічильник, конструкція Python у коді",
             "tin": "правило зі станом, вікно зі змістом, більші завдання з тем лаб",
             "bronze": "механіка з кількома учасниками: погоня, штовхання, портали, постріл",
             "silver": "підсистема: збереження, редактор рівнів, GUI-рендер, 3D-поле",
             "gold": "алгоритм: пошук шляху, мінімакс, генерація, розвʼязувач", "crown": "виняткове завдання"}
DEFENCE = [(60, 70, "🎬", "лише відео-демка"), (70, 80, "💬", "асинхронний захист"), (80, TOP, "🎙️", "онлайн-захист")]
HOURS_PER_WOOD = 0.5  # the law of price: 🌱 — up to half an hour of a first-year student
RECIPES = [("ворог, що йде на гравця", ["role-enemy", "chase-greedy", "touch-death"]),
           ("ключ і двері", ["role-pickup", "role-gate", "key-and-door"]),
           ("постріл", ["role-projectile", "projectile-shot", "stat-damage"]),
           ("бонус на час", ["role-pickup", "temporary-modes", "stat-duration"]),
           ("меню паузи", ["game-pause", "pause-menu"]),
           ("розумний ворог: пошук шляху", ["chase-bfs"]),
           ("ще один ворог із тими самими механіками", [])]
ROUNDED_UP = ["key-and-door", "teleport-pair", "chase-greedy"]  # stayed 🥉 though the reviewers gave them less
CORE_LEVELS, LEVELS_SHOWN = 2, 20  # the core's two level cards pay the first two levels; the picture goes to twenty
OPTIONS = [
    ("A", "Як оголошено + попередити", "у «Зводі» — список «темп від 80, на захист не записаний» за два тижні до кінця", "ok",
     "правило те саме, про стелю ніхто не дізнається в останній день"),
    ("B", "Коротка розмова на 80–89", "10–15 хвилин: запустити гру, пояснити дві картки зі свого гаманця, змінити одну річ наживо; повний захист — на 90+", "ok",
     "дешевше за повний захист, а авторство видно"),
    ("C", "Форс-мажор", "онлайн-захист можна скласти до виставлення оцінки, і після останнього дедлайну", "ok",
     "сильний студент не губить 80+ через розклад"),
    ("D", "Мʼяка стеля", "без онлайн-захисту частина понад 79 рахується на чверть", "no", "80+ без перевірки"),
    ("E", "Асинхронна «жива правка»", "індивідуальне завдання на зміну гри, запис екрана за добу; відкриває 80–84", "later",
     "ще одна процедура; варто, якщо захистів забагато"),
]
VERDICT_CHIP = {"ok": ("раджу", "ok"), "no": ("ні", "bad"), "later": ("пізніше", "warn")}


def load(name, empty=None):
    p = D / name
    return json.loads(p.read_text()) if p.exists() and p.read_text().strip() else empty


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def n1(x) -> str:
    """61.2 → «61,2», 68.0 → «68»."""
    return f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",")


def plural(n, one, few, many) -> str:
    n = abs(int(n))
    return one if n % 10 == 1 and n % 100 != 11 else few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many


def need(g) -> float:
    """How many 🌱 a grade takes — the scale read backwards."""
    for (w0, g0), (w1, g1) in zip(SCALE, SCALE[1:]):
        if g <= g1:
            return w0 + (w1 - w0) * (g - g0) / (g1 - g0)
    return SCALE[-1][0]


def w(c) -> float:
    return WOOD[c["coin"]] * (c.get("amount") or 1) if c and c.get("coin") else 0


def image(name) -> str:
    p = IMG / name
    return f"data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}" if p.exists() else ""


before = {c["slug"]: c for c in load("cards.before.json", [])}
after = {c["slug"]: c for c in load("cards.after.json", [])}
lad0, lad1 = load("ladder.before.json"), load("ladder.after.json")
hours = load("hours.json", {})
legacy = load("legacy2024.json", {})
audit = load("audit.json", {}) or {}
active = {s: c for s, c in after.items() if c["status"] == "active"}
heads = {c["parent"] for c in active.values() if c["parent"]}
cards_now = [c for c in active.values() if c["slug"] not in heads]
n_core = sum(c["core"] for c in cards_now if c["coin"])
n_asked = sum(not c["core"] for c in cards_now)
games = {g["slug"]: g for g in yaml.safe_load(Path("data/catalog/games.yaml").read_text())}
m = re.search(r"WHY_MIN, WHY_MAX = (\d+)", Path("app/api/claims_clean.py").read_text())
WHY_MIN = int(m[1]) if m else None


def med(lad, key) -> float:
    return statistics.median(e[key] for e in lad["etalons"])


# the price changes: coin, steps of repeats
RANK = {k: i for i, k in enumerate(COINS)}
coin_moved = [s for s in after if s in before and after[s]["coin"] != before[s]["coin"]]
steps_moved = [s for s in after if s in before and ((after[s]["tiers"] or []) != (before[s]["tiers"] or []) or after[s]["max_count"] != before[s]["max_count"])]
priced = sorted(set(coin_moved) | set(steps_moved))
TOPC = ("gold", "crown")
gold_was = sum(c["coin"] in TOPC for c in before.values() if c["status"] == "active")
gold_now = sum(c["coin"] in TOPC for c in active.values())
off_gold = [s for s in coin_moved if before[s]["coin"] in TOPC and RANK.get(after[s]["coin"], -1) < RANK[before[s]["coin"]]]
# the audit: what the reviewers marked, what changed in the base
reviews = audit.get("reviews") or {}
clusters = audit.get("clusters") or []
questions = audit.get("questions") or []
active_was = [s for s, c in before.items() if c["status"] == "active"]
reworded = [s for s in active_was if s in after and (after[s]["description"] != before[s]["description"] or after[s]["title"] != before[s]["title"])]
renamed = [s for s in reworded if after[s]["title"] != before[s]["title"]]
merged = [s for s in active_was if after.get(s, {}).get("status") != "active"]
patches = sum(len(c.get("patches") or {}) for c in clusters)
flags = Counter(f for r in reviews.values() for f in r.get("flags") or [])
audit_prices = [s for s in coin_moved if reviews.get(s, {}).get("action") == "edit" and "price" in (reviews.get(s, {}).get("flags") or [])]
reviewers = {r["group"] for r in reviews.values() if r.get("group") and not r["group"].startswith("zz")}
S0, S1 = lad0["steps"], lad1["steps"]
ALL_LABS, FULL_ALL = 1, 5  # the steps «усі теми лаб, гри майже нема» and «повна класична гра + усі теми лаб» in ladder.py's order


# ——— 2 · the ladder of grades ———
def x(g) -> float:
    return (g - BANDS[0][0]) / (TOP - BANDS[0][0]) * 100


def band_of(g) -> str:
    return next((coin for (g0, coin), g1 in zip(BANDS, [b[0] for b in BANDS[1:]] + [TOP + 1]) if g0 <= g < g1), BANDS[-1][1])


def bands_bg() -> str:
    ends = [b[0] for b in BANDS[1:]] + [TOP]
    return "".join(f'<i class="bbg k-{coin}" style="left:{x(g0):.2f}%;width:{x(g1) - x(g0):.2f}%"></i>' for (g0, coin), g1 in zip(BANDS, ends))


def guides(marks=(60, 70, 75, 80), key=(75, 80)) -> str:
    return "".join(f'<i class="gd{" key" if g in key else ""}" style="left:{x(g):.2f}%"></i>' for g in marks)


def ladder() -> str:
    ends = [b[0] for b in BANDS[1:]] + [TOP]
    need_row = "".join(f'<span class="tk" style="left:{x(g):.2f}%">{need(g):g}</span>' for g in range(60, TOP + 1, 5))
    bands = "".join(f'<div class="band k-{coin}{" narrow" if x(g1) - x(g0) < 15 else ""}" style="left:{x(g0):.2f}%;width:{x(g1) - x(g0):.2f}%"><b>{ICON[coin]}</b>'
                    f'<small>{WOOD[coin]} 🌱</small></div>' for (g0, coin), g1 in zip(BANDS, ends))
    marks = sorted({b[0] for b in BANDS} | {TOP, GOLD["over"]} | {d[0] for d in DEFENCE})
    axis = "".join(f'<span class="tk g" style="left:{x(g):.2f}%">{g}</span>' for g in marks)
    caps = "".join(f'<div class="cap" style="left:{x(a):.2f}%;width:{x(b) - x(a):.2f}%"><span>{ic} <span class="long">{esc(t)}</span><small>{a}–{b - 1 if b < TOP else TOP}</small></span></div>'
                   for a, b, ic, t in DEFENCE)
    gold = (f'<div class="goldcap" style="left:{x(GOLD["over"]):.2f}%;width:{x(TOP) - x(GOLD["over"]):.2f}%">'
            f'<span>🥇 <span class="long">понад {GOLD["over"]} — </span>за золотом</span></div>')
    rows = []
    for s0, s1 in zip(S0, S1):
        a, b = s0["grade"], s1["grade"]
        lo, hi = min(a, b), max(a, b)
        arrow = (f'<i class="ar {"right" if b > a else "left"}" style="left:{x(lo):.2f}%;width:{x(hi) - x(lo):.2f}%"></i>' if abs(b - a) >= 0.3 else "")
        rows.append(f'<div class="lrow step"><div class="lname"><b>{esc(s1["name"])}</b><small>{s0["wood"]:g} → {s1["wood"]:g} 🌱 · '
                    f'{n1(a)} → <b>{n1(b)}</b></small></div><div class="ltrack">{bands_bg()}{guides()}{arrow}'
                    f'<i class="dt was" style="left:{x(a):.2f}%"></i><i class="dt now k-{band_of(b)}" style="left:{x(b):.2f}%"></i>'
                    f'<span class="dv" style="left:{x(b):.2f}%">{n1(b)}</span></div></div>')
    crossed = []
    top = max(s1["grade"] for s1 in S1)
    for line in (75, 80):
        moved = [(s0, s1) for s0, s1 in zip(S0, S1) if s0["grade"] >= line > s1["grade"] - 1]  # dropped under the line or onto it
        if not moved:
            continue
        what = " · ".join(f'«{esc(s1["name"])}» {n1(s0["grade"])} → <b>{n1(s1["grade"])}</b>, '
                          + ("тепер нижче" if s1["grade"] < line else "тепер на межі") for s0, s1 in moved)
        tail = f'. Найвища сходинка — {n1(top)}: на {line} треба власні фішки понад повну класичну гру' if top < line else ""
        crossed.append(f'<div class="cross"><b>{line}</b><span>{what}{tail}</span></div>')
    gold_rule = "".join(f'<span class="gq"><b>🥇×{k}{"+" if k == GOLD["cards"] else ""}</b><i><u style="width:{k / GOLD["cards"] * 100:.0f}%"></u></i>'
                        f'{k / GOLD["cards"] * 100:.0f} %</span>' for k in range(GOLD["cards"] + 1))
    return f"""
<div class="lad">
  <div class="lrow"><div class="lname">треба 🌱</div><div class="ltrack t-need">{need_row}</div></div>
  <div class="lrow"><div class="lname">1 бал коштує</div><div class="ltrack t-band">{bands}</div></div>
  <div class="lrow"><div class="lname">оцінка</div><div class="ltrack t-axis">{axis}</div></div>
  <div class="lrow"><div class="lname">стеля захисту</div><div class="ltrack t-cap">{caps}</div></div>
  <div class="lrow"><div class="lname">золото</div><div class="ltrack t-cap">{gold}</div></div>
  <div class="lrow sep"><div class="lname"></div><div class="lkey"><span><i class="dt was"></i> було</span><span><i class="dt now k-silver"></i> стало (колір — монетка бала)</span><span><i class="gd key"></i> лінії 75 і 80</span></div></div>
  {''.join(rows)}
</div>
<p class="capkey">{' · '.join(f'{ic} {a}–{b - 1 if b < TOP else TOP} — {esc(t)}' for a, b, ic, t in DEFENCE)}</p>
<div class="crosses">{''.join(crossed)}</div>
<div class="goldrule"><span class="gl">понад {GOLD['over']} рахує золото — скільки золотих карток, така частка:</span>{gold_rule}</div>"""


# ——— 3 · what a wallet is made of ———
SEG = {"must": "обовʼязкове з тем лаб", "extra": "додаткове з тем лаб", "words": "слова опису гри", "base": "таски основи ★",
       "asked": "картки за запитом", "gap": "різниця медіан"}


def parts(step, lad) -> list:
    n, L = step["name"], lad["labs"]
    out = [("must", L["must"])] + ([("extra", L["extra"])] if "усі теми" in n else [])
    if "найпростіша" in n:
        game, whole = [("words", med(lad, "words_core")), ("base", med(lad, "base"))], lad["median"]["core"]
    elif "повна" in n:
        game, whole = [("words", med(lad, "words")), ("base", med(lad, "base")), ("asked", med(lad, "asked"))], lad["median"]["game"]
    else:
        game, whole = [], 0
    gap = whole - sum(v for _, v in game)
    return out + game + ([("gap", gap)] if gap > 0 else [])


def stacks() -> str:
    top = max(s["wood"] for s in S0 + S1)
    out = []
    for s0, s1 in zip(S0, S1):
        bars = []
        for tag, s, lad in (("було", s0, lad0), ("стало", s1, lad1)):
            ps = parts(s, lad)
            tot = sum(v for _, v in ps)
            segs = "".join(f'<i class="sg {k}" style="flex-basis:{v / tot * 100:.2f}%" title="{esc(SEG[k])}: {v:g} 🌱">{v:g}</i>' for k, v in ps if v)
            bars.append(f'<div class="wrow{" was" if tag == "було" else ""}"><span class="wt">{tag}</span>'
                        f'<div class="wtrack"><div class="wbar" style="width:{tot / top * 100:.2f}%">{segs}</div></div>'
                        f'<span class="wsum"><b>{s["wood"]:g}</b> 🌱 → <b>{n1(s["grade"])}</b></span></div>')
        out.append(f'<div class="wstep"><h4>{esc(s1["name"])}</h4>{"".join(bars)}</div>')
    legend = "".join(f'<span><i class="sg {k}"></i>{esc(t)}</span>' for k, t in SEG.items())
    return f'<div class="wlegend">{legend}</div><div class="wsteps">{"".join(out)}</div>'


# ——— 4 · the 17 classic games ———
def games_chart() -> str:
    L0, L1 = lad0["labs"], lad1["labs"]
    e0 = {e["game"]: e for e in lad0["etalons"]}
    rows, vals = [], []
    for e in lad1["etalons"]:
        b = e0.get(e["game"], e)
        now = [grade(e["all"], e["gold"]), grade(e["all"] + L1["must"], e["gold"]), grade(e["all"] + L1["must"] + L1["extra"], e["gold"])]
        was = [grade(b["all"], b["gold"]), grade(b["all"] + L0["must"], b["gold"]), grade(b["all"] + L0["must"] + L0["extra"], b["gold"])]
        rows.append((e, now, was))
        vals += now + was
    lo, hi = min(5 * int(min(vals) // 5), 70), max(5 * -int(-max(vals) // 5), 80)
    gx = lambda g: (g - lo) / (hi - lo) * 100  # noqa: E731
    rows.sort(key=lambda r: (-STUDENTS.get(r[0]["game"], 0), r[0]["game"]))
    ticks = "".join(f'<span class="tk" style="left:{gx(g):.2f}%">{g}</span>' for g in range(lo, hi + 1, 5))
    lines = "".join(f'<i class="gd{" key" if g in (75, 80) else ""}" style="left:{gx(g):.2f}%"></i>' for g in (70, 75, 80))
    ends = [bb[0] for bb in BANDS[1:]] + [TOP]
    bg = "".join(f'<i class="bbg k-{coin}" style="left:{max(gx(g0), 0):.2f}%;width:{max(min(gx(g1), 100) - max(gx(g0), 0), 0):.2f}%"></i>'
                 for (g0, coin), g1 in zip(BANDS, ends) if gx(g1) > 0 and gx(g0) < 100)
    out = []
    for e, now, was in rows:
        g = games.get(e["game"], {})
        n = STUDENTS.get(e["game"], 0)
        who = f'<span class="ppl" title="студентів обрали">{"●" * min(n, 9)}<b>{n}</b></span>' if n else '<span class="ppl none">ще ніхто</span>'
        dots = "".join(f'<i class="gdot o{i}" style="left:{gx(v):.2f}%"></i>' for i, v in enumerate(was))
        dots += f'<i class="gline" style="left:{gx(now[0]):.2f}%;width:{gx(now[2]) - gx(now[0]):.2f}%"></i>'
        dots += "".join(f'<i class="gdot n{i}" style="left:{gx(v):.2f}%"></i>' for i, v in enumerate(now))
        diff = f'<s>{n1(was[2])}</s> → ' if abs(was[2] - now[2]) >= 0.05 else ""
        gold = f' <span class="chip warn" title="золотих карток в еталоні">🥇{e["gold"]}</span>' if e["gold"] else ""
        out.append(f'<div class="grow"><div class="gname"><b>{esc(g.get("icon", ""))} {esc(g.get("title", e["game"]))}</b>{who}</div>'
                   f'<div class="gtrack">{bg}{lines}{dots}</div><div class="gval">{diff}<b>{n1(now[2])}</b>{gold}</div></div>')
    return f"""
<div class="gchart">
  <div class="gkey"><span><i class="gdot n0"></i> сама гра</span><span><i class="gdot n1"></i> + обовʼязкове з тем лаб</span><span><i class="gdot n2"></i> + усі теми лаб</span><span><i class="gdot o2"></i> було</span><span class="ppl">●<b>N</b> студентів обрали</span></div>
  <div class="grow head"><div class="gname"></div><div class="gtrack axis">{ticks}</div><div class="gval">усі теми</div></div>
  {''.join(out)}
  <div class="grow head"><div class="gname"></div><div class="gtrack axis">{ticks}</div><div class="gval"></div></div>
</div>"""


# ——— 5 · Snake: full and simplest ———
cards_any = {c["slug"]: c for c in after.values() if c["status"] == "active"}
SUB_KIND = {"roles": "role", "params": "stat"}
by_opt = {}
for c in cards_any.values():
    if c["opt"]:
        by_opt.setdefault(("fieldopt" if c["zone"] == "field" else SUB_KIND.get(c["subzone"], ""), c["opt"]), c["slug"])


def used(t: dict) -> set:
    """The cards an etalon claims — as ladder.py counts them."""
    slug = lambda v: v if isinstance(v, str) else v.get("slug", "")  # noqa: E731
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
        out |= {slug(v) for v in e.get("claims") or []}
    for part in ("windows", "levels", "rules"):
        for it in t.get(part) or []:
            out |= {it.get("task", "")} | {slug(v) for v in it.get("claims") or []}
    out |= {slug(v) for v in t.get("claims") or []}
    return {s for s in out if s in cards_any}


def word(c) -> bool:
    return bool(c["zone"] == "field" and c["opt"]) or c["subzone"] in ("roles", "params") or "window" in (c["tags"] or []) or c["kind"] == "window"


def tile(c) -> str:
    core = c["core"]
    return (f'<span class="ct k-{c["coin"] or "none"}{" core" if core else ""}" title="{esc(c["description"][:220])}">'
            f'{"★ " if core else ""}<i class="ci">{ICON.get(c["coin"], "∅")}</i>{esc(c["title"])}<small>{w(c):g}</small></span>')


def snake(slug="snake") -> str:
    p = Path(f"data/catalog/templates/{slug}.yaml")
    u = [cards_any[s] for s in used(yaml.safe_load(p.read_text())) if cards_any[s]["zone"] != "code"]
    L = lad1["labs"]
    g = games.get(slug, {})
    cols = []
    for core, title, cls in ((True, "в основі — студент заявляє сам", "core"), (False, "поза основою — за запитом", "ask")):
        cs = sorted((c for c in u if c["core"] == core), key=lambda c: (-w(c), c["title"]))
        tot = sum(w(c) for c in cs)
        groups = "".join(f'<p class="kicker">{h} · {sum(w(c) for c in grp):g} 🌱</p><div class="tiles2">{"".join(tile(c) for c in grp)}</div>'
                         for h, grp in (("слова опису", [c for c in cs if word(c)]), ("таски", [c for c in cs if not word(c)])) if grp)
        cols.append((tot, f'<div class="box half {cls}"><h4>{esc(title)}</h4><p class="bigsum"><b>{tot:g} 🌱</b> · {len(cs)} '
                     f'{plural(len(cs), "картка", "картки", "карток")}</p>{groups}</div>'))
    core_w, all_w = cols[0][0], cols[0][0] + cols[1][0]
    simple = (f'<div class="vs"><div class="vsi s"><span class="kicker">найпростіша гра з основи</span><b>{core_w:g} 🌱</b>'
              f'<span>сама — {n1(grade(core_w))} · з усіма темами лаб — <b>{n1(grade(core_w + L["must"] + L["extra"]))}</b></span></div>'
              f'<div class="vsi f"><span class="kicker">повна класична {esc(g.get("title", slug))}</span><b>{all_w:g} 🌱</b>'
              f'<span>сама — {n1(grade(all_w))} · з усіма темами лаб — <b>{n1(grade(all_w + L["must"] + L["extra"]))}</b></span></div></div>')
    return simple + f'<div class="pair">{cols[0][1]}{cols[1][1]}</div>'


# ——— 6 · the block by the wallet ———
CALLOUTS = [
    ("grade", "«заявлено»", "сума всіх заявок разом із запитами: запит чекає твого слова так само, як звичайна заявка"),
    ("grade", "«з них за запитом · N 🌱 — чекає викладача»", "скільки із заявленого — картки поза основою"),
    ("grade", "«оцінка зараз» і підказка «до N ще X 🌱»", "оцінка за шкалою; підказка — скільки до наступних пʼяти балів; під мишкою, на телефоні — дотиком"),
    ("grade", "дрібний рядок під оцінкою", "«70+ — з асинхронним» чи «80+ — з онлайн-захистом», коли оцінка туди дійшла; "
     f"«понад {GOLD['over']} рахує золото», коли стримує золото; «пропущений дедлайн — мінус 3»"),
    ("pace", "рядок найближчого дедлайну", "«зараз N 🌱» і темп «на …» — куди веде заявлене, якщо далі так само"),
    ("pace", "підказка «до темпу на N ще X 🌱»", "скільки ще до наступних пʼяти балів темпу на цей дедлайн; під мишкою, на телефоні — дотиком"),
]
WAS = ["«оцінка · бачиш лише ти» — студент її не бачив",
       "«за запитом · N 🌱» стояло окремо, поза «заявлено»",
       "«до 90 ще N 🌱» — до зламу шкали, часто далеко",
       "темп з першого дедлайну, хоча карток тоді на сайті ще не було"]


def shot(name, alt, cls="") -> str:
    src = image(name)
    if not src:
        return f'<div class="noimg">знімка <code>img/{esc(name)}</code> ще нема</div>'
    return f'<a class="zoom {cls}" href="#"><img src="{src}" alt="{esc(alt)}"></a>'


def callouts(kind) -> str:
    items = [(i, t, d) for i, (k, t, d) in enumerate(CALLOUTS, 1) if k == kind]
    return '<ol class="calls">' + "".join(f'<li><b class="cn">{i}</b><div><b>{esc(t)}</b><span>{esc(d)}</span></div></li>' for i, t, d in items) + "</ol>"


def wallet() -> str:
    return f"""
<div class="wshots">
  <article class="wshot was"><header><span class="chip off">було</span><h4>Бачив лише ти</h4></header>
    <div class="side">{shot("wallet-before.png", "Блок біля гаманця до змін: оцінка бачить лише викладач, запити окремо, до 90 ще стільки, темп з першого дедлайну")}
      <ul class="wasl">{''.join(f'<li>{esc(t)}</li>' for t in WAS)}</ul></div></article>
  <article class="wshot now"><header><span class="chip ok">стало</span><h4>Очима студента: оцінка й підказка до наступних пʼяти балів</h4></header>
    <div class="side">{shot("wallet-student-grade-hint.png", "Блок біля гаманця очима студента: заявлено разом із запитами, з них за запитом, оцінка зараз, підказка до наступних пʼяти балів")}
      {callouts("grade")}</div></article>
  <article class="wshot now"><header><span class="chip ok">стало</span><h4>Очима студента: темп на найближчий дедлайн</h4></header>
    {shot("wallet-student-hint.png", "Блок біля гаманця очима студента: рядок найближчого дедлайну і підказка, скільки ще до наступного темпу", "wide")}
    {callouts("pace")}</article>
  <article class="wshot now gold"><header><span class="chip ok">стало</span><h4>Коли стримує золото</h4></header>
    {shot("wallet-student-gold.png", "Блок біля гаманця очима студента: монетки ведуть далі за 85, але понад 85 рахує золото, і підказка каже, скільки золотих карток є", "wide")}
    <p class="gline1"><b>🥇</b> Монеток вистачає далі, але понад {GOLD['over']} рахується лише частка — за золотими картками. І рядок під оцінкою, і підказка на темпі кажуть, скільки їх є з {GOLD['cards']}.</p></article>
</div>"""


# ——— 8 · the answers ———
def chip(c) -> str:
    return f'<i class="cc k-{c["coin"]}" title="{esc(c["title"])}">{ICON[c["coin"]]}</i>' if c and c.get("coin") else ""


def recipes() -> tuple:
    rows, sums = [], []
    for name, slugs in RECIPES:
        cs = [active[s] for s in slugs if s in active]
        tot = sum(w(c) for c in cs)
        if len(cs) > 1:
            sums.append(tot)
        pieces = '<span class="plus">+</span>'.join(f'<span class="rp">{chip(c)}<small>{esc(c["title"])}</small></span>' for c in cs) or '<span class="rp none">нічого нового</span>'
        dots = "".join(f'<i class="k-{c["coin"]}" style="flex:{w(c)}"></i>' for c in cs)
        rows.append(f'<div class="rc{" algo" if any(c["coin"] in TOPC for c in cs) else ""}{" zero" if not cs else ""}"><b class="rn">{esc(name)}</b>'
                    f'<div class="rps">{pieces}</div><b class="rs">{tot:g} 🌱</b><span class="rbar" style="width:{min(tot, 16) / 16 * 100:.0f}%">{dots}</span></div>')
    return "".join(rows), (min(sums), max(sums)) if sums else (0, 0)


def steps_pic(slug, n) -> str:
    b, a = before[slug], after[slug]
    tb, ta = (SimpleNamespace(tiers=c["tiers"] or [], max_count=c["max_count"]) for c in (b, a))
    unit = max(w(b), w(a))
    rows = []
    for tag, c, t in (("було", b, tb), ("стало", a, ta)):
        sq = "".join(f'<i class="k-{c["coin"]}{" z" if not factor(t, k) else ""}" style="--h:{w(c) * factor(t, k) / unit:.3f}"></i>' for k in range(1, n + 1))
        rows.append(f'<div class="sqrow"><span class="wt">{tag} {ICON[c["coin"]]}</span><div class="sqs">{sq}</div><b>{f"{w(c) * worth(t, n):g}".replace(".", ",")} 🌱</b></div>')
    return f'<div class="sqpic"><p class="kicker">{esc(a["title"])} · {n} {plural(n, "заявка", "заявки", "заявок")}</p>{"".join(rows)}</div>'


def answers() -> str:
    rec, (lo, hi) = recipes()
    coin_cnt = {k: [c for c in cards_now if c["coin"] == k] for k in COINS}
    top = max(len(v) for v in coin_cnt.values()) or 1
    coin_rows = "".join(
        f'<div class="cr"><i class="cc k-{k}">{ICON[k]}</i><span class="crn">{len(v) or "—"}</span>'
        f'<span class="crb"><i class="core k-{k}" style="width:{sum(c["core"] for c in v) / top * 100:.1f}%"></i>'
        f'<i class="ask k-{k}" style="width:{sum(not c["core"] for c in v) / top * 100:.1f}%"></i></span>'
        f'<small>{esc(COIN_WHAT[k])}</small></div>' for k, v in coin_cnt.items())
    core_bronze = [c for c in coin_cnt["bronze"] if c["core"]]
    core_rich = sum(c["core"] for k in ("silver", "gold", "crown") for c in coin_cnt[k])
    rich_note = " ".join(t for t in (
        f'{len(core_bronze)} {plural(len(core_bronze), "бронзова", "бронзові", "бронзових")} в основі — бонусна лаба 5.'
        if core_bronze and all("lab5" in (c["tags"] or []) for c in core_bronze) else "",
        f"Усе срібло й золото — за запитом, тож оцінка понад {GOLD['over']} іде через твоє слово." if not core_rich else "") if t)
    leg = legacy.get("coins", {})
    leg_tot = sum(leg.values())
    m1 = lad1["median"]
    wc, wf = med(lad1, "words_core"), med(lad1, "words")
    L = lad1["labs"]
    up = statistics.median(e["words"] + 2 * (e["base"] + e["asked"]) for e in lad1["etalons"])
    up_g, now_g = grade(up + L["must"] + L["extra"]), S1[FULL_ALL]["grade"]
    rounded = "".join(f'<span class="hr">{chip(active[s])}<b>{esc(active[s]["title"])}</b><small>рецензенти: {n1(hours[s])} год</small></span>'
                      for s in ROUNDED_UP if s in active and s in hours)
    per75 = WOOD[band_of(80)]
    gap90 = need(90) - need(75)
    n_tin = int(gap90 // WOOD["tin"])
    frac = {k: {0.25: "¼", 0.5: "½", 0.75: "¾", 1: "усе"}.get(k / LABS, f"{k}/{LABS}") for k in range(1, LABS + 1)}
    dl = "".join(f'<span class="dl{" off" if k < SINCE else ""}"><b>{k}</b><small>{"не рахується" if k < SINCE else frac[k]}</small></span>' for k in range(1, LABS + 1))
    old_marks = [b[0] for b in BANDS[1:]] + [TOP]
    tick = lambda gs, cls: "".join(f'<i class="{cls}" style="left:{x(g):.2f}%"><span>{g}</span></i>' for g in gs)  # noqa: E731
    cards = [
        ("Скільки коштує новий ігровий елемент?",
         f"Платить не елемент, а нове, що він приносить: тип сутності, параметр, механіку. Звичайна фішка — від {lo:g} до {hi:g} 🌱; копія ворога з іншою швидкістю — нуль, проти накручування.",
         f'<div class="rcs">{rec}</div>' + (f'<p class="note">Торік {leg.get("bronze", 0)} з {leg_tot} завдань {legacy.get("year", "")} з монеткою були 🥉; '
                                             f'тепер фішка розкладена на слово, механіку й правило, а сума подібна.</p>' if leg_tot else "")),
        ("Рівні",
         f"Перші {CORE_LEVELS} рівні платить основа. Далі «Ще один рівень» — спадна ціна без межі; «Демка фічі» була діркою: 📎 за кожен запис без межі.",
         steps_pic("extra-level", LEVELS_SHOWN - CORE_LEVELS) + steps_pic("feature-demo", LEVELS_SHOWN)),
        ("Що таке «за запитом»?",
         f"{n_asked} {plural(n_asked, 'картка', 'картки', 'карток')} поза основою. Запит тепер входить у «заявлено», в оцінку й у темп; заявлене все одно чекає твого слова на захисті.",
         '<ol class="flow"><li><b>👩‍🎓 студент</b><span>додає бліду картку з реченням «що саме в моїй грі це робить»'
         + (f" (від {WHY_MIN} знаків)" if WHY_MIN else "") + '</span></li><li><b>🎮 картка одразу в грі</b><span>рахується в «заявлено», оцінці й темпі</span></li>'
         '<li><b>🧑‍🏫 ти, сторінка «Запити»</b><span>✓ зарахувати цьому · 🔓 відкрити всім · ↩ повернути</span></li></ol>'),
        ("За що срібло, за що бронза?",
         "Монетка — час першокурсника. Суцільне — основа, контур — за запитом.",
         f'<div class="crs">{coin_rows}</div>' + (f'<p class="note">{rich_note}</p>' if rich_note else "")),
        ("Чи переводити слова опису на 📎?",
         "Ні. Слово опису — вибір зі списку, годин не коштує. Воно є в кожній грі, тож подорожчання підняло б саме найпростішу гру.",
         ''.join(f'<div class="share"><span>{t}</span><span class="shb"><i style="width:{a / b * 100:.0f}%"></i></span><b>{a / b * 100:.0f} %</b></div>'
                 for t, a, b in (("слова в найпростішій грі", wc, m1["core"]), ("слова в повній класичній", wf, m1["game"])))
         + '<p class="note">медіани 17 еталонів; ціна слова б’є по найпростішій грі вдвічі сильніше</p>'),
        ("Чи зробити фішки дорожчими?",
         f"Не всі разом: якби кожна механіка піднялась на сходинку, повна класична гра з темами лаб знову дала б близько {up_g:.0f} замість {n1(now_g)}. "
         f"Шкала в годинах розумна: 80 — це ≈ {need(80) * HOURS_PER_WOOD:.0f} годин, 90 — ≈ {need(90) * HOURS_PER_WOOD:.0f}.",
         f'<div class="mini"><i class="bbgs">{bands_bg()}</i>{tick([60, 70, 75, 80, 85, 90], "mk lt")}<i class="pt now" style="left:{x(now_g):.2f}%"></i>'
         f'<i class="pt up" style="left:{x(up_g):.2f}%"></i></div><div class="lkey"><span><i class="pt now"></i>зараз {n1(now_g)}</span>'
         f'<span><i class="pt up"></i>усі механіки на сходинку — близько {up_g:.0f}</span></div>'
         f'<p class="note">У сумнівному випадку фішка округлена вгору:</p><div class="hrs">{rounded}</div>'),
        ("Чи накопичать 90+ дрібничками?",
         f"Ні. Від 75 до 90 бал коштує {ICON[band_of(80)]} = {per75} 🌱; на 90 треба ще {gap90:g} 🌱 понад 75 — це {n_tin} оловʼяних карток. "
         f"Понад {GOLD['over']} без {GOLD['cards']} золотих не рахується нічого.",
         f'<div class="tins">{"".join("<i></i>" for _ in range(n_tin))}</div><p class="note">{n_tin} × 📎 — лише від 75 до 90</p>'),
        ("Перші дві лаби",
         f"Темп рахується з {SINCE}-го дедлайну, {LABS}-й — усе. Дедлайн, на який монеток ще не було, пише «монеток ще не було», а не «темп &lt; 60».",
         f'<div class="dls">{dl}</div>'),
        ("Чому було «до 90 ще стільки»?",
         "Сходинки стояли на зламах шкали. Тепер у рядку дедлайну — «зараз N 🌱», а скільки до наступних пʼяти балів — підказкою «до N ще X 🌱» (на телефоні — дотиком).",
         f'<div class="tkrow"><span class="wt">було</span><div class="mini t">{tick(old_marks, "mk")}</div></div>'
         f'<div class="tkrow"><span class="wt">стало</span><div class="mini t">{tick(range(60, TOP + 1, 5), "mk now")}</div></div>'),
        ("Відкрити одразу?",
         "Відкрито, приїде з деплоєм. Недолік один — число без стелі захисту й без мінуса за дедлайни, тому під оцінкою дрібний рядок.",
         '<p><code>GRADE_SCALE=open</code> у <code>app/api/site.env</code></p><p class="quote">80+ — з онлайн-захистом · пропущений дедлайн — мінус 3</p>'),
    ]
    return '<div class="qa">' + "".join(f'<article class="q"><p class="qq">{esc(q)}</p><p class="qa1">{a}</p>{pic}</article>' for q, a, pic in cards) + "</div>"


# ——— 9 · the defence ———
def defence() -> str:
    return '<div class="opts">' + "".join(
        f'<article class="opt {v}"><header><b class="ol">{k}</b><h4>{esc(t)}</h4><span class="chip big {VERDICT_CHIP[v][1]}">{VERDICT_CHIP[v][0]}</span></header>'
        f'<p>{esc(what)}</p><p class="why">{esc(why)}</p></article>' for k, t, what, v, why in OPTIONS) + "</div>"


# ——— 10 · the audit ———
def diff2(old: str, new: str) -> tuple:
    """A word diff: the old text with what went away marked, the new one with what came."""
    a, b = re.findall(r"\S+|\s+", old), re.findall(r"\S+|\s+", new)
    o, n = [], []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        x, y = esc("".join(a[i1:i2])), esc("".join(b[j1:j2]))
        o.append(x if op == "equal" or not x.strip() else f"<del>{x}</del>")
        n.append(y if op == "equal" or not y.strip() else f"<ins>{y}</ins>")
    glue = lambda s, t: re.sub(rf"</{t}>(\s*)<{t}>", r"\1", s)  # noqa: E731
    return glue("".join(o), "del"), glue("".join(n), "ins")


def highlight(slug, title, line) -> str:
    b, a = before[slug], after[slug]
    old, new = diff2(b["description"], a["description"])
    name = esc(a["title"]) if a["title"] == b["title"] else f'<s>{esc(b["title"])}</s> → {esc(a["title"])}'
    return (f'<article class="hl"><header><h4>{esc(title)}</h4><span class="ct k-{a["coin"] or "none"}{" core" if a["core"] else ""}">'
            f'{"★ " if a["core"] else ""}<i class="ci">{ICON.get(a["coin"], "∅")}</i>{name}</span></header><p class="hl1">{esc(line)}</p>'
            f'<div class="dif"><p class="was"><span class="chip off">було</span>{old}</p><p class="now"><span class="chip ok">стало</span>{new}</p></div></article>')


def audit_block() -> str:
    links = "".join(f'<a class="big-link" href="{esc(u)}"><span class="bi">{ic}</span><span><b>{esc(t)}</b><small>{esc(d)}</small></span><span class="go">→</span></a>'
                    for t, u, ic, d in LINKS.values())
    if not reviews and not clusters:
        return ('<div class="pending"><span class="hg">⏳</span><div><b>Аудит ще йде.</b><span>Коли закінчиться, тут будуть лічильники: скільки карток лишено, '
                'виправлено, злито, знято, скільки груп схожих карток і питань до тебе.</span></div></div>') + f'<div class="links">{links}</div>'
    verdicts = Counter(c.get("verdict") for c in clusters)
    acts = Counter(r.get("action") for r in reviews.values())
    core_n = sum(after[s]["core"] for s in reworded)
    chain = [("🔎 шукач скупчень", "весь каталог одразу",
              f'{len(clusters)} скупчень: у {verdicts["boundary"]} названо межу, {verdicts["fine"]} — різна робота, {verdicts["merge"]} — злиття'),
             (f"👥 {len(reviewers)} рецензентів", "за категоріями, кожна активна картка", f'{len(reviews)}: {acts["edit"]} уточнено, {acts["keep"]} лишено'),
             ("🧭 мої рішення", "межі, ціни, питання", f'{len(audit_prices)} {plural(len(audit_prices), "ціна", "ціни", "цін")} від аудиту; {len(questions)} питань — у T399'),
             ("🗄️ база", "кожну зміну відкочує «↩» на /tasks/history",
              f'{len(reworded)} описів і назв; {len(renamed)} нових назв; {len(merged)} {plural(len(merged), "злиття", "злиття", "злиттів")}')]
    chain_html = '<ol class="chain">' + "".join(f'<li><div class="cstep{" end" if i == len(chain) - 1 else ""}"><b>{esc(t)}</b><small>{esc(s)}</small>'
                                                f'<span>{esc(r)}</span></div></li>' for i, (t, s, r) in enumerate(chain)) + "</ol>"
    tiles = [(len(clusters), "скупчень подвійної оплати", "між категоріями", "info"), (patches, "латок від шукача", "межі в описах обох сусідів", "info"),
             (len(reworded), "карток з точнішим описом чи назвою", f"з {len(active_was)} активних", ""),
             (core_n, "з них в основі", "студент заявляє їх сам, без запиту", "warn")]
    tiles_html = "".join(f'<div class="tile {cls}"><b>{v}</b><span>{esc(t)}</span><small>{esc(s)}</small></div>' for v, t, s, cls in tiles)
    shown = [(k, flags.get(k, 0)) for k in FLAG_NAME]
    top = max((v for _, v in shown), default=1) or 1
    bars = "".join(f'<div class="fb"><span>{esc(FLAG_NAME[k])}</span><span class="fbt"><i style="width:{v / top * 100:.1f}%"></i></span><b>{v}</b></div>'
                   for k, v in sorted(shown, key=lambda kv: -kv[1]))
    prices = "".join(f'<span class="pc">{chip(before[s])}<span class="arr">→</span>{chip(after[s])}<b>{esc(after[s]["title"])}</b></span>' for s in audit_prices)
    hls = "".join(highlight(s, t, line) for s, t, line in HIGHLIGHTS if s in before and s in after)
    return f"""{chain_html}<div class="tiles">{tiles_html}</div>
<h3>Що було не так</h3><p class="note">прапорці рецензентів; картка може мати кілька</p><div class="fbars">{bars}</div>
<h3>Найважливіше: було → стало</h3><p class="note">описи карток до і після аудиту; <del>прибране</del> і <ins>додане</ins> підсвічено</p><div class="hls">{hls}</div>
{f'<h3>Ціни від аудиту</h3><p class="note">сусід тієї ж роботи коштує інакше</p><div class="pcs">{prices}</div>' if prices else ""}
<div class="aside"><p><b>Не застосовано — чекає тебе:</b> смерть і поразка в грі з одним життям; «Перший тест» проти «Юніт-тестів»; гіфка-доказ як «Демка фічі»; пʼять цін (T399 Q11, Q13, Q14, Q16).</p>
<p><b>Еталони ігор</b> рецензенти знайшли неточними — не чіпано (T399 Q21): драбина рахує їх як є, тож «повна класична гра» в ній трохи занижена.</p></div>
<div class="links">{links}</div>"""


def checks() -> str:
    ul = lambda items: "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"  # noqa: E731
    smokes = '<div class="smokes">' + "".join(f'<span class="sm"><code>{esc(n)}</code><b>{esc(r)}</b></span>' for n, r in SMOKES) + "</div>"
    waits = '<ul class="qs">' + "".join(f'<li><b class="qn">{q}</b><span><b>{esc(t)}</b><small><span class="chip ok">a</span> {esc(a)}</small></span></li>'
                                       for q, t, a in CHECKS["waits"]) + "</ul>"
    return (f'<div class="pair three"><div class="box now"><h4>✓ Перевірено</h4><p class="note">смоуки на своїх базах, на каталозі після аудиту</p>{smokes}{ul(CHECKS["checked"])}</div>'
            f'<div class="box miss"><h4>○ Не перевірено</h4>{ul(CHECKS["unchecked"])}</div>'
            f'<div class="box todo"><h4>⏸ Чекає на тебе · T399</h4><p class="note">усе вже працює за «a»; мовчання = «a»</p>{waits}</div></div>'
            f'<div class="box next"><h4>→ Що далі</h4>{ul(CHECKS["next"])}</div>')


def score_block() -> str:
    src = image("score-new.png")
    win = f'<div class="tall"><a class="zoom" href="#"><img src="{src}" alt="Сторінка «Бали» на локальному сайті: монетки, оцінка, захисти, темп, дедлайни"></a></div>' if src else \
        '<div class="noimg">знімка <code>img/score-new.png</code> ще нема</div>'
    items = [("💰", "Таблиця монеток", "що зазвичай коштує кожна монетка — словами, не числами"),
             ("🧮", "«разом від початку» — у 🌱", "одна валюта на всю шкалу: 20 → 60 … 424 → 100"),
             ("🏃", "новий розділ «Темп»", f"скільки 🌱 на дедлайни {SINCE} і {LABS} для кожної оцінки")]
    rows = "".join(f'<li><span class="bi">{i}</span><div><b>{esc(t)}</b><span>{esc(d)}</span></div></li>' for i, t, d in items)
    return f"""<div class="scorewrap"><ul class="changes">{rows}</ul>
<div class="note-pub"><p class="kicker">нотатка для «Що змінилось» на сервері — підняти ↑</p>
<p>„Бали“: „Монетки“ зрозуміліше (правила ті самі: один бал — одна монетка свого діапазону), новий розділ „Темп“; у „Моїй грі“ біля гаманця — оцінка й темп</p></div>
<p class="note">Подивитись у себе: <code>http://localhost:5030/score</code>. На сервері сторінка стара.</p></div>{win}"""


CSS = r"""
:root {
  --bg: #f6f4f1; --surface: #ffffff; --ink: #1c2024; --muted: #5a6068; --line: #e3ded6;
  --accent: #c94f18; --accent-soft: #fbe8dd; --brown: #b85a18;
  --ok: #1d7448; --ok-soft: #e2f2e8; --warn: #96580a; --warn-soft: #f9eedb;
  --bad: #b3302a; --bad-soft: #f9e3e1; --info: #2d5aa6; --info-soft: #e6edf8;
  --code: #f1eee9; --shot-bg: #ffffff; --scrim: rgba(20, 22, 25, 0.88); --scrim-ink: #e8e6e3;
  --c-wood: #4f8a1f; --c-tin: #4f7a99; --c-bronze: #a3561f; --c-silver: #7d8790; --c-gold: #a67c00; --c-crown: #5e35b1;
  --labs: #3949ab; --words: #00897b; --base: #43a047; --ask: #8e24aa; --seg-ink: #ffffff;
  --d0: #00897b; --d1: #7986cb; --d2: #283593;
  --font-head: "Manrope", "Segoe UI", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b;
    --accent: #ff7f45; --accent-soft: #3a2418; --brown: #e0874a;
    --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14;
    --bad: #ff8277; --bad-soft: #3d1c1a; --info: #8fb3f0; --info-soft: #1b2638;
    --code: #181b1f; --scrim: rgba(8, 9, 10, 0.92); color-scheme: dark;
    --c-wood: #a5d66f; --c-tin: #a9c7dc; --c-bronze: #e8b07a; --c-silver: #cfd6db; --c-gold: #ffd54f; --c-crown: #c3b0ea;
    --labs: #8c9eff; --words: #4db6ac; --base: #81c784; --ask: #ce93d8; --seg-ink: #111417;
    --d0: #4db6ac; --d1: #9fa8da; --d2: #e8eaf6;
  }
}
:root[data-theme="dark"] {
  --bg: #141619; --surface: #1c1f23; --ink: #e8e6e3; --muted: #a3a8ae; --line: #30353b;
  --accent: #ff7f45; --accent-soft: #3a2418; --brown: #e0874a;
  --ok: #5cc98f; --ok-soft: #173225; --warn: #f0b25a; --warn-soft: #3a2c14;
  --bad: #ff8277; --bad-soft: #3d1c1a; --info: #8fb3f0; --info-soft: #1b2638;
  --code: #181b1f; --scrim: rgba(8, 9, 10, 0.92); color-scheme: dark;
  --c-wood: #a5d66f; --c-tin: #a9c7dc; --c-bronze: #e8b07a; --c-silver: #cfd6db; --c-gold: #ffd54f; --c-crown: #c3b0ea;
  --labs: #8c9eff; --words: #4db6ac; --base: #81c784; --ask: #ce93d8; --seg-ink: #111417;
  --d0: #4db6ac; --d1: #9fa8da; --d2: #e8eaf6;
}
.k-wood { --c: var(--c-wood); --f: #a5d66f; }
.k-tin { --c: var(--c-tin); --f: #a9c7dc; }
.k-bronze { --c: var(--c-bronze); --f: #e2a872; }
.k-silver { --c: var(--c-silver); --f: #dde2e6; }
.k-gold { --c: var(--c-gold); --f: #ffd54f; }
.k-crown { --c: var(--c-crown); --f: #c3b0ea; }
.k-none { --c: var(--muted); --f: var(--code); }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.6 var(--font-body); }
.page { max-width: 1120px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 28px 72px; }
h1, h2, h3, h4 { font-family: var(--font-head); text-wrap: balance; line-height: 1.25; }
h1 { font-size: clamp(1.7rem, 4vw, 2.4rem); margin: 0 0 6px; letter-spacing: -0.01em; }
h2 { font-size: 1.5rem; margin: 60px 0 8px; display: flex; gap: 12px; align-items: baseline; }
h4 { font-size: 0.98rem; margin: 0 0 6px; }
p { margin: 0 0 10px; }
a { color: var(--accent); }
code { font-family: var(--font-mono); font-size: 0.86em; background: var(--code); padding: 0.05em 0.35em; border-radius: 4px; overflow-wrap: anywhere; }
.num { font-family: var(--font-mono); font-size: 0.9rem; color: var(--surface); background: var(--brown); border-radius: 6px; padding: 2px 9px; }
.sub { color: var(--muted); margin: 0 0 18px; }
.lead { color: var(--muted); max-width: 84ch; }
.note { color: var(--muted); font-size: 0.82rem; margin: 6px 0 0; }
.kicker { text-transform: uppercase; letter-spacing: 0.07em; font-size: 0.72rem; color: var(--muted); margin: 0 0 4px; font-weight: 600; }
.verdict { border: 1px solid var(--line); border-left: 5px solid var(--ok); background: var(--surface); border-radius: 10px; padding: 16px 20px; }
.verdict > p:first-child { font-size: 1.05rem; }
.verdict ul { margin: 6px 0 0; padding-left: 20px; }
.verdict li { margin: 4px 0; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; margin: 16px 0 0; }
.tile { background: var(--ok-soft); border-radius: 10px; padding: 10px 14px; min-width: 0; }
.tile b { display: block; font: 800 1.9rem/1.1 var(--font-head); color: var(--ok); font-variant-numeric: tabular-nums; }
.tile b s { font-weight: 600; font-size: 0.7em; color: var(--muted); text-decoration-thickness: 2px; }
.tile b em { font-style: normal; font-size: 0.6em; color: var(--muted); padding: 0 4px; }
.tile span { font-size: 0.88rem; display: block; }
.tile small { color: var(--muted); font-size: 0.78rem; }
.tile.warn { background: var(--warn-soft); } .tile.warn b { color: var(--warn); }
.tile.info { background: var(--info-soft); } .tile.info b { color: var(--info); }
.tile.bad { background: var(--bad-soft); } .tile.bad b { color: var(--bad); }
.wait { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 14px 0 0; }
.wait > b { font-family: var(--font-head); font-size: 0.85rem; margin-right: 4px; }
nav.toc { margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.92rem; }
nav.toc a { text-decoration: none; border-bottom: 1px dashed currentColor; }
.chip { display: inline-block; font-size: 0.75rem; font-weight: 600; border-radius: 999px; padding: 1px 9px; white-space: nowrap; }
.chip.big { font-size: 0.85rem; padding: 3px 12px; }
.chip.ok { background: var(--ok-soft); color: var(--ok); }
.chip.warn { background: var(--warn-soft); color: var(--warn); }
.chip.bad { background: var(--bad-soft); color: var(--bad); }
.chip.info { background: var(--info-soft); color: var(--info); }
.chip.off { background: var(--code); color: var(--muted); }
.pair { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; align-items: stretch; margin: 14px 0; }
.pair.three { grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
.pair > * { min-width: 0; }
.box { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px; }
.box.now { border-color: var(--ok); } .box.miss { border-color: var(--line); } .box.todo { border-color: var(--warn); background: var(--warn-soft); }
.box.next { margin: 0 0 14px; border-left: 5px solid var(--accent); }
.box .note { margin: 0 0 8px; }
.smokes { display: flex; flex-wrap: wrap; gap: 4px; margin: 0 0 8px; }
.sm { display: inline-flex; gap: 4px; align-items: baseline; background: var(--ok-soft); border-radius: 6px; padding: 1px 6px; font-size: 0.74rem; }
.sm code { background: none; padding: 0; font-size: 0.72rem; } .sm b { color: var(--ok); font-family: var(--font-mono); font-size: 0.72rem; }
ul.qs { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
ul.qs li { display: grid; grid-template-columns: 38px 1fr; gap: 6px; background: var(--surface); border-radius: 8px; padding: 5px 8px; margin: 0; }
ul.qs .qn { font: 700 0.8rem var(--font-mono); color: var(--brown); padding-top: 2px; }
ul.qs li > span > b { display: block; font-size: 0.88rem; font-weight: 600; line-height: 1.3; }
ul.qs small { color: var(--muted); font-size: 0.8rem; }
/* 9 · the audit */
h3 { font-size: 1.1rem; margin: 26px 0 2px; }
ol.chain { list-style: none; margin: 14px 0; padding: 14px 16px; display: flex; flex-wrap: wrap; gap: 10px 0; align-items: stretch; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; }
ol.chain li { display: flex; align-items: stretch; flex: 1 1 200px; min-width: 0; }
ol.chain li:not(:last-child)::after { content: "→"; color: var(--muted); font-weight: 700; padding: 0 8px; align-self: center; }
.cstep { flex: 1; border: 1px solid var(--info); background: var(--info-soft); border-radius: 10px; padding: 8px 12px; line-height: 1.3; min-width: 0; }
.cstep b { display: block; font-family: var(--font-head); font-size: 0.95rem; }
.cstep small { display: block; color: var(--muted); font-size: 0.76rem; margin: 2px 0 4px; }
.cstep span { font-size: 0.84rem; }
.cstep.end { border-color: var(--ok); background: var(--ok-soft); }
.fbars { display: grid; gap: 6px; max-width: 760px; margin: 8px 0 0; }
.fb { display: grid; grid-template-columns: 200px 1fr 44px; gap: 10px; align-items: center; font-size: 0.88rem; }
.fbt { height: 16px; background: var(--code); border-radius: 8px; overflow: hidden; }
.fbt i { display: block; height: 100%; background: var(--warn); border-radius: 8px; }
.fb b { font: 800 1rem var(--font-head); text-align: right; font-variant-numeric: tabular-nums; }
.hls { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 14px; margin: 10px 0 0; }
.hl { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; min-width: 0; }
.hl header { display: flex; flex-wrap: wrap; gap: 6px 10px; align-items: center; justify-content: space-between; margin: 0 0 4px; }
.hl h4 { margin: 0; font-size: 1rem; }
.hl1 { color: var(--muted); font-size: 0.86rem; margin: 0 0 8px; }
.dif p { font-size: 0.84rem; line-height: 1.5; margin: 0 0 6px; padding: 6px 10px; border-radius: 8px; }
.dif p .chip { margin-right: 6px; }
.dif .was { background: var(--code); color: var(--muted); }
.dif .now { background: color-mix(in srgb, var(--ok-soft) 60%, var(--surface)); }
del { background: var(--bad-soft); color: var(--bad); text-decoration: line-through; text-decoration-thickness: 1px; border-radius: 3px; padding: 0 1px; }
ins { background: var(--ok-soft); color: var(--ok); text-decoration: none; border-radius: 3px; padding: 0 1px; }
.pcs { display: flex; flex-wrap: wrap; gap: 6px; margin: 6px 0 0; }
.pc { display: inline-flex; align-items: center; gap: 5px; background: var(--surface); border: 1px solid var(--line); border-radius: 999px; padding: 2px 12px 2px 3px; font-size: 0.84rem; }
.pc .arr { color: var(--muted); }
.aside { margin: 18px 0 0; background: var(--surface); border: 1px dashed var(--line); border-radius: 10px; padding: 10px 14px; font-size: 0.88rem; }
.aside p { margin: 0 0 4px; } .aside p:last-child { margin: 0; }
.wshot.gold { border-color: var(--c-gold); }
.gline1 { margin: 0; font-size: 0.92rem; } .gline1 b { font-size: 1.1rem; margin-right: 4px; }
.box ul { margin: 6px 0 0; padding-left: 18px; } .box li { margin: 4px 0; font-size: 0.92rem; }
footer { margin-top: 56px; color: var(--muted); font-size: 0.85rem; border-top: 1px solid var(--line); padding-top: 12px; }
/* coin chip and card tile — as on the neighbour pages: core solid with ★, asked outlined */
.cc { display: inline-grid; place-items: center; width: 1.7em; height: 1.7em; border-radius: 50%; background: color-mix(in srgb, var(--f) 55%, var(--surface)); border: 1.5px solid var(--c); font-size: 0.82rem; line-height: 1; flex: none; font-style: normal; }
.ct { display: inline-flex; align-items: center; gap: 5px; border: 2px solid var(--c); border-radius: 8px; padding: 2px 8px; font-size: 0.82rem; line-height: 1.25; background: var(--surface); }
.ct.core { background: var(--f); color: #1c2024; font-weight: 600; }
.ct small { font: 600 0.72rem var(--font-mono); color: var(--c); margin-left: 2px; }
.ct.core small { color: #1c2024; opacity: 0.75; }
.ct .ci { font-style: normal; font-size: 0.92rem; }
/* 1 · the ladder: tracks share one % scale, 50 on the left, 100 on the right */
.lad { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 24px 10px 16px; margin: 14px 0 10px; }
.lrow { display: grid; grid-template-columns: 250px 1fr; gap: 0 16px; align-items: center; }
.lname { font-size: 0.8rem; color: var(--muted); text-align: right; line-height: 1.3; }
.lname b { display: block; color: var(--ink); font-weight: 600; font-size: 0.86rem; }
.lname small { font: 0.76rem var(--font-mono); }
.lname small b { display: inline; font-size: inherit; color: var(--accent); }
.ltrack { position: relative; height: 26px; }
.ltrack > * { position: absolute; }
.tk { transform: translateX(-50%); font: 11px/1 var(--font-mono); color: var(--muted); top: 8px; white-space: nowrap; }
.t-need .tk { color: var(--c-wood); font-weight: 600; }
.t-axis { height: 22px; } .t-axis .tk.g { color: var(--ink); font-weight: 600; top: 5px; }
.t-band { height: 38px; }
.band { top: 2px; bottom: 2px; border-top: 4px solid var(--c); background: color-mix(in srgb, var(--f) 42%, var(--surface)); display: flex; align-items: center; justify-content: center; gap: 6px; overflow: hidden; border-right: 1px solid var(--surface); }
.band b { font-size: 1rem; line-height: 1; }
.band small { font-size: 0.72rem; color: var(--ink); white-space: nowrap; }
.t-cap { height: 40px; }
.cap small { display: block; font: 600 0.7rem var(--font-mono); opacity: 0.85; }
.cap, .goldcap { top: 3px; bottom: 3px; border-radius: 6px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 0.74rem; line-height: 1.15; font-weight: 600; overflow: hidden; border: 1.5px solid var(--info); background: var(--info-soft); color: var(--info); margin-right: 2px; }
.cap:nth-child(1) { border-color: var(--line); background: var(--code); color: var(--muted); }
.cap:nth-child(3) { border-color: var(--ok); background: var(--ok-soft); color: var(--ok); }
.goldcap { border-color: var(--c-gold); background: repeating-linear-gradient(135deg, color-mix(in srgb, #ffd54f 40%, var(--surface)) 0 8px, var(--surface) 8px 14px); color: var(--ink); }
.lrow.sep { margin: 10px 0 4px; border-top: 1px solid var(--line); padding-top: 8px; }
.lkey { display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 0.78rem; color: var(--muted); align-items: center; }
.lkey span { display: inline-flex; align-items: center; gap: 6px; }
.lkey .dt, .lkey .gd, .lkey .pt { position: relative; left: 0; top: 0; transform: none; }
.lkey .gd { height: 14px; }
.lrow.step .ltrack { height: 46px; }
.bbg { top: 0; bottom: 0; background: color-mix(in srgb, var(--f) 16%, transparent); }
.gd { top: 0; bottom: 0; width: 0; border-left: 1px dashed var(--line); }
.gd.key { border-left: 2px dashed var(--warn); }
.dt { width: 15px; height: 15px; border-radius: 50%; top: 23px; transform: translate(-50%, -50%); display: inline-block; }
.dt.was { border: 2px solid var(--muted); background: var(--surface); }
.dt.now { background: var(--c); border: 2px solid var(--ink); }
.dv { top: 1px; transform: translateX(-50%); font: 700 11px/1 var(--font-mono); color: var(--ink); white-space: nowrap; }
.ar { top: 22px; height: 2px; background: var(--accent); }
.ar::after { content: ""; position: absolute; top: -4px; border: 5px solid transparent; }
.ar.right::after { right: 4px; border-left: 7px solid var(--accent); border-right: 0; }
.ar.left::after { left: 4px; border-right: 7px solid var(--accent); border-left: 0; }
.capkey { display: none; font-size: 0.78rem; color: var(--muted); margin: -4px 0 8px; }
.crosses { display: grid; gap: 6px; margin: 0 0 8px; }
.cross { display: flex; gap: 12px; align-items: baseline; background: var(--warn-soft); border-radius: 10px; padding: 7px 14px; font-size: 0.9rem; }
.cross > b { font: 800 1.3rem var(--font-head); color: var(--warn); min-width: 2.2ch; }
.goldrule { display: flex; flex-wrap: wrap; gap: 6px 10px; align-items: center; font-size: 0.82rem; color: var(--muted); margin: 6px 0 0; }
.gl { flex: 1 1 100%; }
.gq { display: inline-flex; align-items: center; gap: 6px; background: var(--surface); border: 1px solid var(--line); border-radius: 999px; padding: 2px 10px; color: var(--ink); font-variant-numeric: tabular-nums; }
.gq i { width: 40px; height: 8px; background: var(--code); border-radius: 4px; overflow: hidden; display: inline-block; }
.gq u { display: block; height: 100%; background: var(--c-gold); }
/* 2 · stacked wallets */
.wlegend { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 0.8rem; color: var(--muted); margin: 10px 0 8px; }
.wlegend span { display: inline-flex; align-items: center; gap: 6px; }
.wlegend .sg { width: 22px; height: 14px; display: inline-block; flex: none; }
.wsteps { display: grid; gap: 8px; }
.wstep { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 8px 14px 10px; }
.wstep h4 { font-size: 0.9rem; margin: 0 0 4px; }
.wrow { display: grid; grid-template-columns: 52px 1fr 150px; gap: 10px; align-items: center; margin: 3px 0; }
.wt { font-size: 0.76rem; color: var(--muted); font-weight: 600; }
.wtrack { min-width: 0; }
.wbar { display: flex; height: 24px; border-radius: 6px; overflow: hidden; }
.wrow.was .wbar { height: 16px; opacity: 0.55; }
.sg { display: flex; align-items: center; justify-content: center; font: 600 11px/1 var(--font-mono); font-style: normal; min-width: 0; overflow: hidden; flex-grow: 0; flex-shrink: 0; border-radius: 0; }
.sg.must { background: var(--labs); color: var(--seg-ink); }
.sg.extra { background: color-mix(in srgb, var(--labs) 28%, var(--surface)); color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--labs); }
.sg.words { background: var(--words); color: var(--seg-ink); }
.sg.base { background: var(--base); color: var(--seg-ink); }
.sg.asked { background: color-mix(in srgb, var(--ask) 14%, var(--surface)); color: var(--ink); box-shadow: inset 0 0 0 2px var(--ask); }
.sg.gap { background: repeating-linear-gradient(90deg, var(--line) 0 3px, transparent 3px 6px); color: var(--muted); }
.wrow.was .sg { font-size: 9.5px; }
.wsum { font-size: 0.82rem; white-space: nowrap; font-variant-numeric: tabular-nums; }
.wsum b { font-family: var(--font-head); }
.wrow:not(.was) .wsum b:last-child { color: var(--accent); font-size: 1rem; }
/* 3 · the 17 games */
.gchart { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 24px 10px 16px; margin: 14px 0; }
.gkey { display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 0.78rem; color: var(--muted); margin: 0 0 8px; }
.gkey span { display: inline-flex; align-items: center; gap: 6px; }
.gkey .gdot { position: relative; left: 0; top: 0; transform: none; }
.grow { display: grid; grid-template-columns: 210px 1fr 96px; gap: 0 14px; align-items: center; border-top: 1px solid var(--line); }
.grow.head { border-top: 0; } .grow.head + .grow { border-top: 0; }
.gname { font-size: 0.86rem; line-height: 1.25; display: flex; justify-content: space-between; gap: 8px; align-items: baseline; min-width: 0; }
.gname b { font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ppl { font: 600 0.66rem/1 var(--font-mono); color: var(--info); letter-spacing: -1px; white-space: nowrap; }
.ppl b { letter-spacing: 0; font-size: 0.78rem; margin-left: 4px; }
.ppl.none { color: var(--muted); letter-spacing: 0; font-weight: 400; }
.gtrack { position: relative; height: 30px; }
.gtrack > * { position: absolute; }
.gtrack.axis { height: 20px; }
.gtrack.axis .tk { top: 4px; }
.gdot { width: 12px; height: 12px; border-radius: 50%; top: 15px; transform: translate(-50%, -50%); display: inline-block; }
.gdot.n0 { background: var(--d0); } .gdot.n1 { background: var(--d1); } .gdot.n2 { background: var(--d2); width: 14px; height: 14px; }
.gdot.o0, .gdot.o1, .gdot.o2 { border: 1.5px solid var(--muted); background: transparent; opacity: 0.8; }
.gline { top: 14px; height: 2px; background: color-mix(in srgb, var(--d1) 60%, transparent); }
.gval { font-size: 0.84rem; text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
.gval s { color: var(--muted); }
.gval b { font-family: var(--font-head); color: var(--accent); }
.grow.head .gval { color: var(--muted); font-size: 0.72rem; }
/* 4 · Snake */
.vs { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; margin: 14px 0 0; }
.vsi { border-radius: 12px; padding: 12px 16px; display: grid; gap: 2px; }
.vsi.s { background: color-mix(in srgb, var(--base) 14%, var(--surface)); border: 1px solid var(--base); }
.vsi.f { background: color-mix(in srgb, var(--ask) 10%, var(--surface)); border: 1px solid var(--ask); }
.vsi > b { font: 800 2rem/1.1 var(--font-head); }
.vsi span:last-child { font-size: 0.88rem; }
.box.half h4 { font-size: 0.95rem; }
.box.core { border-top: 4px solid var(--base); } .box.ask { border-top: 4px dashed var(--ask); }
.bigsum { margin: 0 0 8px; color: var(--muted); font-size: 0.88rem; }
.bigsum b { font: 800 1.5rem var(--font-head); color: var(--ink); }
.tiles2 { display: flex; flex-wrap: wrap; gap: 5px; margin: 0 0 10px; }
/* 5 · the block by the wallet */
.wshots { display: grid; gap: 18px; margin: 14px 0; }
.wshot { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px 18px; min-width: 0; }
.wshot.now { border-color: var(--ok); }
.wshot header { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; margin-bottom: 10px; }
.wshot h4 { margin: 0; font-size: 1.02rem; }
.side { display: grid; grid-template-columns: minmax(0, 360px) 1fr; gap: 14px 24px; align-items: start; }
.side > * { min-width: 0; }
a.zoom { display: block; cursor: zoom-in; border-radius: 8px; }
a.zoom:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
a.zoom img { display: block; width: 100%; max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: 8px; background: var(--shot-bg); }
a.zoom.wide { max-width: 640px; margin-bottom: 12px; }
.noimg { border: 2px dashed var(--line); border-radius: 8px; padding: 30px 12px; text-align: center; color: var(--muted); font-size: 0.86rem; }
ul.wasl { margin: 0; padding-left: 18px; color: var(--muted); font-size: 0.92rem; } ul.wasl li { margin: 6px 0; }
ol.calls { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; counter-reset: none; }
ol.calls li { display: grid; grid-template-columns: 28px 1fr; gap: 10px; align-items: start; }
ol.calls .cn { display: grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; background: var(--accent); color: var(--surface); font: 800 0.85rem var(--font-head); }
ol.calls b { font-weight: 600; } ol.calls span { display: block; color: var(--muted); font-size: 0.88rem; line-height: 1.4; }
.zoombox { position: fixed; inset: 0; z-index: 50; background: var(--scrim); overflow: auto; cursor: zoom-out; padding: 12px; }
.zoombox img { display: block; margin: 0 auto; max-width: 100%; height: auto; background: var(--shot-bg); border-radius: 6px; }
.zoombox p { color: var(--scrim-ink); text-align: center; font-size: 0.82rem; margin: 0 0 8px; }
/* 6 · «Бали» */
.scorewrap { margin: 14px 0; }
ul.changes { list-style: none; margin: 0 0 12px; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 10px; }
ul.changes li { display: grid; grid-template-columns: 34px 1fr; gap: 8px; background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--ok); border-radius: 10px; padding: 10px 12px; }
ul.changes .bi { font-size: 1.4rem; line-height: 1.2; }
ul.changes b { display: block; font-family: var(--font-head); font-size: 0.92rem; }
ul.changes span span, ul.changes div span { color: var(--muted); font-size: 0.84rem; }
.note-pub { background: var(--info-soft); border-radius: 10px; padding: 10px 14px; margin: 0 0 8px; }
.note-pub p:last-child { margin: 0; font-size: 0.92rem; }
.tall { height: min(86vh, 900px); overflow-y: auto; border: 1px solid var(--line); border-radius: 12px; background: var(--shot-bg); margin: 12px 0; }
.tall { overflow: auto; }
.tall a.zoom img { border: 0; border-radius: 0; min-width: 680px; }
/* 7 · the answers */
.qa { columns: 2 380px; column-gap: 14px; margin: 14px 0; }
.q { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px; min-width: 0; break-inside: avoid; margin: 0 0 14px; display: inline-block; width: 100%; }
.qq { font: 800 1.02rem/1.3 var(--font-head); margin: 0 0 6px; }
.qq::before { content: "❝ "; color: var(--brown); }
.qa1 { font-size: 0.92rem; margin: 0 0 10px; }
@media (max-width: 760px) { .qa { columns: 1; } }
.rcs { display: grid; gap: 6px; }
.rc { display: grid; grid-template-columns: 1fr auto; gap: 2px 10px; align-items: center; border: 1px solid var(--line); border-radius: 10px; padding: 6px 10px; }
.rc.algo { border-color: var(--c-gold); } .rc.zero { border-style: dashed; }
.rn { font-size: 0.84rem; grid-column: 1; }
.rs { grid-column: 2; grid-row: 1 / 3; font: 800 1.1rem var(--font-head); white-space: nowrap; }
.rps { grid-column: 1; display: flex; flex-wrap: wrap; gap: 3px 4px; align-items: center; font-size: 0.74rem; color: var(--muted); }
.rp { display: inline-flex; align-items: center; gap: 4px; }
.rp.none { font-style: italic; }
.plus { color: var(--muted); font-weight: 700; }
.rbar { grid-column: 1 / 3; display: flex; gap: 2px; height: 6px; }
.rbar i { display: block; height: 100%; background: var(--c); border-radius: 2px; }
.sqpic { margin: 8px 0 0; }
.sqrow { display: grid; grid-template-columns: 62px 1fr 58px; gap: 8px; align-items: end; margin: 2px 0; }
.sqrow b { font: 700 0.86rem var(--font-head); text-align: right; white-space: nowrap; }
.sqs { display: flex; gap: 2px; align-items: flex-end; height: 26px; min-width: 0; }
.sqs i { flex: 1 1 0; min-width: 0; height: calc(var(--h) * 100%); background: var(--c); border-radius: 2px; }
.sqs i.z { height: 3px; background: transparent; border-top: 2px dashed var(--line); }
.flow { list-style: none; margin: 0; padding: 0; display: grid; gap: 0; }
.flow li { position: relative; border: 1px solid var(--line); border-radius: 10px; padding: 7px 12px; margin: 0 0 16px; font-size: 0.86rem; }
.flow li:not(:last-child)::after { content: "↓"; position: absolute; left: 50%; bottom: -17px; color: var(--muted); font-weight: 700; }
.flow li:nth-child(1) { border: 2px dashed var(--ask); } .flow li:nth-child(2) { background: var(--info-soft); } .flow li:nth-child(3) { background: var(--ok-soft); }
.flow b { display: block; font-family: var(--font-head); }
.flow span { color: var(--muted); }
.crs { display: grid; gap: 5px; }
.cr { display: grid; grid-template-columns: 28px 38px 1fr; gap: 0 8px; align-items: center; }
.crn { font: 800 1rem var(--font-head); text-align: right; font-variant-numeric: tabular-nums; }
.crb { display: flex; height: 12px; }
.crb i { display: block; height: 100%; }
.crb i.core { background: var(--c); } .crb i.ask { background: color-mix(in srgb, var(--c) 18%, transparent); box-shadow: inset 0 0 0 1.5px var(--c); }
.cr small { grid-column: 3; font-size: 0.74rem; color: var(--muted); line-height: 1.25; margin: 1px 0 3px; }
.share { display: grid; grid-template-columns: 1fr 120px 44px; gap: 8px; align-items: center; font-size: 0.84rem; margin: 4px 0; }
.shb { height: 14px; background: var(--code); border-radius: 7px; overflow: hidden; }
.shb i { display: block; height: 100%; background: var(--words); }
.share b { font-family: var(--font-head); text-align: right; }
.mini { position: relative; height: 30px; margin: 22px 10px 6px; border-radius: 6px; }
.mini > * { position: absolute; }
.bbgs { position: absolute; inset: 0; border-radius: 6px; overflow: hidden; }
.bbgs > i { position: absolute; }
.mk { top: -4px; bottom: -4px; border-left: 2px dashed var(--warn); }
.mk span { position: absolute; top: -18px; left: 0; transform: translateX(-50%); font: 600 11px var(--font-mono); color: var(--ink); }
.mk.now { border-left-color: var(--accent); border-left-style: solid; }
.mk.lt { border-left: 1px solid color-mix(in srgb, var(--muted) 50%, transparent); }
.mk.lt span { color: var(--muted); font-weight: 400; }
.mini.t { height: 16px; margin: 20px 10px 4px; background: var(--code); flex: 1; }
.mini.t .mk { border-left-style: solid; border-left-color: var(--muted); }
.mini.t .mk.now { border-left-color: var(--accent); }
.tkrow { display: grid; grid-template-columns: 52px 1fr; gap: 6px; align-items: end; }
.pt { width: 16px; height: 16px; border-radius: 50%; top: 15px; transform: translate(-50%, -50%); display: inline-block; }
.pt.now { background: var(--accent); border: 2px solid var(--ink); }
.pt.up { background: var(--surface); border: 2.5px dashed var(--accent); }
.hrs { display: flex; flex-wrap: wrap; gap: 6px; }
.hr { display: inline-flex; align-items: center; gap: 6px; border: 1px solid var(--line); border-radius: 999px; padding: 2px 10px 2px 3px; font-size: 0.8rem; }
.hr small { color: var(--muted); }
.tins { display: grid; grid-template-columns: repeat(20, 1fr); gap: 3px; max-width: 360px; }
.tins i { aspect-ratio: 1; border-radius: 3px; background: color-mix(in srgb, var(--f, #a9c7dc) 60%, var(--surface)); border: 1.5px solid var(--c-tin); }
.dls { display: flex; gap: 6px; }
.dl { flex: 1; border-radius: 10px; padding: 6px 8px; text-align: center; background: var(--ok-soft); border: 1.5px solid var(--ok); }
.dl b { display: block; font: 800 1.2rem var(--font-head); }
.dl small { font-size: 0.76rem; }
.dl.off { background: var(--code); border: 1.5px dashed var(--line); color: var(--muted); }
.quote { font-size: 0.86rem; color: var(--muted); border-left: 3px solid var(--line); padding-left: 10px; }
/* 8 · the defence */
.opts { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 12px; margin: 14px 0; }
.opt { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; border-top: 5px solid var(--line); }
.opt.ok { border-top-color: var(--ok); } .opt.no { border-top-color: var(--bad); opacity: 0.85; } .opt.later { border-top-color: var(--warn); }
.opt header { display: flex; gap: 10px; align-items: center; margin: 0 0 6px; }
.opt h4 { margin: 0; flex: 1; }
.ol { font: 800 1.4rem/1 var(--font-head); color: var(--brown); }
.opt p { font-size: 0.88rem; margin: 0 0 6px; }
.opt .why { color: var(--muted); font-size: 0.84rem; margin: 0; }
.opt .why::before { content: "→ "; }
/* 9 · the audit */
.pending { display: flex; gap: 14px; align-items: center; background: var(--surface); border: 2px dashed var(--line); border-radius: 12px; padding: 16px 18px; margin: 14px 0; }
.hg { font-size: 2rem; }
.pending b { display: block; font-family: var(--font-head); font-size: 1.05rem; }
.pending span { color: var(--muted); font-size: 0.9rem; }
.links { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; margin: 16px 0 0; }
a.big-link { display: grid; grid-template-columns: 46px 1fr 20px; gap: 10px; align-items: center; text-decoration: none; color: var(--ink); background: var(--surface); border: 2px solid var(--accent); border-radius: 14px; padding: 14px 16px; }
a.big-link:hover { background: var(--accent-soft); }
a.big-link .bi { font-size: 1.8rem; text-align: center; }
a.big-link b { display: block; font: 800 1.1rem var(--font-head); color: var(--accent); }
a.big-link small { color: var(--muted); font-size: 0.82rem; line-height: 1.3; display: block; }
a.big-link .go { font: 800 1.3rem var(--font-head); color: var(--accent); }
@media (max-width: 760px) {
  .lrow { grid-template-columns: 1fr; }
  .lname { text-align: left; }
  .lrow.step { margin-top: 6px; }
  .lrow.sep .lname { display: none; }
  .lad, .gchart { padding-right: 18px; padding-left: 12px; }
  .long { display: none; }
  .capkey { display: block; }
  .band.narrow small { display: none; }
  .grow { grid-template-columns: 1fr auto; }
  .grow .gtrack { grid-column: 1 / -1; grid-row: 2; }
  .grow.head .gname { display: none; }
  .grow.head .gval { display: none; }
  .side { grid-template-columns: 1fr; }
  .wrow { grid-template-columns: 40px 1fr; }
  .wsum { grid-column: 2; }
  .qa { grid-template-columns: 1fr; }
  .fb { grid-template-columns: 1fr 44px; } .fb .fbt { grid-column: 1 / -1; grid-row: 2; }
  .hls { grid-template-columns: 1fr; }
  ol.chain { flex-direction: column; } ol.chain li { flex: 0 0 auto; flex-direction: column; } .cstep { flex: 0 0 auto; } ol.chain li:not(:last-child)::after { content: "↓"; padding: 4px 0 0; }
}
"""

JS = r"""
const box = document.getElementById("zoombox"), big = document.getElementById("zoomimg");
document.querySelectorAll("a.zoom").forEach(a => a.addEventListener("click", e => {
  e.preventDefault();
  const img = a.querySelector("img");
  big.src = img.src; big.alt = img.alt;
  box.hidden = false; box.scrollTop = 0; box.focus();
}));
box.addEventListener("click", () => { box.hidden = true; });
document.addEventListener("keydown", e => { if (e.key === "Escape") box.hidden = true; });
"""


def header() -> str:
    a0, a1 = S0[ALL_LABS], S1[ALL_LABS]
    f0, f1 = S0[FULL_ALL], S1[FULL_ALL]
    nc = len(coin_moved)
    core_n = sum(after[s]["core"] for s in reworded)
    ns = len(steps_moved)
    tiles = [
        (f'{n1(a0["grade"])}<em>→</em>{n1(a1["grade"])}', "усі теми лаб, гри майже нема", f'{a0["wood"]:g} → {a1["wood"]:g} 🌱', ""),
        (f'{n1(f0["grade"])}<em>→</em>{n1(f1["grade"])}', "повна класична гра + усі теми лаб", f'{f0["wood"]:g} → {f1["wood"]:g} 🌱', ""),
        (f'{len(priced)}', f'{plural(len(priced), "картка змінила", "картки змінили", "карток змінили")} ціну',
         f'{nc} — монетку, {ns} — сходинки за повтори', "info"),
        (f'{gold_was}<em>→</em>{gold_now}', "золотих карток (🥇 і 👑)", f'{len(off_gold)} {plural(len(off_gold), "знята", "зняті", "знято")} з золота', "warn"),
    ] + ([(f'{len(reworded)}', "описів уточнено аудитом", f'з {len(active_was)}; {core_n} — в основі', "")] if reworded else [])
    tiles_html = "".join(f'<div class="tile {cls}"><b>{big}</b><span>{esc(t)}</span><small>{esc(s)}</small></div>' for big, t, s, cls in tiles)
    audit_li = (f'<li><b>Каталог пройдено аудитом, поки студенти не почали заявляти:</b> {len(reworded)} {plural(len(reworded), "картка", "картки", "карток")} '
                f'з {len(active_was)} отримали точніший опис, з них {core_n} в основі. {flags["elastic"]} були «гумові» — тепер у кожної названо мінімум, що '
                f'зараховується; {flags["overlap"]} мали перетин із сусідом — межу названо в обох.</li>') if reworded else ""
    audit_chip = '<span class="chip big ok">аудит застосовано</span>' if reviews else '<span class="chip big warn">аудит каталогу ще йде</span>'
    toc = [("ladder", "Драбина"), ("wallets", "З чого гаманець"), ("games", "17 ігор"), ("snake", "Повна і найпростіша"), ("wallet", "Блок біля гаманця"),
           ("score", "«Бали»"), ("answers", "Відповіді"), ("defence", "Онлайн-захист"), ("audit", "Аудит"), ("checks", "Перевірено · чекає")]
    return f"""<header>
  <p class="kicker">python-labs · T398 · монетки, оцінка, баланс каталогу</p>
  <h1>Баланс монеток #398 рев’ю</h1>
  <p class="sub">гілка <code>ods</code> · {date.today():%d.%m.%Y} · каталог до і після, 17 еталонів класичних ігор</p>
  <div class="verdict">
    <p><b>Ціни в цілому гармонійні. Перекіс був один: теми лаб важили більше за гру.</b></p>
    <ul>
      <li><b>Теми лаб подешевшали.</b> Усі чотири без гри — {n1(a0["grade"])} → {n1(a1["grade"])}.</li>
      <li><b>Фішки не здорожчали, а стали вагомішими.</b> Повна класична гра з усіма темами лаб — {n1(f0["grade"])} → {n1(f1["grade"])}: на 80 треба ще власні фішки.</li>
      <li><b>Золото — лише справжнім алгоритмам:</b> {len(off_gold)} {plural(len(off_gold), "картку", "картки", "карток")} знято з золота й корони.</li>
      <li><b>Блок біля гаманця перероблено й відкрито студентам:</b> «оцінка зараз», темп із {SINCE}-го дедлайну, наступні пʼять балів — підказкою, запити — в заявленому.</li>
      {audit_li}
    </ul>
    <div class="tiles">{tiles_html}</div>
    <div class="wait"><b>Стан</b><span class="chip big ok">усе закомічено, без push</span><span class="chip big off">на сервері нічого не змінено</span>{audit_chip}</div>
  </div>
  <nav class="toc" aria-label="Зміст">{''.join(f'<a href="#{i}">{t}</a>' for i, t in toc)}</nav>
</header>"""


def section(n, sid, title, lead, body) -> str:
    return f'<h2 id="{sid}"><span class="num">{n}</span>{title}</h2>' + (f'<p class="lead">{lead}</p>' if lead else "") + body


L1 = lad1["labs"]
page = f"""<!doctype html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Баланс монеток #398 рев’ю</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=Manrope:wght@600;700;800&display=swap">
<style>{CSS}</style></head><body>
<div class="page">
{header()}
{section(1, "ladder", "Драбина оцінок", f"Зліва 50, справа {TOP}. Колір — монетка, якою платиться бал; угорі — скільки 🌱 треба на оцінку. Нижче — шість типових гаманців: ○ було, ● стало.", ladder())}
{section(2, "wallets", "З чого складається гаманець на кожній сходинці", "Тонка смужка — було, товста — стало. Синє — теми лаб, решта — гра. Частини гри — медіани 17 еталонів; пунктирний хвостик — на стільки медіана цілої гри більша за суму медіан її частин.", stacks())}
{section(3, "games", "17 класичних ігор на шкалі", f"Рядок — гра, зверху ті, що обрало більше студентів. Три точки: сама гра → + обовʼязкове з тем лаб ({L1['must']:g} 🌱) → + усі теми лаб ({L1['must'] + L1['extra']:g} 🌱). Праворуч — остання, було → стало.", games_chart())}
{section(4, "snake", "«Повна класична» — не «дуже базова»", "На прикладі Snake: що студент заявляє сам з основи, і що в повній класичній грі приходить запитами.", snake())}
{section(5, "wallet", "Блок біля гаманця: було і стало", "Знімки з локального сайту, студенти вигадані. Клік — на весь екран.", wallet())}
{section(6, "score", "«Бали» на локальному сайті", "Правила ті самі; змінилось три речі.", score_block())}
{section(7, "answers", "Відповіді на твої питання", "", answers())}
{section(8, "defence", "Онлайн-захист як стеля", f"Стеля перевіряє авторство й береже твій час. Її ціна — сильний студент, який не дійшов до розмови. Повна класична гра з усіма темами лаб тепер — {n1(S1[FULL_ALL]['grade'])}, тож на 80+ випадкових менше. Вибір — T399 Q4.", defence())}
{section(9, "audit", "Аудит каталогу", "Шукач скупчень, рецензенти за категоріями, мої рішення — і що дійшло до бази. Описи стали лічильними: у кожній картці — мінімум, що зараховується, і межа з сусідами." if reviews else "", audit_block())}
{section(10, "checks", "Як перевірено і що чекає на тебе", "", checks())}
<footer>Зібрано <code>pages/review/build.py</code> з <code>.dev/.drafts/T398/data</code> · {date.today():%d.%m.%Y}. Числа каталогу й драбини — з даних; шкала — з <code>app/api/grading.py</code>.</footer>
</div>
<div id="zoombox" class="zoombox" hidden tabindex="-1" role="dialog" aria-label="Знімок на весь екран"><p>клік або Esc — закрити</p><img id="zoomimg" alt=""></div>
<script>{JS}</script>
</body></html>
"""
Path(args.out).write_text(page)
print(f"{args.out}: {len(page) // 1024} KB")
