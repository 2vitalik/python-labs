---
title: Fractal Factory
slug: fractal-factory
aka: []
family: program-robots
also: [build-sim, thinky]
klass: cursor
axes:
  field: nested
  time: programmed
  opponent: none
  info: full
  random: none
  goal: collect
year: 2023
platforms: [Windows, macOS, Linux]
links:
  - {kind: itch, url: "https://bcat112a.itch.io/fractalfactory", best: true, note: "безкоштовна гра: збірки Windows/macOS/Linux, Mods.zip зі спрайтами всіх обʼєктів; у коментарях — рішення гравців, медалі cycles/cost, складний режим"}
  - {kind: other, url: "https://bcat112a.itch.io/fractalfactory/comments", note: "коментарі: Rainbow, Void, Carpet, Clone, складний режим, керування камерою"}
  - {kind: other, url: "https://bcat112a.itch.io/fractalfactory/devlog/540977/path-notes", note: "версії 003–005: нові рівні, імпорт/експорт рішень, безкоштовні блоки-позначки"}
  - {kind: other, url: "https://bcat112a.itch.io/fractalfactory/devlog/549017/sprite-replacement", note: "заміна спрайтів (моди)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Fractal+Factory+puzzle+gameplay", note: "пошук; відео не знайдено"}
stage: v1
coverage: 35
mechanics: [cursor-place, cell-click, drag-drop-piece, keyboard-controls, controls-remap, undo-redo, redo, restart-level, game-pause, collect-quota, level-select, level-unlock, world-map, save-multi-slot, save-progress, state-string, field-scaling, volume-control, background-music, sound-effects, main-menu, settings-window, game-screen, end-screen, tutorial-window, +arm-grab-rotate, +conveyor-arm, +grabber-priority-number, +button-enable-disable-reverse, +self-similar-field, +portal-rescale, +block-subdivision, +resolution-floor, +recursive-output, +solution-metrics, +medal-thresholds, +solution-slots, +placement-limit, +speed-control, +sprite-mods]
proposes: ["+trigger:cycle_end", "+effect:grab", "+effect:release", "+effect:rescale(a, k)", "+role:arm", "+window:solution-list", "+window:fail-screen", "+ui:metric-panel", "+ui:object-palette", "+feature:solution-export", "+feature:sprite-mods"]
author: opus
date: 2026-11-23
---

# Fractal Factory — фабрика з рук і стрічок у фрактальному світі, де блок дрібнішає, переходячи в копію поля

## Суть
Пазл-автоматизація від bcat112a: на квадратному полі гравець ставить хапалки-руки, руки-стрічки й кнопки так, щоб доставити потрібну кількість блоків із входу до виходу. Поле фрактальне: у ньому є зменшені (подвоєні, віддзеркалені, розтягнуті, зсунуті) копії самого себе, тож блок, перенесений у копію, змінює масштаб і ділиться на дедалі дрібніші шари. Рішення оцінюють за двома метриками — цикли й вартість — з медалями за пороги. Механіку руки (схопити → перенести → повернутись) і порядок ходу за числом видно з файлів гри; точну геометрію перенесення — лише з назв коду (див. «Непевне»).

