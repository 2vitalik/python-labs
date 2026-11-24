---
title: Hexahedra
slug: hexahedra
aka: []
family: program-robots
also: [build-sim, thinky]
klass: cursor
axes:
  field: 3d
  time: programmed
  opponent: none
  info: full
  random: runtime
  goal: collect
year: 2024
platforms: [PC (Windows, Linux), Steam Deck]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1248420/Hexahedra/", best: true, note: "Sidequest Ninja, 16.05.2024; опис: сітка команд для петель, лазери й сенсори для розгалужень, розібрати / злити / пофарбувати / телепортувати / підпалити куби, payload, перемотка, редактор, Workshop; знімки фабрики, доріжок команд, колеса часу, гістограм"}
  - {kind: official, url: "https://www.sidequestninja.com/press/hexahedra/", note: "прес-кіт: факти, історія (прототип 2019, Kickstarter 2022), три відео"}
  - {kind: youtube, url: "https://www.youtube.com/watch?v=MFJfSoiqpY0", note: "трейлер «Efficiency is Beautiful» (з прес-кіту)"}
  - {kind: youtube, url: "https://www.youtube.com/watch?v=uwW_Nfu0Qpk", note: "перемотка в дії (з прес-кіту)"}
  - {kind: steam, url: "https://store.steampowered.com/app/2108670/", note: "безкоштовне демо"}
stage: v1
coverage: 45
mechanics: [command-program, sensor-predicates, step-execution, code-editor-window, beam-tracing, teleport, cell-transform, rewind, restart-level, drag-drop-piece, sequential-levels, level-select, in-game-editor, editor-undo, editor-playtest, level-exchange, leaderboard, profile-stats, game-screen, end-screen, +workstation-tracks, +track-shift-branch, +await-input, +collision-halt, +wrong-output-fail, +cube-panels, +panel-paint, +cube-merge-split, +payload-add, +weight-branch, +solution-metrics, +metric-histograms, +run-to-here, +time-wheel, +workshop-sharing, +narrative-scenes]
proposes: ["+trigger:exec(cmd)", "+effect:crash", "+effect:wait_for", "+effect:jump_track(dir)", "+effect:reverse_track", "+cond:weight(op, n)", "+cond:beam_hits_own_color", "+role:workstation", "+ui:command-track", "+ui:time-wheel", "+ui:metric-histogram", "+window:stats-breakdown", "+feature:run-to-here", "+feature:workshop-sharing"]
author: opus
date: 2026-11-23
---

# Hexahedra — програмуєш станції фабрики доріжками команд: розбери, пофарбуй і збери куби за специфікацією

## Суть
Пазл-оптимізатор у дусі Zachtronics: у тривимірну раму фабрики ставиш пристрої (робочі станції, лазери, фарбувальники, телепорти) і програмуєш їх **доріжками команд** — рядами слотів з іконками, що виконуються по кроку й крутяться петлею. Куб складається з панелей на гранях; фабрика бере куби й панелі з джерел, розбирає, зливає, фарбує, додає вантаж і відвантажує на ціль, яка має збігтися зі специфікацією («Matches 1» з розгорткою куба). Розгалуження — сенсорами: лазер, що влучив у свій колір, ваги з порогом, сенсор панелі. Розвʼязок міряють трьома метриками (Steps, Commands, Devices) з гістограмами гравців; налагодження — перемоткою часу назад колесом.

