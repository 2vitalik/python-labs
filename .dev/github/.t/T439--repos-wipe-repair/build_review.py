"""review.src.html (the investigation's page, 2026-12-12 18:08) + the repair → review.html, the page as published.
Every old text must occur exactly once.  python3 -I build_review.py"""
from pathlib import Path

HERE = Path(__file__).parent
TITLE = "Аварія python-labs 12.12 #439 рев’ю"

REPAIR = """<section id="repair">
<div class="vc">
<b>Ремонт зроблено 12.12 о 19:00–19:25</b>
<p>Робоче дерево знову <code>main</code>, <code>origin</code> — свій GitHub, сайт виправлено, щогодинний job працює вже з латкою. Лишився лише <code>git push</code> — за словом.</p>
</div>
<ul class="tiles">
<li class="tile wide k-ok"><b>5537</b><span>із 5537 файлів <code>main</code> на диску; <code>git status</code> чистий, <code>fsck</code> — 0 помилок</span><div class="mini"><i style="width:100%"></i></div></li>
<li class="tile k-ok"><b>88 / 88</b><span>репозиторіїв на сайті = локальні факти; хибне було в 19 студентів</span></li>
<li class="tile k-ok"><b>10 / 10</b><span>смоук латки; старий код на тому ж сценарії стирає зовнішній репозиторій</span></li>
<li class="tile k-fix"><b>759</b><span>чужих записів прибрано з <code>.seen</code>, 194 справжні повернуто з копій</span></li>
<li class="tile k-gr"><b>480</b><span>файлів перенесено в <code>~/Recovery-2026-12-12</code>: 412 конфліктних копій, 68 зайвих у клонах</span></li>
</ul>
<div class="cause">
<h3>Латка — git не виходить із теки клону</h3>
<p>Коміт <code>e39d0928</code>: кожен виклик git у клоні студента йде з <code>GIT_CEILING_DIRECTORIES</code> = батько теки. Клон без <code>.git/HEAD</code> — біда цієї машини: не тягнеться й на сайт не шлеться.</p>
<div class="chain">
<span class="sp"><span class="nd w">Dropbox: <code>.git/HEAD</code> → «conflicted copy»</span><i>→</i></span>
<span class="sp"><span class="nd"><code>bin/repos auto</code></span><i>→</i></span>
<span class="sp"><span class="nd">git не бачить репозиторію й зупиняється</span><i>→</i></span>
<span class="sp"><span class="nd">студента пропущено, сайт лишає, що знав</span></span>
</div>
<ul class="side">
<li><i>1</i><span>job вимкнено → Dropbox затих (остання копія — 13:00) → <code>origin</code>, <code>fetch --prune</code>, <code>checkout -f main</code>, чужі теги видалено;</span></li>
<li><i>2</i><span>латка й смоук → <code>.seen</code> злито → <code>sync</code> · <code>pull</code> (84 ✓, 4 ⚠️ — як до аварії) · <code>push</code> на сайт о 19:15 → звірка читанням сайту;</span></li>
<li><i>3</i><span>job увімкнено о 19:18 — сьогодні о 23:59 дедлайн, <code>seen</code> має ставитись щогодини; перший запуск пройшов, репозиторій цілий.</span></li>
</ul>
</div>
<p class="todo0"><b>Чекає тебе:</b> <code>git push</code> (9 комітів: 7 було до аварії, латка, тікет T439). Коли запуститься Dropbox другого користувача <code>v4u</code> — глянути <code>bin/repos status</code>. Повний звіт — <code>.dev/github/.t/T439--repos-wipe-repair/report.md</code>.</p>
</section>
<h2>Що показало розслідування (стан на 18:30)</h2>
"""

EDITS = [
    ("<title>python-labs: аварія 12.12 — розслідування</title>", f"<title>{TITLE}</title>"),
    ('<span class="kicker">python-labs · аварія 12.12.2026 · розслідування 2026-12-12, 17:35–18:30 EET</span>',
     '<span class="kicker">python-labs · аварія 12.12.2026 · розслідування 17:35–18:30 · ремонт 19:00–19:25 EET · T439</span>'),
    ("<h1>Безповоротних втрат у python-labs не знайдено</h1>", "<h1>Полагоджено: втрат нема, сайт показує правильне</h1>"),
    ('<a href="#what">Що сталося</a>', '<a href="#repair">Ремонт</a><a href="#what">Що сталося</a>'),
    ('<div class="vc">', REPAIR + '<div class="vc">'),
    ('<p class="todo0"><b>Спершу:</b>', '<p class="todo0"><b>Було «спершу» (виконано, крім копії теки v4u — вона вже не потрібна):</b>'),
    ('<p class="sub">Нічого з цього ще не зроблено.',
     '<p class="sub"><b>Виконано 12.12 о 19:00–19:25</b> — кроки 0–6 і 8; крок 7 для python-labs уже не потрібен; лишились <code>git push</code> і <code>git gc</code>. Підсумок — <a href="#repair">угорі</a>.'),
    ("Безповоротних втрат не знайдено — усе ціле в git. Сторінка:",
     "Безповоротних втрат не знайдено — усе ціле в git; того ж дня відремонтовано: робоче дерево й дані сайту повернуто, додано латку. Сторінка: підсумок ремонту,"),
]

html = (HERE / "review.src.html").read_text(encoding="utf-8")
for old, new in EDITS:
    assert html.count(old) == 1, (html.count(old), old[:60])
    html = html.replace(old, new)
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, {len(EDITS)} edits")
