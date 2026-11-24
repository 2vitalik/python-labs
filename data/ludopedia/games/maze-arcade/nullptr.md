---
title: NULLPTR
slug: nullptr
aka: [nullptr, NULL PTR]
family: maze-arcade
also: [thinky, program-robots]
klass: avatar
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: collect
year: 2025
platforms: [PC (Windows, Linux)]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1579650/NULLPTR/", best: true, note: "Jeferson Silva, 25.11.2025; опис: 20 с на злам, слід руху, стек-памʼять, сентинели, гейти, фаєрволи, 125+ рівнів, 4 мегакорпорації, ghost runs; знімки панелей Trace Monitor / Route Profile / Stack Memory / Command Terminal"}
  - {kind: steam, url: "https://store.steampowered.com/app/2771570/NULLPTR_Demo/", note: "демо (16.01.2024): 17 навчальних рівнів, 25+ серверів"}
  - {kind: other, url: "https://www.gamingonlinux.com/2024/02/nullptr-is-an-action-puzzle-hacking-game-where-every-second-counts", note: "GamingOnLinux: 20 секунд після підключення до порту, безпечні маршрути, сентинели"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=NULLPTR+hacking+puzzle+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, collect-all, time-out, touch-death, enemy-patrol, visited-trail, level-select, sequential-levels, level-unlock, score-records, difficulty-levels, game-settings, sound-warnings, message-log, game-screen, +route-trace, +backtrack-erase, +trace-meter, +trace-reset-cell, +stack-memory-nodes, +color-filter-route, +color-gated-pickup, +enemy-on-colored-cells, +ghost-run, +step-mode-hold, +lore-entries]
proposes: ["+effect:stack_push", "+effect:meter_rate", "+cond:on_route", "+trigger:route_crossed", "+role:segment", "+ui:trace-monitor", "+ui:route-profile", "+ui:stack-slots", "+feature:ghost-run", "+feature:step-mode-hold", "+window:corp-select", "+card:route-trace"]
author: opus
date: 2026-11-23
---

# NULLPTR — 20 секунд на злам: веди маршрут сіткою вузлів, забери всі бази даних і вийди, поки трасування не впіймало

## Суть
Гравець — хакер, що підключається до сервера мегакорпорації через порт і в реальному часі веде курсор по квадратній сітці вузлів. Рух лишає видимий **слід-маршрут**; повернення назад тим самим шляхом стирає слід і зменшує «експозицію». Мета — завантажити всі бази даних сервера й піти непоміченим; заважають програми-сентинели, гейти й фаєрволи, а **стек-памʼять** дозволяє зберігати, переставляти й переписувати вузли даних, змінюючи сам сервер. Автор називає це «action-puzzle»: розвʼязок думається, але виконується руками за <20 с. Сімʼя — `maze-arcade` (ручне керування в реальному часі), а не `program-robots`: «команди» в терміналі — лише журнал дій гравця.

