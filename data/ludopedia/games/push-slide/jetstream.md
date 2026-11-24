---
title: Jetstream
slug: jetstream
aka: [Streamline]
family: push-slide
also: [connect-rotate]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2019
platforms: [PC, macOS, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/738860/Jetstream/", best: true, note: "трейлер і 8 знімків: поле-острів, хмари, ключі й замки, грозові хмари, заправки; теги Grid-Based Movement, Turn-Based"}
  - {kind: other, url: "https://indiegamesplus.com/jetstream-is-about-setting-puzzling-flight-paths/", note: "найдокладніший опис правил: літак летить до упору, хмари, грозові хмари, слід вітру як стіна, заправки стирають слід"}
  - {kind: other, url: "https://www.criticalhit.net/review/jetstream-review/", note: "огляд 7.5/10: свій слід не перетнути, тимчасові хмари, грози, що розростаються, пара порталів, undo по кроку, 100 пазлів"}
  - {kind: official, url: "https://jetstreamgame.com", note: "сайт гри: 14 механік, 100+ рівнів"}
  - {kind: other, url: "https://thinkygames.com/games/jetstream/", note: "Thinky Games (у фетчі не відкривається)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Jetstream+puzzle+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [move-by-input, move-4dir, inertia-slide, visited-trail, impassable-cells, key-and-door, teleport-pair, wrap-edges, reach-exit, undo-redo, undo-step, restart-level, sequential-levels, level-select, keyboard-controls, swipe-gestures, cell-click, game-screen, main-menu, +trail-wall, +trail-reset-cell, +redirect-arrow-cell, +storm-cloud, +no-fail-undo]
proposes: ["+effect:leave_trail", "+effect:clear_trail", "+role:trail", "+trigger:stopped", "+feature:no-fail", "+card:trail-wall", "+card:trail-reset-cell"]
author: opus
date: 2026-11-23
---

# Jetstream — літак летить до упору й лишає за собою стіну з вітру; доведи його до мітки

## Суть
На маленькому полі-острові з квадратних клітин літак обирає напрям і летить, **доки не впреться** в хмару, край чи інший обʼєкт — класичне «ковзання до упору». Головний поворот: за літаком лишається **слід вітру**, який далі працює як стіна (на нього можна спертись, щоб зупинитись) і як заборона (свій слід не перетнути). Мета — посадити літак на червону мітку. Поразки нема: помилку відкочують кроком назад; 14 механік (ключі й замки, грозові хмари, заправки, що стирають слід, портали, проходи через край) вводяться по черзі в 100+ рівнях. Виросла з джем-гри Streamline (Ludum Dare 34, 2015).

## Поле і час
- Квадратна сітка невеликого розміру (на знімках ~5×6 клітин) в рамці з хмар; клітини — вода або суша, на них стоять обʼєкти. Розміри рівнів — (?).
- Хід = один політ: обрав напрям → літак ковзає до упору, решта світу реагує (тимчасові хмари, грози) (`time: turn`; Steam-теги Turn-Based, Grid-Based Movement, Playable without Timed Input).
- Слід — шар поверх клітин: смуга від точки старту польоту до точки зупинки.
- У рамці з хмар бувають розриви: слід на знімку виходить угору й заходить знизу — прохід через край (тор) (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Літак | player | позиція, напрям | на ввід летить по прямій до першої перешкоди |
| Слід вітру | trail (custom) | клітини пройденого | стоїть як стіна: зупиняє літак перед собою; перетнути його не можна |
| Біла хмара | static | — | непрохідна; літак зупиняється перед нею й може повернути |
| Рамка з хмар | static | розриви (?) | межа поля; у розриві — прохід на протилежний бік (?) |
| Мітка призначення | static | — | ціль рівня |
| Грозова (темна) хмара | hazard | — | «руйнує маршрут» — літак мусить відступити назад |
| Тимчасова хмара | static | таймер (?) | зʼявляється/зникає за ходами (?) |
| Гроза, що розростається | hazard | — | займає нові клітини з ходами (?) |
| Ключ | pickup | — | відкриває замкнену хмару (?) |
| Хмара з замком | gate | — | непрохідна, доки не взято ключ (?) |
| Заправка | terrain | — | стирає весь попередній слід; літак пролітає крізь неї далі |
| Пара порталів (сині) | terrain | пара | вхід в один → вихід з іншого |
| Шеврони-стрілки | terrain | напрям | змінюють/задають напрям польоту (?) |
| Компас | terrain | — | роль не встановлено (?) |
| Жовтий фургон | object | — | роль не встановлено (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `slide(plane, dir)`, `custom: «за літаком лишається слід вітру на кожній пройденій клітині»`.
- КОЛИ `blocked(plane)` (хмара, рамка, слід, обʼєкт попереду) → ТО `block` — політ закінчено, літак чекає новий напрям.
- КОЛИ `input(dir)` → ЯКЩО `occupied(next_cell, trail)` → ТО `block` — у свій слід не полетиш.
- КОЛИ `contact(plane, storm_cloud)` → ТО `custom: «маршрут зруйновано»` — рух назад до безпечної клітини (через undo).
- КОЛИ `enter(plane, fuel_station)` → ТО `custom: «стерти весь попередній слід»`, політ триває крізь заправку.
- КОЛИ `enter(plane, portal)` → ТО `teleport(plane, pair)`, політ триває в тому ж напрямку (?).
- КОЛИ `edge(plane)` → ЯКЩО `cell(edge, gap)` → ТО `wrap(plane)` (?).
- КОЛИ `contact(plane, key)` → ТО `pickup`; КОЛИ `contact(plane, locked_cloud)` → ЯКЩО `has(plane, key)` → ТО `disappear_b`, `take(plane, key)` (?).
- КОЛИ `enter(plane, arrow)` → ТО `face(plane, arrow_dir)` (?).
- КОЛИ `turn_end` → ТО `custom: «тимчасові хмари міняють стан, гроза займає сусідні клітини»` (?).
- КОЛИ `enter(plane, destination)` → ТО `win`, `next_level`.
- КОЛИ `input(undo)` → ТО `undo(1)`.
- Перемога: літак на мітці. · Поразка: нема («no fail state»). · Рахунок: нема (?).

## Керування і ввід
- Напрям польоту — клавіші (Keyboard Only Option), мишею (Mouse Only), дотиком (Touch Only), геймпадом (Full controller support) — за категоріями Steam; як саме задається напрям мишею/дотиком (свайп? клік по клітині?) — (?).
- `Z` — undo на один політ; кнопка undo і в правому верхньому куті екрана.
- Меню — кнопка «⋮» у лівому верхньому куті.

## Вікна, меню, HUD
- `game-screen`: поле-острів по центру; `undo-button` з підписом «Z: UNDO» праворуч угорі; кнопка меню «⋮» ліворуч угорі; інших лічильників на знімках нема.
- `pause-menu` (кнопка «⋮»): пункти — (?).
- `level-select`: розділи-глави, в останньому — 8 рівнів (Critical Hit); вигляд — (?).
- `main-menu`, `settings-window` (гучність — категорія Custom Volume Controls).
- Переходи: main-menu → level-select → game-screen → (мітка) наступний рівень.

## Фічі поза полем
- `levels-sequential` 100+ рукотворних рівнів у главах; 14 механік відкриваються поступово.
- `undo` без ліміту (?), «крок за кроком назад» замість рестарту; `restart-level` (?).
- `achievements` (11 у Steam за RAWG), Steam Cloud, Save Anytime.
- `mouse-and-keyboard`, `touch-controls`, `gamepad-support`; Remote Play на телефоні/планшеті/TV.

## Варіації й родичі
- Предок — Streamline (Ludum Dare 34, 2015) тих самих авторів.
- Родичі: [ice-sliding-puzzles](ice-sliding-puzzles.md) (Inertia, Pokémon-лід), [tomb-of-the-mask](tomb-of-the-mask.md) (ковзання до упору в лабіринті), [pengo](pengo.md); слід-стіна — як у Tron і [flow-free](../connect-rotate/flow-free.md) (шлях не перетинається).
- **Осі варіацій**:
  - **що лишає рух**: нічого (Inertia) / позначку (visited-trail) / стіну, на яку можна спертись (Jetstream) / тіло, що росте (Snake);
  - **як позбутись сліду**: ніяк / undo / спецклітина, що стирає весь слід (заправка);
  - **межа поля**: стіна / розриви-проходи на протилежний бік;
  - **покарання**: смерть і рестарт / нема поразки, лише undo.

## Цікавинки для курсу
- Ковзання до упору + слід, що стає стіною: стан = позиція + множина клітин сліду — 🌳 (на одну множину більше, ніж Inertia).
- Заправка, що стирає слід посеред польоту, і політ далі — ☘️.
- Пара порталів зі збереженням напрямку й прохід крізь розриви рамки — 🌳.
- Undo без поразки: стек станів (позиція + слід + ключі + стан хмар) — 🌳.
- Розвʼязувач BFS по станах (позиція, слід, ключі) з вибухом станів через слід — 🥇 (слід робить простір станів експоненційним).
- Тимчасові хмари й гроза, що розростається з ходами, — 🌳 (клітинний автомат на тік-хід).

## Мапа на каталог
- Є: `move-by-input` + `move-4dir` ↔ вибір напрямку; `inertia-slide` ↔ політ до упору; `visited-trail` ↔ слід (тут він ще й стіна); `impassable-cells` ↔ хмари; `key-and-door` ↔ ключ і замкнена хмара; `teleport-pair` ↔ сині портали; `wrap-edges` ↔ розриви рамки; `reach-exit` ↔ мітка; `undo-redo` + `undo-step` ↔ Z; `restart-level`; `sequential-levels` + `level-select` ↔ глави; `keyboard-controls` + `swipe-gestures` + `cell-click` ↔ клавіші/дотик/миша; `game-screen`, `main-menu`.
- **Нема** → пропозиції карток:
  - `+trail-wall` «Слід руху стає стіною» · entities/move · 🌳 · слоти {crossable: false, stop_on: true}.
  - `+trail-reset-cell` «Клітина стирає весь слід» · entities/interact · ☘️.
  - `+redirect-arrow-cell` «Клітина-стрілка задає напрям руху» · entities/interact · ☘️ (?).
  - `+storm-cloud` «Перешкода, що розростається з ходами» · entities/state · 🌳 (?).
  - `+no-fail-undo` «Поразки нема — лише відкат» · game-logic/history · ☘️.

## Пропозиції до словників
- `+effect:leave_trail` — рух лишає на пройдених клітинах сутність-слід (Jetstream; родичі — Tron, Flow Free).
- `+effect:clear_trail` — стерти весь слід аватара (заправка Jetstream).
- `+role:trail` — слід руху як сутність поля зі своєю поведінкою (стіна, не перетинається).
- `+trigger:stopped` — ковзання завершилось упором (відмінне від `blocked`, коли рух не почався) (?).
- `+feature:no-fail` — гра без поразки, помилка лише відкочується.
- `+card:trail-wall`, `+card:trail-reset-cell` — див. «Мапу».

## Джерела
- ⭐ [Steam: Jetstream](https://store.steampowered.com/app/738860/Jetstream/) — опис (14 механік, 100+ рівнів), теги Grid-Based Movement і Turn-Based, категорії вводу; знімки з хмарами, ключами, замками, грозами, заправками, кнопкою «Z: UNDO».
- [Indie Games Plus](https://indiegamesplus.com/jetstream-is-about-setting-puzzling-flight-paths/) — «moves forward until it hits something», хмари дають повернути, грозові хмари руйнують маршрут, слід вітру як стіна, заправки стирають слід.
- [Critical Hit: огляд](https://www.criticalhit.net/review/jetstream-review/) — свій слід не перетнути, тимчасові хмари, грози, що розростаються, пара синіх порталів, undo по кроку, 100 пазлів у главах.
- [jetstreamgame.com](https://jetstreamgame.com) — офіційний сайт.
- Пошук: OpenCritic/RAWG — 7.5/10, 11 досягнень; походження з Ludum Dare 34 (Streamline) — за результатами пошуку.

## Непевне
- (?) Компас, жовтий фургон, сіра куля біля грозової хмари, шеврони — видно на знімках, роль не встановлено; шеврони як «змінюють напрям» — припущення.
- (?) Ключ і замок: що саме відкривається (хмара з замком зникає?) — зі знімка, без опису.
- (?) Розриви в рамці як прохід на протилежний бік — зі знімка (слід виходить угору й заходить знизу).
- (?) Чи зупиняє слід літак (як стіна), чи лише забороняє перетин — джерела кажуть і те, і те: «additional wall to change your course» і «can't cross paths».
- (?) Механіка тимчасових хмар і гроз, що розростаються, — лише назви з огляду.
- (?) Розміри полів, кількість глав, повний список 14 механік, ввід мишею/дотиком.
- Сімʼя: у черзі `connect-rotate`, файл покладено в `push-slide` — ядро «ковзай до упору» (families.md: Inertia — еталон push-slide); слід-шлях — `also: [connect-rotate]`.
