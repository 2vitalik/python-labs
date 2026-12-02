---
title: "Automate It: Factory Puzzle"
slug: automate-it
aka: [Automate It]
family: build-sim
also: [program-robots]
klass: cursor
axes:
  field: layers
  time: programmed
  opponent: none
  info: full
  random: none
  goal: collect
year: 2025
platforms: [PC (Windows)]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2472770/Automate_It_Factory_Puzzle/", best: true, note: "South Blue Moon / Forklift Interactive, 27.05.2025; опис: конвеєри, машини, ліфти, труби, рідини й гази, обмеження розміру / енергії / часу, редактор і обмін пазлами; знімки зон будівництва на сітці, поверхів 1–5, панелі цілей, смуги клавіш"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Automate+It+Factory+Puzzle+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [row-conveyor, height-levels, spawner-entity, cell-transform, teleport, collect-quota, time-out, cursor-place, piece-rotate-flip, path-drawing, drag-drop-piece, undo-redo, sequential-levels, level-unlock, world-map, daily-puzzle, leaderboard, in-game-editor, level-exchange, objective-text, help-window, game-pause, game-screen, +energy-budget, +build-zone-limit, +recipe-machine, +item-splitter, +item-elevator, +fluid-pipes, +belt-anchors-pathfinding, +production-rate-labels, +solution-metrics, +solution-slots, +no-constraints-mode, +production-calculator, +spoiler-gallery]
proposes: ["+effect:place", "+effect:craft(recipe)", "+cond:in_zone", "+cond:budget(op, n)", "+role:source", "+role:sink", "+role:conduit", "+ui:energy-counter", "+ui:rate-badge", "+ui:key-hints-bar", "+window:calculator", "+window:gallery", "+feature:solution-slots", "+feature:fortnightly-challenge", "+axis:control"]
author: opus
date: 2026-11-23
---

# Automate It: Factory Puzzle — склади фабрику на обмеженій ділянці, щоб за час доставити N виробів, не перебравши енергії

## Суть
Пазл-фабрика без програмування: гравець ставить на клітинах зони будівництва джерела, конвеєри, машини з рецептами, розгалужувачі, ліфти між поверхами й труби для рідин і газів, тоді вмикає симуляцію. Ціль рівня — «Deliver 50 X in 03:20» (одна чи кілька), а кожна будівля коштує енергії з бюджету рівня. Розвʼязок оцінюють за часом, енергією й площею, з таблицями лідерів. Сімʼя — `build-sim` (Factorio-подібна логістика, команд нема), родич програмованих фабрик з `program-robots`.