## Поле і час
- Сервер — прямокутна рамка з квадратною сіткою вузлів-клітин; вузли мають колір (білий, червоний, зелений, жовтий, синій), координати видно в журналі: `jump to (3,7)`.
- Шари: вузли й зʼєднання · слід маршруту (лінія від порту до курсора) · сентинели, бази даних, гейти, фаєрволи, фільтри.
- Real-time: після підключення до порту йде вікно в 20 с; панель Trace Monitor показує шкалу трасування й секунди. Попередження звуком і краєм екрана на 10 і 5 с.
- Налаштування доступності сповільнює гру; утримання Shift / Space / Ctrl / плечової кнопки геймпада переводить рух у покроковий — одна клітина за натиск.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Хакер (курсор) | player | позиція (x,y) | ходить сіткою вузлів, тягне за собою маршрут |
| Маршрут (слід) | segment | список вузлів від порту | видимий; хід назад знімає останні вузли; зачепили сентинелом — трасування прискорюється |
| Порт | gate | позначка-череп, якщо небезпечний | вхід на сервер і місце відключення; біля «черепа» сентинел може вдарити на вході |
| База даних | pickup | колір; біла — публічна | завантажується, коли маршрут до неї дійшов; кольорова — лише зі зʼєднанням того ж кольору (?) |
| Вузол даних | object | колір, номер (`#100`) | можна покласти в стек-памʼять (`push`), переставити, переписати |
| Стек-памʼять | supply | кілька слотів | зберігає вузли поза полем; порядок — стековий (?) |
| Сентинел | enemy | тип | рухається лише червоними вузлами; дотик до хакера або маршруту прискорює трасування |
| TENGU | enemy | зона впливу | небезпечна область навколо (розширена в 1.1) |
| PULSAR | enemy | інтервал | «стріляє» з інтервалом (?) |
| FLYTRAP | hazard | вузол | зайняти вузол із ним — виявлення |
| SYMBIOTE | enemy | — | чіпляється до зʼєднання й може вибухнути; при відключенні вертається на місце |
| MUTATOR | enemy | — | новий у 1.11; поведінку не знайдено (?) |
| Гейт | gate | — | перетнути можна лише на достатній швидкості (?) |
| Фаєрвол | terrain | білий | скидає трасування, навіть коли маршрут тримає зелені вузли |
| Фільтр | switch | колір | вимикає всі вузли даних свого кольору, що стоять у маршруті перед ним |
| Стрілки годинника | hazard | обертаються (?) | рівень TIME; перетин — виявлення |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_node)` → ТО `move(hacker, dir)`, `custom: «вузол додається в кінець маршруту»`.
- КОЛИ `input(dir)` → ЯКЩО `custom: «наступний вузол — попередній вузол маршруту»` → ТО `move(hacker, dir)`, `custom: «останній вузол знімається з маршруту, слід стирається»` (безпечно з 1.1).
- КОЛИ `input(connect)` → ЯКЩО `occupied(cell, port)` → ТО `timer(start, 20)`, `custom: «маршрут починається з порту»`.
- КОЛИ `enter(hacker, database)` → ЯКЩО `same(route, database, color)` або `state(database, white)` → ТО `pickup(hacker, data)`, `message(get data access)`.
- КОЛИ `input(push)` → ЯКЩО `occupied(cell, data_node)` → ТО `custom: «вузол іде в стек-памʼять»` → `take`/`place` пізніше в інше місце (?).
- КОЛИ `enter(route, filter)` → ТО `set_state(data_node[color = filter], off)` для вузлів, що стоять у маршруті раніше за фільтр.
- КОЛИ `enter(hacker, firewall)` → ТО `custom: «трасування скинуто»`.
- КОЛИ `contact(sentinel, hacker)` або `contact(sentinel, route)` → ТО `custom: «трасування прискорюється»`; на складності Lethal — `lose` одразу.
- КОЛИ `tick` → ТО `move(sentinel, red_nodes_only)` — `custom: «сентинел ходить лише червоними вузлами»`.
- КОЛИ `enter(hacker, flytrap_node)` → ТО `custom: «виявлення»`.
- КОЛИ `contact(symbiote, route)` → ТО `attach(symbiote, route)`; КОЛИ `custom: «відключення»` → ТО `respawn(symbiote, start)`.
- КОЛИ `counter(trace, >=, full)` → ТО `lose` — трасувальник блокує доступ.
- КОЛИ `reach(hacker, port)` → ЯКЩО `all_gone(database)` → ТО `win`; ЯКЩО `not state(hacker, detected)` → `custom: «ghost run»`, найкращий час записано.
- Перемога: усі бази завантажено й відключено вчасно · Поразка: трасування заповнилось (або виявлення на Lethal) · Рахунок: найкращий час сервера + відсоток ghost runs (від нього — досягнення).

## Керування і ввід
- Клавіатура або геймпад (повна підтримка, режим «лише клавіатура»): стрілки — рух на сусідній вузол; утримання Shift / Space / Ctrl / плеча — покроково.
- Меню корпорацій: ▲▼ — система (корпорація), ◀▶ — сервер, Z — злам (увійти), C — прочитати дані (лор).
- Демо: H на вибраному рівні відкриває його.
- Клавіша `push` і переписування стеку — (?), у журналі видно `push`, `push #100`.