## Поле і час
- Фабрика — 3D-рама з трубок: позиції кубів утворюють тривимірну сітку; між позиціями куби пересувають станції й телепорти. Розмір фабрики, джерела, цілі й дозволені пристрої задає рівень (у редакторі — так само).
- Шари: рама й позиції · пристрої (станції, лазери, сенсори, фарбувальники) · куби з панелями й вантажем.
- Час `programmed`: гравець будує й програмує, потім запускає. Тік = **крок** (Step): кожна станція виконує одну команду своєї доріжки; кількість кроків до виконання квоти — головна метрика.
- Колесо часу внизу: пуск, пауза, крок, прискорення, стоп; ручка таймлайну крутиться назад — фабрика показує свій стан у минулому.
- Деякі джерела випадкові з налаштовуваною ймовірністю (тому `random: runtime`).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Робоча станція (workstation) | player | 1+ доріжок команд | виконує команди доріжки по кроку: бере, обертає, штовхає, віддає куб (?); неактивна станція, що отримала куб, — провал |
| Доріжка команд (command track) | mark | до 10 слотів, напрям | ряд команд-іконок; петля; доріжки складаються в «сітку команд» |
| Джерело (Sourcer) | spawner | що дає, % (може бути випадковим) | подає куби або панелі; кількість джерел рівень може обмежити |
| Відвантажувач (Shipper) | static | ціль «0 / 5» | приймає куб; не той — «Incorrect Ship», провал |
| Куб | object | панелі на 6 гранях, вага, вантаж | рухається лише пристроями; зіткнення двох кубів зупиняє фабрику |
| Панель | tile | метал / дерево / скло, колір | грань куба; горить, ламається, бʼється при зіткненні |
| Лазер | switch | колір | розгалужує програму: влучив промінь у щось свого кольору чи ні; лампи червона / зелена |
| Сенсор панелі (Panel Sensor) | switch | — | розгалуження за панеллю (?) |
| Ваги (Weigher) | switch | поріг (слайдер) | розгалуження: вага куба ≥ порогу |
| Телепорт | conduit | буфер | переносить куб далеко, через прогалини рами; коротко тримає куб у буфері |
| Фарбопульт (Spray Painter) | object | дозволені кольори | фарбує панель |
| Крапельний фарбувальник (Drop Painter) | object | колір | стріляє краплями фарби, фарбує й «нутро» куба |
| Склад панелей (Panel Storer) | container | — | зберігає панелі |
| Додавач панелей / вантажу | object | тип вантажу (крихкий, …) | додає панель або вантаж; вантаж переживає злиття кубів |
| Нагрівач (Heater) | hazard | — | підпалює (?) — у статистиці є «Burned» |
| Декоратор | object | — | штампує декор на куб |
| Переробник (Recycler) | sink | — | знищує панель («Recycled» у статистиці) |
| Мегалазер | hazard | потужний промінь | промінь треба втримати, інакше руйнує фабрику |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(play)` → ТО щокроку `exec(cmd)` поточного слота кожної доріжки, далі вказівник іде на наступний слот; кінець доріжки → петля на початок.
- КОЛИ `exec(await cube)` → ЯКЩО `not occupied(workstation, cube)` → ТО `custom: «станція чекає куб»` (`+effect:wait_for`).
- КОЛИ `exec(shift track up|down)` → ТО `custom: «виконання переходить на доріжку вище / нижче»` — так робляться гілки в сітці команд.
- КОЛИ `exec(reverse track)` → ТО `custom: «доріжка виконується у зворотний бік»`; три команди задають напрям доріжки під час роботи (додані, але на 2023 ще вимкнені).
- КОЛИ `exec(laser)` → ЯКЩО `line_of_sight(laser, same_color)` → ТО одна гілка; інакше інша.
- КОЛИ `exec(weigh)` → ЯКЩО `custom: «вага куба ≥ порогу»` → ТО гілка.
- КОЛИ `exec(paint)` → ЯКЩО `custom: «колір дозволений рівнем»` → ТО `paint(panel, color)`.
- КОЛИ `exec(merge)` → ТО `merge(cube_a, cube_b → cube)`; вантаж зберігається.
- КОЛИ `exec(teleport)` → ТО `teleport(cube, pair)`.
- КОЛИ `contact(cube, cube)` → ТО `crash` — фабрика стоп, вікно провалу в місці зіткнення; скляна панель бʼється (?).
- КОЛИ `enter(cube, shipper)` → ЯКЩО `same(cube, target, spec)` → ТО `counter(shipped, +1)`; інакше `lose` («Incorrect Ship»).
- КОЛИ `custom: «куб передано неактивній станції»` → ТО `lose`.
- КОЛИ `custom: «промінь мегалазера не втримано»` → ТО `custom: «промінь руйнує фабрику»`, `lose`.
- КОЛИ `counter(shipped, ==, quota)` → ТО `win`, `window(stats-breakdown)`.
- Перемога: квота правильних кубів відвантажена · Поразка: зіткнення, не той куб, куб у неактивну станцію · Рахунок: Steps, Commands, Devices (+ Command Tracks, Workstations, Panels Destroyed: Recycled / Burned / Smashed), найкраще й рекорд.

## Керування і ввід
- Миша (є режим «лише миша»): перетягнути пристрій у раму, команду — у слот доріжки; кнопки над доріжкою — розвернути напрям, видалити.
- Колесо часу: пуск / пауза / один крок / прискорення / стоп; ручку таймлайну крутити назад — перемотка.
- `Run To Here`: клавіша 5 над слотом — фабрика йде, доки станція не дійде до цієї команди; команда `Pause` у доріжці — зупинка з наближенням камери.
- End — перемикає стан «до зупинки» і стан редагування; R — рестарт, Space — далі (діалог).

## Вікна, меню, HUD
- `game-screen`: рама фабрики в 3D; доріжки команд біля станцій (`+ui:command-track`, `instruction-highlight` — біла риска поточного слота); `+ui:time-wheel` з лічильником кроків; праворуч Sources (тип, %) і Targets (зразок, «0 / 5»); спливна карточка «Matches 1» з розгорткою куба-хреста; кнопки зверху ліворуч (вигляд, довідка).
- `dialogue-window`: сюжетні сцени (ілюстрований персонаж, текст, Restart R / Continue Space).
- `end-screen` «LEVEL COMPLETE»: таблиця Stats — Current / Best / Record; гістограми Steps, Commands, Devices з мітками Best / This / Prev; Friends Stats; Continue Editing (Esc) / Return to Menu (Enter); окремий екран «New Record».
- `editor-window` — редактор пазлів (розмір фабрики, джерела, цілі, дозволені пристрої, закріплені налаштування; undo, туторіал); вибір рівня і Workshop-пазли.
- Вікно провалу — у місці проблеми на полі (зіткнення, не той куб).

## Фічі поза полем
- Кампанія з сюжетом (кар'єра на фабриці кубів, змова; побічна історія з восьминогом); рівні з номерами (щонайменше 26) і окремі туторіальні.
- `rewind`, `step-mode`, `speed-control`, `+run-to-here`.
- Статистика: глобальні гістограми, друзі, рекорди за категоріями; можна відмовитись від збору статистики.
- `level-editor` + Steam Workshop (вивантажити лише розвʼязаний пазл; свої гістограми, без досягнень).
- Досягнення, Steam Cloud, колірні альтернативи, «camera comfort».

## Варіації й родичі
- [opus-magnum](opus-magnum.md), [infinifactory](infinifactory.md), [spacechem](spacechem.md) — пристрої з програмою-таймлайном, метрики й гістограми, зіткнення = зупинка.
- [kaizen-a-factory-story](kaizen-a-factory-story.md) — фабрика з програмованими руками; [manufactoria](manufactoria.md) — розгалуження за кольором.
- [star-stuff](star-stuff.md), [hard-chip](hard-chip.md) — інші програмовані фабрики корпусу.
- Осі варіацій: **програма** (таймлайн на всіх / доріжка на станцію / сітка доріжок з переходами); **розгалуження** (нема / сенсор кольору / вага / промінь); **предмет** (атоми / блоки / куб із шістьма гранями-панелями).

## Цікавинки для курсу
- Сітка доріжок: вказівник іде слотами, `shift up/down` переводить на іншу доріжку, `reverse` міняє напрям — 🥉 (маленький інтерпретатор із 2D-програмою).
- Куб як 6 граней: обертання куба переставляє панелі, збіг зі специфікацією за розгорткою — 🥈 (групи поворотів куба).
- Детермінована симуляція + перемотка назад: знімки стану на кожен крок — 🥈.
- Виявлення зіткнень кубів на 3D-сітці з точкою провалу — 🥉.
- Три метрики й гістограми результатів гравців — 🌳.
- Розгалуження лазером «влучив у свій колір» — 🌳 (трасування променя по 3D-сітці — 🥉).

## Мапа на каталог
- Є: `command-program` ↔ доріжки; `sensor-predicates` ↔ лазер, ваги, сенсор панелі; `step-execution` ↔ крок, Run To Here, пауза; `code-editor-window` ↔ доріжки біля станцій; `beam-tracing` ↔ лазер; `teleport` ↔ телепорт; `cell-transform` ↔ фарбування / підпал; `rewind` ↔ колесо часу; `restart-level`; `drag-drop-piece` ↔ пристрої й команди; `sequential-levels` + `level-select`; `in-game-editor` + `editor-undo` + `editor-playtest` + `level-exchange` ↔ редактор і Workshop; `leaderboard` + `profile-stats` ↔ гістограми й друзі; `game-screen`, `end-screen`.
- **Нема** → пропозиції карток:
  - `+workstation-tracks` «Станція з кількома доріжками команд» · game-logic/program · 🥉.
  - `+track-shift-branch` «Перехід на сусідню доріжку як гілка» · game-logic/program · 🥉.
  - `+await-input` «Команда чекає предмет» · game-logic/program · 🌳.
  - `+cube-panels` «Обʼєкт із 6 гранями-панелями» · entities/state · 🥈; `+panel-paint` · 🌳; `+cube-merge-split` «Злити / розібрати куби» · entities/interact · 🥉; `+payload-add` · ☘️.
  - `+weight-branch` «Розгалуження за вагою з порогом» · game-logic/program · 🌳.
  - `+run-to-here` «Виконати до вибраної команди» · game-logic/program · 🌳; `+time-wheel` «Колесо часу з перемоткою» · interface/input · 🥉.
  - Повтори: `+collision-halt`, `+wrong-output-fail`, `+solution-metrics`, `+metric-histograms` (Opus Magnum, Infinifactory), `+workshop-sharing` (A=B), `+narrative-scenes`.

## Пропозиції до словників
- `+trigger:exec(cmd)` — програма виконала команду (є в 🔥, у ✅ ще нема).
- `+effect:crash` — аварія фабрики, зупинка з точкою провалу; `+effect:wait_for` — чекати предмет; `+effect:jump_track(dir)` — перейти на сусідню доріжку; `+effect:reverse_track` — змінити напрям доріжки.
- `+cond:weight(op, n)` — вага обʼєкта; `+cond:beam_hits_own_color` — промінь влучив у свій колір.
- `+role:workstation` — програмований пристрій, що не ходить (зараз — `player`).
- `+ui:command-track` · `+ui:time-wheel` · `+ui:metric-histogram`.
- `+window:stats-breakdown` — таблиця метрик Current / Best / Record після рівня.
- `+feature:run-to-here` · `+feature:workshop-sharing`.

## Джерела
- ⭐ [Steam: Hexahedra](https://store.steampowered.com/app/1248420/Hexahedra/) — опис (grid command system, lasers and proximity sensors, split / merge / paint / teleport / burn / payloads, rewind, editor, Workshop), теги, знімки: рама фабрики, доріжки з 10 слотами, колесо часу, Sources / Targets, «Matches 1», діалог, LEVEL COMPLETE з гістограмами.
- Steam News (ISteamNews API, appid 1248420, 2022–2025): пристрої (Laser, Panel Sensor, Weigher, Teleporter + буфер, Spray / Drop Painter, Panel Storer / Adder, Payload Adder, Heater, Decorator, Recycler, Megalaser), команди (Pause, Run To Here, Shift Track Up/Down, Reverse Track, Await Cube), провали (зіткнення, Incorrect Ship, неактивна станція), метрика Steps, редактор (2023), Workshop.
- [Прес-кіт Sidequest Ninja](https://www.sidequestninja.com/press/hexahedra/) — факти, історія, команда, відео: [трейлер](https://www.youtube.com/watch?v=MFJfSoiqpY0), [перемотка](https://www.youtube.com/watch?v=uwW_Nfu0Qpk), [велика фабрика](https://www.youtube.com/watch?v=z-XW_Fyyw-c).
- [Steam: Hexahedra Demo](https://store.steampowered.com/app/2108670/) — демо.

## Непевне
- (?) Точний набір команд станції (на знімках іконки: «сонце», поворот, стрілка-поштовх, годинник, стрілка з дверима, «дім») і що кожна робить — назви й дії не знайшов, крім перелічених у патчах.
- (?) Чи сітка доріжок — це саме кілька доріжок однієї станції з переходами `shift up/down`; висновок з назв команд і знімка (дві доріжки біля однієї станції).
- (?) Що робить Panel Sensor і Heater; як ламаються скляні панелі.
- (?) Кількість рівнів і розділів кампанії; чи всі рівні мають однакову квоту.
- (?) Steam Deck — зі сніпета пошуку (steambase), не з магазину.