## Поле і час
- Карта-діорама з однією чи кількома **зонами будівництва** — прямокутники квадратної сітки з білою рамкою; поза ними ставити не можна (редактор це перевіряє). Будівлі займають кілька клітин.
- Поверхи 1–5 (перемикач унизу ліворуч): будівлі стоять на різних висотах, ліфти й естакади зʼєднують рівні — `field: layers`.
- Час `programmed`: будуєш, потім Play (Space); є прискорення, пауза, стоп; угорі таймер рівня (03:00, 03:20) і лічильник енергії.
- Над будівлями й предметами — значки швидкості (60/m, 120/m, 240/m, 1200/m).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Джерело (spawner) | spawner | предмет, швидкість /хв | видає сировину з фіксованою швидкістю; значки можна сховати |
| Приймач (receiver) | static | ціль «N шт.» | приймає вироби, лічить доставлене; у редакторі обертається |
| Конвеєр | terrain | напрям, ціна енергії (−12, −44 за довжину) | везе предмети; прокладається між якорями, може сам шукати шлях |
| Ультраконвеєр (?) | terrain | швидший (?) | назва з емодзі Steam; механіка (?) |
| Машина | object | рецепт, вхід / вихід, швидкість | перетворює входи на виріб за рецептом; бувають альтернативні рецепти |
| Розгалужувач (splitter) | object | ліміт швидкості (можна вимкнути) | ділить потік між виходами |
| Ліфт | object | режим Invert (T) | переносить предмети між поверхами; Invert — у зворотний бік (?) |
| Труба | terrain | рідина / газ | веде рідину чи газ до машини |
| Квантовий транспортер | object | пара (?) | переносить предмети без конвеєра (?); додано в 1.2 |
| Зона будівництва | zone | розмір | лише тут можна ставити |
| Енергія | resource | бюджет рівня | кожна будівля списує свою ціну |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(place, building)` → ЯКЩО `custom: «усі клітини будівлі в зоні й вільні; для машини є опора»` і `counter(energy, >=, cost)` → ТО `place(player, building)`, `counter(energy, -cost)`; інакше `block`.
- КОЛИ `input(place, belt)` → ТО `custom: «конвеєр від якоря до якоря»`; ЯКЩО `mode(pathfinding)` → ТО `custom: «шлях обходить будівлі сам»`; `input(reverse)` → напрям навпаки.
- КОЛИ `input(rotate)` → ТО `rotate(building, 90)`.
- КОЛИ `input(play)` → ТО `timer(start)`; КОЛИ `input(stop)` → ТО `restart` симуляції (будівлі лишаються).
- КОЛИ `timer(1 / rate)` → ТО `spawn_at(item, spawner_out)`.
- КОЛИ `enter(item, belt)` → ЯКЩО `free(next_cell)` → ТО `move(item, belt_dir)`; інакше `block` (затор).
- КОЛИ `enter(item, splitter)` → ТО `custom: «по черзі на виходи в межах ліміту швидкості»`.
- КОЛИ `enter(item, elevator)` → ТО `custom: «підйом / спуск на інший поверх»`.
- КОЛИ `custom: «у машині є всі входи рецепта»` → ТО `transform(inputs, product)` за час рецепта.
- КОЛИ `enter(item, receiver)` → ЯКЩО `same(item, objective, type)` → ТО `counter(delivered, +1)`.
- КОЛИ `counter(delivered, >=, N)` для всіх цілей → ЯКЩО `timer(<=, limit)` → ТО `win`, `window(end-screen)`.
- КОЛИ `counter(time, ==, limit)` → ЯКЩО `custom: «квоту не виконано»` → ТО `lose` (?).
- Перемога: усі цілі доставки виконані в межах часу · Поразка: час минув (?) · Рахунок: час, енергія, площа; зірки за час; Pro Ranking — для розвʼязків з альтернативними рецептами у світі 1.

## Керування і ввід
- Миша (є режим «лише миша») + гарячі клавіші, які видно в смузі внизу: Confirm (ЛКМ), Cancel (ПКМ), Rotate R, поворот ліворуч / праворуч (`,` / `.`), Add anchor / Remove anchor, Toggle pathfinding F, Reverse V.
- Режим огляду: Demolition tool, Hide/show recipes (Ctrl), Toggle cursor flashlight (F), Open help center (F1), Open calculator, Show item names (Alt), Hide spawner item icons, Play/Stop (Space).
- Категорії будівель: Logistics · Machinery · Misc · Fluid/Gas; undo / redo; поверх 1–5; копіювати / редагувати вибрану будівлю; камера — миша або стрілки (з 2026).

## Вікна, меню, HUD
- `game-screen`: діорама; угорі ⚡-лічильник енергії, прискорення, пауза, стоп, таймер; ліворуч кнопки цілей і світу; панель цілі «World 4 – Level 5, Ice Cold Refreshments»: `objective-text` «Deliver 50 Bottled Filtrated Water in 03:20 · 0/50», вкладка зірок; `custom: «смуга підказок клавіш»` унизу; `tooltip` «Conveyor Belt · Resource cost −12⚡»; значки швидкості над будівлями.
- `help-window` (help center, F1); `custom-window` калькулятор виробництва; `pause-menu` з таблицями лідерів і галереєю (розмита від спойлерів).
- `world-map` / вибір світу й рівня; `editor-window` — редактор рівнів; Community Hub — рівні гравців; профілі й значки.
- `settings-window`: розмір тексту, колірні альтернативи, «camera comfort», швидкість камери, гучність, приховати майбутні будівлі в ранніх рівнях.

## Фічі поза полем
- Кампанія 50 рівнів у кількох світах (щонайменше 5); нові машини відкриваються з прогресом; демо — 13 рівнів.
- Щотижневі, з 1.2 — двотижневі виклики (зірки, досягнення); режим No Constraints (без обмежень).
- Слоти розвʼязків (копіювати розвʼязок у слот); таблиці лідерів за часом / енергією / площею, нічиї ділять місце; Pro Ranking.
- `level-editor` + обмін рівнями через Community Hub; досягнення, Steam Cloud, «save anytime», DLSS.

## Варіації й родичі
- [automachef](automachef.md) — автоматизована кухня з тим самим «збудуй і запусти»; [shapez](shapez.md), [factorio-belts](factorio-belts.md), [production-line](production-line.md) — конвеєрна логістика в реальному часі без меж бюджету.
- [infinifactory](../program-robots/infinifactory.md), [kaizen-a-factory-story](../program-robots/kaizen-a-factory-story.md) — фабрики-пазли з метриками й гістограмами.
- Осі варіацій: **ресурс-обмеження** (площа / енергія / час — тут усі три); **висота** (одна площина / поверхи з ліфтами / вільний 3D); **прокладання** (по клітині / від якоря до якоря / автопошук шляху).

## Цікавинки для курсу
- Бюджет енергії: кожна будівля має ціну, розстановка перевіряє залишок — ☘️.
- Конвеєр від якоря до якоря з автопошуком шляху навколо будівель — 🥉 (BFS / A* на сітці з поверхами).
- Машина з рецептом: буфер входів, таймер переробки, вихід — 🌳.
- Розгалужувач з лімітом швидкості й потоки «шт./хв» у значках — 🥉 (балансування потоку).
- Ліфти між поверхами: та сама сітка, ще одна координата — 🌳.
- Оцінка розвʼязку за трьома метриками + таблиця лідерів — 🌳.

## Мапа на каталог
- Є: `row-conveyor` ↔ конвеєр; `height-levels` ↔ поверхи; `spawner-entity` ↔ джерела; `cell-transform` ↔ машина-рецепт (наближено); `teleport` ↔ квантовий транспортер (?); `collect-quota` ↔ «Deliver 50»; `time-out` ↔ ліміт часу; `cursor-place` + `piece-rotate-flip` + `drag-drop-piece` ↔ розстановка; `path-drawing` ↔ конвеєр між якорями; `undo-redo`; `sequential-levels` + `level-unlock` + `world-map` ↔ світи; `daily-puzzle` ↔ двотижневі виклики (наближено); `leaderboard`; `in-game-editor` + `level-exchange` ↔ редактор і Community Hub; `objective-text`; `help-window`; `game-pause`; `game-screen`.
- **Нема** → пропозиції карток:
  - `+energy-budget` «Будівлі списують бюджет енергії» · game-logic/economy · ☘️.
  - `+build-zone-limit` «Ставити лише в зоні» · entities/legality · ☘️.
  - `+recipe-machine` «Машина за рецептом» · entities/interact · 🌳 · слот {inputs, output, time}.
  - `+item-splitter` «Розгалужувач потоку» · entities/move · 🌳 · слот {rate_limit}.
  - `+item-elevator` «Ліфт між поверхами» · entities/move · 🌳.
  - `+fluid-pipes` «Труби для рідин і газів» · entities/move · 🥉.
  - `+belt-anchors-pathfinding` «Конвеєр від якоря до якоря з автошляхом» · interface/input · 🥉.
  - `+production-rate-labels` «Значки шт./хв над будівлями» · interface/hud · 🌳; `+production-calculator` · interface/menus · 🌳.
  - `+solution-slots` · game-logic/save · ☘️; `+no-constraints-mode` · game-logic/difficulty · ☘️; `+spoiler-gallery` «Галерея розвʼязків, розмита від спойлерів» · interface/results · ☘️; повтор `+solution-metrics`.

## Пропозиції до словників
- `+effect:place` — поставити будівлю із запасу (є в 🔥, у ✅ ще нема); `+effect:craft(recipe)` — машина переробляє входи на виріб (зараз `transform`).
- `+cond:in_zone` — клітини в зоні будівництва; `+cond:budget(op, n)` — залишок бюджету.
- `+role:source` · `+role:sink` · `+role:conduit` — джерело, приймач, конвеєр / труба (з 🔥, у ✅ ще нема).
- `+ui:energy-counter` — лічильник бюджету енергії; `+ui:rate-badge` — значок шт./хв; `+ui:key-hints-bar` — смуга клавіш внизу.
- `+window:calculator` — калькулятор виробництва; `+window:gallery` — галерея розвʼязків.
- `+feature:solution-slots` · `+feature:fortnightly-challenge`.
- `+axis:control` — `indirect`: гравець не керує предметами, лише ставить будівлі.

## Джерела
- ⭐ [Steam: Automate It](https://store.steampowered.com/app/2472770/Automate_It_Factory_Puzzle/) — опис (size, power, time constraints; conveyor belts, production machines, elevators, pipes; liquids and gases; level editor), фічі (Mouse Only, Save Anytime, Adjustable Text Size, Color Alternatives), теги; знімки: зони на сітці, поверхи 1–5, ⚡ 923 і таймер 03:00, панель «World 4 – Level 5», смуги клавіш, «Conveyor Belt · Resource cost −12».
- Steam News (ISteamNews API, appid 2472770, 2025–2026): демо (13 рівнів; оцінка за площею й енергією), реліз (50 рівнів, редактор), ліфт з Invert Mode (T), розгалужувачі з лімітом, рідини й гази, No Constraints, Pro Ranking, щотижневі → двотижневі виклики, Quantum Transporter, галерея, камера стрілками.
- YouTube: пошук «Automate It Factory Puzzle gameplay».

## Непевне
- (?) Чи час — жорсткий ліміт з поразкою, чи лише мета для зірок і рейтингу; у новинах — «time star ratings».
- (?) Чи ⚡ угорі — залишок бюджету чи витрачене; як енергія рахується в оцінці.
- (?) Квантовий транспортер, ультраконвеєр, режим Invert ліфта — лише назви з патчів.
- (?) Скільки світів і рівнів у кожному; ціна конвеєра за клітину (−12 і −44 — різні довжини).
- (?) Чи предмети на конвеєрі рухаються по клітинах дискретно, чи плавно.