## Вікна, меню, HUD
- `custom-window` «система»: логотип корпорації (Polaris, Vita Labs, Yosai Sec …), цитата-лор, «Press C to read data», BEST TIME, ряд серверів-іконок (привид — ghost run, замок — закрито), назва «105. NULL POINTER», підказки клавіш.
- `game-screen`: ліворуч поле сервера з назвою («205. TEMPTATION») і секундоміром; праворуч 4 панелі:
  - TRACE MONITOR — `custom: «шкала трасування з іконкою привида»` + секунди;
  - ROUTE PROFILE — `custom: «рівні 0…5+ для кожного кольору»` (що саме міряє — (?));
  - STACK MEMORY — `custom: «слоти стеку»` + підказка `push >`;
  - COMMAND TERMINAL — `message-log`: `jump to (3,7)`, `push #100`, `> get data access`.
- `settings-window`: швидкість гри, складність (Lethal), гучність, scanlines (з 1.1 вимкнено за замовчуванням).
- Переходи: система → сервер (Z) → game-screen → (вийшов / впіймано) → система; заблокований сервер показує, які інші треба зламати.

## Фічі поза полем
- 125+ рівнів у 4 мегакорпораціях; сервери відкриваються після інших (`level-unlock`); демо — 17 навчальних рівнів.
- `ghost-run`: пройти без виявлення; найкращий час на сервер; досягнення за відсоток ghost runs.
- `difficulty-presets` (Lethal — виявлення = кінець), `speed-control`, `step-mode`, `sound-warnings` на 10/5 с.
- Лор корпорацій (дані з серверів читаються окремо); Steam Cloud, досягнення, Rich Presence; локалізація PT-BR.

## Варіації й родичі
- [pac-man](pac-man.md) — зібрати все на сітці, оминаючи ворогів зі своїми правилами руху; [tron-light-cycles](tron-light-cycles.md), [snake](snake.md) — слід за рухом як головна сутність; тут слід можна змотати назад.
- [stack-machines](../program-robots/stack-machines.md) — стек як памʼять; тут стек тримає вузли поля.
- [chips-challenge](chips-challenge.md) — кольорові «дозволи»: тут колір зʼєднання відкриває бази того ж кольору.
- Осі варіацій: **що лишає рух** (нічого / слід-перешкода Tron / слід-маршрут, який можна змотати); **що робить ворог із слідом** (вбиває / прискорює таймер); **таймер** (фіксований / скидається спеціальною клітиною).

## Цікавинки для курсу
- Маршрут як стек клітин: крок уперед — push, крок назад тим самим шляхом — pop зі стиранням сліду — 🥉 (стек і перевірка «чи це попередня клітина»).
- Шкала трасування: таймер, що прискорюється від дотику ворога до сліду й скидається фаєрволом — 🌳.
- Фільтр кольору, що вимикає вузли **перед ним** у маршруті: обчислення над впорядкованим списком — 🥉.
- Сентинели, обмежені клітинами свого кольору (окремий граф руху на тип ворога) — 🌳.
- Стек-памʼять вузлів: забрати вузол з поля, переставити, повернути — 🥈 (зміна поля через структуру даних).
- Ghost run + найкращий час як друга мета поруч із проходженням — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ рух; `collect-all` ↔ усі бази; `time-out` ↔ трасування; `touch-death` ↔ сентинел на Lethal; `enemy-patrol` ↔ сентинели; `visited-trail` ↔ слід; `level-select` + `sequential-levels` + `level-unlock` ↔ сервери корпорацій; `score-records` ↔ найкращий час; `difficulty-levels` ↔ Lethal; `game-settings` ↔ швидкість; `sound-warnings` ↔ 10/5 с; `message-log` ↔ термінал; `game-screen`.
- **Нема** → пропозиції карток:
  - `+route-trace` «Маршрут-слід від точки входу» · entities/move · 🥉 · слот {erase_on_backtrack: bool}.
  - `+backtrack-erase` «Повернення стирає слід» · entities/move · 🌳.
  - `+trace-meter` «Шкала виявлення, що росте з часом і від дотиків» · game-logic/lose · 🌳.
  - `+trace-reset-cell` «Клітина, що скидає таймер» · entities/interact · ☘️.
  - `+stack-memory-nodes` «Стек, куди кладуться клітини поля» · entities/state · 🥈.
  - `+color-filter-route` «Фільтр вимикає вузли свого кольору раніше в маршруті» · entities/interact · 🥉.
  - `+color-gated-pickup` «Предмет береться лише зʼєднанням свого кольору» · entities/interact · 🌳.
  - `+enemy-on-colored-cells` «Ворог ходить лише клітинами свого типу» · entities/move · 🌳.
  - `+ghost-run` «Пройти непоміченим — окрема позначка» · game-logic/score · ☘️; `+step-mode-hold` «Утримання клавіші = рух по клітині» · interface/input · ☘️; `+lore-entries` «Тексти-лор, що відкриваються проходженням» · interface/menus · ☘️.