## Поле і час
- Квадратна сітка «чанків» (тайлів); рівень задає `chunkSize` (роздільність блока всередині тайла: 1, 2, 4, 32, 64, 81) і висоту поля `chunksPerY` (5–24) — з JSON рівнів у файлах гри.
- **Фрактальна сцена** — тип самоподібності поля (enum у коді): `NORMAL`, `INCREASE` (зменшена копія), `DUPE` (кілька копій), `DUPE_MIRROR` (дзеркальні копії), `STRETCH` (розтягнута), `OFFSET` (копії зсунуті на пів тайла), плюс поворот копії `90` / `180`; сцени рівнів: Normal, Increase, Dupe, Mirror, Spiral, Stretch, Offset, Recursive, RecursiveSelf, Cube, 3DCube та ін.
- Частина рівнів має **два шари** (`layerSaves`) з різною роздільністю; Ctrl перемикає шар.
- Час — цикли: після старту (Tab) фабрика працює сама; швидкість ± (A/D), пауза (Space). Гравець під час роботи не втручається (`time: programmed`).
- Камера: панорама середньою кнопкою миші, зум; у 3D-сценах — поворот камери (з коментарів).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| In (вхід) | source | шаблон блоків, ліміт видачі (?) | видає блоки заданої форми на поле |
| InputSingle | source | кількість блоків (?) | вхід з обмеженою видачею (?) |
| Out (вихід) | sink | квота `outRequired` | приймає блоки, лічильник доставлених |
| OutputRecursive | sink | — | вихід, що працює і в копіях поля (туторіал «RecursiveOutput») (?) |
| Grabber (рука) | arm | орієнтація, число-пріоритет | хапає блок із клітини, переносить, повертається; стани Idle → Moving → Returning / StuckReturning |
| GrabberLong | arm | довга рука | те саме на більшу відстань (?) |
| GrabberBelt | arm | орієнтація, число | рука-стрічка: переносить блок без повернення (?) |
| BeltSingleInput | arm | — | стрічка з одним входом (?) |
| ButtonEnable / ButtonDisable / ButtonReverse | switch | — | вмикає / вимикає / розвертає хапалки (лічильники `enableCount`, `reverseCount`) |
| Wall | static | — | непрохідна клітина рівня |
| InvisibleWall | static | — | невидима межа (?) |
| Блок | object | форма з прямокутників/трикутників, колір 1–3, масштаб | переноситься руками; ріжеться межами тайлів; у копії змінює масштаб |
| Веселковий блок | object | — | блок, менший за роздільність, стає крихітним «rainbow»-блоком (з коментарів) |
| Smiley / Drawing | mark | вартість $0 | позначка для гравця, нічого не робить (відповідь автора) |
| Копія поля (портал) | zone | масштаб, зсув, поворот | область поля, що веде в саме поле в іншому масштабі (`PortalScene`, `GoDown`/`GoUp`) (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(place)` → ЯКЩО `free(cell)` and `counter(placeable, >, 0)` → ТО `place(player, object)`, `counter(cost, +price)`; права кнопка — `disappear(object)`.
- КОЛИ `input(rotate)` (Q/E) → ТО `rotate(object, 90)`; КОЛИ `input(digit_plus|digit_minus)` (W/S) → ТО `set_value(arm, n)` — число може бути відʼємним.
- КОЛИ `input(start)` (Tab) → ТО `custom: «запустити фабрику з нульового циклу»`; повторний Tab — `restart` («Press tab to reset»).
- КОЛИ `tick` → ТО `spawn_at(block, in)` за шаблоном входу (?).
- КОЛИ `tick` → ЯКЩО `state(arm, enabled)` and `occupied(grab_cell, block)` → ТО `custom: «рука хапає блок і несе до клітини відпуску»`, далі повертається (Returning).
- КОЛИ `custom: «кілька рук претендують на блок»` → ТО `custom: «менше число хапає першим»` («Grabbers/Belts with smaller numbers grab first»).
- КОЛИ `custom: «рука не може відпустити блок»` → ТО `set_state(arm, stuck_returning)` (?).
- КОЛИ `enter(block, button_disable|button_enable)` → ТО `set_state(arms, disabled|enabled)` (?); КОЛИ `enter(block, button_reverse)` → ТО `custom: «руки розвертають напрям перенесення»` (?).
- КОЛИ `enter(block, portal)` → ТО `teleport(block, copy_origin)`, `custom: «масштаб блока × коефіцієнт копії; блок ріжеться межами тайлів»` (?).
- КОЛИ `custom: «блок менший за одну одиницю роздільності»` → ТО `transform(block, rainbow)`.
- КОЛИ `custom: «тайл-зона пустоти (Void/Offset)»` → ТО `block` — у пустоту блок не кладеться, наполовину на неї — можна (коментар гравця).
- КОЛИ `enter(block, out)` → ЯКЩО `custom: «форма/масштаб блока = очікувані»` (?) → ТО `disappear(block)`, `counter(out_count, +1)`.
- КОЛИ `counter(out_count, >=, out_required)` → ТО `win`, `window(end-screen)`, `custom: «записати cycles і cost»`.
- КОЛИ `custom: «збій фабрики (hasFailed)»` → ТО `crash`, `window(fail-screen)` (?).
- Перемога: доставлено `outRequired` блоків (1–60 у рівнях) · Поразка: збій фабрики (умова — (?)) · Рахунок: **cycles** (скільки циклів до квоти) і **cost** (сума вартості поставлених обʼєктів); медаль за кожну метрику, якщо результат ≤ порогу рівня (`cycleMedal`, `costMedal`).

## Керування і ввід
- Ліва кнопка — поставити вибраний обʼєкт; права — прибрати; Shift — підняти/перенести обʼєкт (PickUpToggle); 1–0 — вибір обʼєкта палітри або цифра (?).
- Q/E — поворот; W/S — число-пріоритет на руці («Press S or W to decrease or increase numbers»).
- Tab — старт/скидання; Space — пауза; A/D — швидкість; Z/Y — undo/redo; Ctrl — інший шар; Esc — меню.
- Середня кнопка — тягнути карту (у 3D — обертати); стрілки — рух камери (?); налаштування «Swap rotation and zoom» для колеса миші. Усі клавіші перепризначаються.

## Вікна, меню, HUD
- `main-menu` → слоти збереження (`save-slots`, з видаленням) → `level-select`.
- `level-select`: кнопки рівнів, зʼєднані лініями (граф розблокування), вкладки розділів; праворуч — `solution-list` (custom): кілька іменованих рішень рівня, відкрити / перейменувати / клонувати / видалити / відновити видалене; статистика рівня з медалями; експорт рівня/рішення в буфер.
- `game-screen`: поле з фрактальними копіями, `object-palette` (custom: вкладки обʼєктів з лишком кількості), кнопки швидкості й паузи, `metric-panel` (custom: доставлено/потрібно, cost, cycles), кнопка шару, панель збереження рішення.
- `tutorial-window`: підказки в перших рівнях (числа, рекурсивний вихід, рекурсія, перетягування).
- `end-screen` (VictoryUI): cycles і cost — новий результат, найкращий, поріг медалі; `fail-screen` (custom) при збої.
- `settings-window`: гучність звуку й музики, тип вікна, колесо миші — поворот/зум, перепризначення клавіш, «попередній рівень».
- Переходи: main-menu → save-slots → level-select → game-screen → (квота) end-screen → level-select.

## Фічі поза полем
- `undo` / `redo` (обмежений стек), `restart-level` (Tab), `pause`, `speed-control`.
- `export-import`: рішення як текстовий JSON у буфер обміну (з версії 004), гравці діляться ними в коментарях.
- `save-slots`, кілька рішень на рівень, `remap-controls`, `volume-sliders`, `window-size`.
- Складні рівні («hard puzzles») відкриваються пізніше й обмежують кількість деяких обʼєктів (`placeableCount`); у файлах ~47 рівнів (?).
- `mod-support`: заміна спрайтів (512×512 PNG у теці `Mods`, з версії 005).

## Варіації й родичі
- Найближчі в корпусі: [opus-magnum](opus-magnum.md) (руки, що хапають і обертають), [infinifactory](infinifactory.md) (доставка блоків-виробів), [spacechem](spacechem.md), [manufactoria](manufactoria.md) (стрічки й квота на виході).
- Самоподібне поле як у [patricks-parabox](../thinky/patricks-parabox.md) і [recursed](../thinky/recursed.md) (рекурсивні кімнати) — тут рекурсія в масштабі фабрики, а не аватара (?); Fractal Foundry — інша, анонсована гра на ту саму ідею.
- **Осі варіацій:** тип самоподібності поля (зменшення / дублювання / дзеркало / розтяг / зсув / поворот) · роздільність блока (скільки разів можна ділити) · метрика (цикли / вартість) · хапалка (повертається / стрічка без повернення).

## Цікавинки для курсу
- Рука-автомат зі станами Idle → Moving → Returning і пріоритетом за числом — 🌳 (скінченний автомат + сортування черги).
- Самоподібне поле: клітина-портал веде в те саме поле в масштабі ×k — 🥇 (рекурсивний рендер і перерахунок координат).
- Блок як набір прямокутників, що ріжеться межами тайлів при масштабуванні — 🥈 (геометрія прямокутників, `SliceBlock`).
- Межа роздільності: надто дрібний блок стає «веселковим» — ☘️ (поріг масштабу).
- Дві метрики (цикли, вартість) з медалями-порогами й кількома слотами рішень — 🌳.
- Експорт рішення в JSON-рядок через буфер — ☘️.

## Мапа на каталог
- Є: `cursor-place` · `cell-click` · `drag-drop-piece` · `keyboard-controls` · `controls-remap` · `undo-redo` · `redo` · `restart-level` · `game-pause` · `collect-quota` (квота на виході) · `level-select` · `level-unlock` · `world-map` (граф рівнів) · `save-multi-slot` · `save-progress` · `state-string` (рішення в буфер) · `field-scaling` (зум/панорама) · `volume-control` · `background-music` · `sound-effects` · `main-menu` · `settings-window` · `game-screen` · `end-screen` · `tutorial-window`.
- **Нема** → пропозиції карток:
  - `+arm-grab-rotate` (Opus Magnum) і `+solution-metrics` — підтвердження.
  - `+conveyor-arm` «Рука-стрічка без повернення» · entities/move · 🌳.
  - `+grabber-priority-number` «Число на машині задає порядок дії» · game-logic/program · 🌳.
  - `+button-enable-disable-reverse` «Кнопка вмикає/вимикає/розвертає машини» · entities/interact · 🌳.
  - `+self-similar-field` «Поле містить свої зменшені копії» · interface/render · 🥇.
  - `+portal-rescale` «Перехід у копію масштабує обʼєкт» · entities/state · 🥈; `+block-subdivision` · 🥈; `+resolution-floor` · ☘️.
  - `+recursive-output` «Вихід, що діє в усіх копіях» · 🥉 (?).
  - `+medal-thresholds` «Медаль за метрику ≤ порогу» · interface/results · ☘️; `+solution-slots` «Кілька іменованих рішень рівня» · 🌳.
  - `+placement-limit` «Ліміт кількості обʼєктів типу» · entities/legality · ☘️; `+speed-control` · ☘️; `+sprite-mods` · 🌳.

## Пропозиції до словників
- `+trigger:cycle_end` — кінець циклу фабрики (підтвердження з Opus Magnum).
- `+effect:grab`, `+effect:release` — рука бере/відпускає блок; `+effect:rescale(a, k)` — масштаб обʼєкта при переході в копію поля.
- `+role:arm` — машина-хапалка.
- `+window:solution-list` — список іменованих рішень рівня; `+window:fail-screen` — екран збою.
- `+ui:metric-panel` (cycles/cost/доставлено), `+ui:object-palette` (вкладки обʼєктів з лишком).
- `+feature:solution-export` — рішення текстом у буфер; `+feature:sprite-mods` — заміна спрайтів.

## Джерела
- ⭐ [itch.io: Fractal Factory](https://bcat112a.itch.io/fractalfactory) — сторінка й безкоштовні збірки; з Linux-збірки прочитано: назви обʼєктів і станів руки, enum фрактальних сцен, 47 JSON-рівнів (`outRequired`, `cycleMedal`, `costMedal`, `placeableCount`), клавіші за замовчуванням, тексти туторіалу; з `Mods.zip` — спрайти всіх обʼєктів.
- [Коментарі itch](https://bcat112a.itch.io/fractalfactory/comments) — Rainbow, Void/Offset, Clone, Carpet, складний режим, Smiley за $0, камера.
- [Path Notes](https://bcat112a.itch.io/fractalfactory/devlog/540977/path-notes) — версії 003–005 (через WebSearch-уривок; сторінка в WebFetch — 403).
- Опис «конвеєри й поворотні руки… блоки діляться через нескінченні шари» — уривок Thinky Games у результатах WebSearch (сама сторінка `thinkygames.com/games/fractal-factory/` — 403).
- YouTube: пошук «Fractal Factory puzzle gameplay» — геймплейних відео не знайдено.

## Непевне
- (?) Геометрія руки: звідки бере і куди кладе (протилежна клітина? поворот на 180°?), відстань GrabberLong, різниця Grabber/GrabberBelt — з назв коду й спрайтів, гри не запускав.
- (?) Що саме робить кнопка: натискається блоком на ній і діє на всі руки чи на руки з тим самим числом.
- (?) Портал-копія: блок переходить у копію й масштабується — висновок з назв `PortalScene`, `GoDown`/`GoUp`, `teleportX/Y` і рівнів Increase/Dupe/Void; точне правило не перевірено.
- (?) Умова збою фабрики (`hasFailed`) і чи вихід перевіряє форму блока.
- (?) Рік: перші devlog — червень 2023; дата публікації на сторінці не вказана. Кількість рівнів у кампанії (у файлах 47 JSON, частина без медалей — можливо, службові).
- (?) Чи є в грі редактор рівнів для гравця (у коді `LayerEditor`, гравці просили редактор у коментарях).
