"""style.src.css + review.body.html + deploy.body.html + tail.src.html → review.html and deploy.html; the versions of «Бали» side by side come from
score.versions.json (every kept version rendered by the site's own renderer, .dev/.drafts/T428/look/t3.mjs). Checks images and placeholders.
Run from anywhere: python3 build_review.py"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
DEPLOY_URL = (HERE / "deploy.url").read_text().strip() if (HERE / "deploy.url").exists() else "#"
REVIEW_URL = (HERE / "review.url").read_text().strip() if (HERE / "review.url").exists() else "#"
read = lambda name: (HERE / name).read_text()  # noqa: E731
HEAD = {"## 💰": "coins", "## ✔️": "grade", "## ➕": "extra", "## 🔒": "defense", "## 🏃": "pace", "## 🧭": "guide", "## 📆": "deadlines"}
VER = {"server": ("Сервер зараз", "rev 83 · твоя правка 24.11, 06:50"), "mine": ("Твоя на дев-сайті", "24.11, 07:14 — до моїх змін"), "long": ("Багатослівна", "моя, 29.11, 00:55 · T423"),
       "short": ("Скорочена", "моя, 30.11, 00:35 · T427"), "balance": ("Гармонійна", "нова · уже на дев-сайті")}
SECS = [
    ("coins", "💰 Монетки", "warn", "замінити розділ цілком", ["server", "mine", "long", "short", "balance"], "mine",
     "Основа гармонійної — твій текст від 24.11. Два слова змінено, бо після нього змінились ціни: «умова» → «правило» (правило гри тепер ☘️), «невелике правило» → «складне правило» (🌳). Додано рядок 📝, посилання «орієнтир» і плашку 🧪."),
    ("grade", "✔️ Оцінка", "info", "замінити 1 рядок", ["server", "balance"], "server", "Більше нічого не мінялось."),
    ("extra", "➕ Додаткові вимоги", "ok", "не чіпати", ["balance"], "balance", "Однакові на сервері й у всіх версіях."),
    ("defense", "🔒 Захисти", "info", "додати 1 рядок", ["server", "long", "balance"], "server", "У скороченій рядка не було зовсім; тут він коротший за багатослівний."),
    ("pace", "🏃 Темп", "warn", "новий розділ", ["mine", "long", "short", "balance"], "long",
     "На сервері розділу ще нема. Повернулось: колонка «оцінка», перше речення про «всі монетки разом», приклад, «передумати можна», твій рядок 🤷‍♂️. Не повернулось: велика таблиця 60…100 і «одна сутність — ще не опис»."),
    ("guide", "🧭 Орієнтир", "warn", "новий розділ", ["long", "short", "balance"], "long", "На сервері розділу ще нема. Повернулось: що таке «заявлено» й «перевірено», стеля захисту, остаточна оцінка."),
    ("deadlines", "📆 Дедлайни", "info", "замінити 4 рядки, додати 1", ["server", "long", "short", "balance"], "server", "Дати й «до 23:59»; рядок «з третього — ще й відео-демка та опис гри». Твої рядки про мінус 3 — як були."),
]


def tidy(h: str) -> str:
    """The site's HTML as it can stand here: no anchor icons on headings, the site's own links to the site, inner anchors as words."""
    h = re.sub(r'\s*<a class="link".*?</a>', "", h, flags=re.S)
    h = re.sub(r'<a href="#[^"]*"[^>]*>(.*?)</a>', r"<u>\1</u>", h, flags=re.S)
    h = re.sub(r'href="/', 'href="https://python.labs.in.ua/', h)
    return re.sub(r' id="[^"]*"', "", h)


def compare() -> str:
    data = json.loads(read("score.versions.json"))
    by = {v: {next(k for p, k in HEAD.items() if s["md"].startswith(p)): s for s in secs} for v, secs in data.items()}
    shares = re.search(r"<!--\n## Частки лаб.*?-->", "\n".join(s["md"] for s in data["balance"]), re.S)[0]
    strip = lambda md: re.sub(r"<!--\n## Частки лаб.*?-->\n?", "", md, flags=re.S).strip()  # noqa: E731
    out = []
    for sec, name, tone, todo, vers, base, why in SECS:
        cols, tabs = [], []
        for v in vers:
            s = by[v][sec]
            title, sub = VER[v]
            pick = "" if len(vers) == 1 else (f'<div class="vf"><label><input type="radio" id="pick-{sec}-{v}" name="pick-{sec}" value="{v}"{" checked" if v == "balance" else ""}> беру</label>'
                                               f'<button type="button" data-copy="{v}">копіювати розділ</button></div>')
            cols.append(f'<div class="ver{" bal" if v == "balance" else ""}" data-ver="{v}"><div class="vh"><b>{title}</b><small>{sub}</small>{"" if len(vers) == 1 else f'<button type="button" data-base="{v}" aria-pressed="{"true" if v == base else "false"}" title="показати, чим інші відрізняються від цієї">порівняти з цією</button>'}</div>'
                        f'<div class="vt">{tidy(s["html"])}</div>{pick}<script type="text/plain" id="md-{sec}-{v}">{strip(s["md"])}</script></div>')
            tabs.append(f'<button type="button" role="tab" data-ver="{v}" aria-selected="{"true" if v == "balance" else "false"}">{title}</button>')
        body = f'<div class="tabs2" role="tablist" aria-label="{html.escape(name)}: версії">{"".join(tabs)}</div><div class="cols">{"".join(cols)}</div>'
        if len(vers) == 1:
            body = f'<details style="margin-top:8px"><summary class="small sub">показати</summary><div class="cols">{"".join(cols)}</div></details>'
        out.append(f'<section class="sec" data-sec="{sec}" data-name="{html.escape(name)}"><header><h3>{name}</h3><span class="chip {tone}">{todo}</span><p>{why}</p></header>{body}</section>')
    out.append(f'<script type="application/json" id="versions">{json.dumps({"order": [s[0] for s in SECS], "shares": shares}, ensure_ascii=False)}</script>')
    return "\n".join(out)


def build(name: str, title: str, body: str) -> bool:
    page = (f'<title>{title}</title>\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f"<style>\n{read('style.src.css')}</style>\n" + body + read("tail.src.html"))
    (HERE / name).write_text(page)
    imgs = re.findall(r'src="(img/[^"]+)"', page)
    lost = [i for i in imgs if not (HERE / i).exists()] + re.findall(r"@@\w+@@", page)
    print(f"{name}: {len(page) // 1024} KB · images {len(imgs)} · " + ("ok" if not lost else f"MISSING {lost}"))
    return not lost


howto = read("howto.proposed.md").partition("\n")[2].strip()
review = read("review.body.html").replace("@@COMPARE@@", compare()).replace("@@HOWTO@@", html.escape(howto)).replace("@@DEPLOY_URL@@", DEPLOY_URL)
ok = build("review.html", "Захист і «Бали» #428 рев’ю", review)
if (HERE / "deploy.body.html").exists():
    ok &= build("deploy.html", "Відкриття гри — деплой #428", read("deploy.body.html").replace("@@REVIEW_URL@@", REVIEW_URL))
sys.exit(0 if ok else 1)