## Пропозиції до словників
- `+effect:stack_push` — покласти клітину/вузол у стек поза полем (NULLPTR; родич `push_tape` з Manufactoria).
- `+effect:meter_rate(name, ×k)` — змінити швидкість наповнення шкали (трасування прискорюється від дотику сентинела; поки — `custom`).
- `+cond:on_route` — клітина належить маршруту гравця; `+trigger:route_crossed` — ворог перетнув слід.
- `+role:segment` — слід маршруту як сутність (є в коді, у `roles.md` ще нема).
- `+ui:trace-monitor` — шкала виявлення з секундами; `+ui:route-profile` — гістограма кольорів маршруту; `+ui:stack-slots` — слоти стеку.
- `+feature:ghost-run` · `+feature:step-mode-hold` · `+window:corp-select` — вибір «системи» з лором і рядом рівнів.
- `+card:route-trace`.

## Джерела
- ⭐ [Steam: NULLPTR](https://store.steampowered.com/app/1579650/NULLPTR/) — опис і список фіч (20-second infiltration window, reversible routes, stack memory, sentinels / gates / firewalls, 125+ stages, ghost runs), теги Grid-Based Movement, Real-Time; знімки екрана гри й меню корпорацій.
- Steam News (ISteamNews API, appid 1579650): демо (17.01.2024), оновлення після Next Fest (16.02.2024: покроковий рух, попередження 10/5 с, порти з черепом), патчі 1.01–1.13 (TENGU, PULSAR, FLYTRAP, SYMBIOTE, MUTATOR, білі бази й фаєрволи, backtracking, Lethal, стрілки годинника).
- [Steam: NULLPTR Demo](https://store.steampowered.com/app/2771570/NULLPTR_Demo/) — демо, 16.01.2024.
- [GamingOnLinux](https://www.gamingonlinux.com/2024/02/nullptr-is-an-action-puzzle-hacking-game-where-every-second-counts) — 20 с після підключення до порту, «safe routes», сентинели.
- IndieDB / ModDB (відео «sentinel programs», «route filter») — бачив лише сніпети пошуку: сентинели ходять тільки червоними вузлами й прискорюють трасування, фільтр вимикає вузли свого кольору раніше в маршруті; сторінки віддають 403.
- YouTube: пошук «NULLPTR hacking puzzle gameplay».

## Непевне
- (?) Як саме працює стек-памʼять: які вузли можна `push`, як їх дістати й «переписати»; що означає `#100`.
- (?) Чи кольорова база береться лише зʼєднанням того ж кольору — висновок з патчу «білі бази доступні незалежно від кольору зʼєднання».
- (?) Що міряє Route Profile (кількість вузлів кожного кольору в маршруті?) і чому сума секундоміра й Trace Monitor не завжди 20.
- (?) Вихід — повернення в порт («шлях назад до відключення»), чи будь-який порт.
- (?) Поведінка PULSAR, MUTATOR, гейтів («потрібна швидкість») і стрілок годинника — лише назви з патчів.
- (?) Четверта мегакорпорація на знімках не видна; розмір сітки не перевіряв.
