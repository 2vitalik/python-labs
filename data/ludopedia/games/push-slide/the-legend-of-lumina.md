---
title: The Legend of Lumina
slug: the-legend-of-lumina
aka: [Legend of Lumina]
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: collect
year: 2022
platforms: [web, Windows, Linux]
links:
  - {kind: itch, url: "https://wizbane.itch.io/the-legend-of-lumina", best: true, note: "грати в браузері; керування, changelog (undo з v1.1.0), ~50 областей, коментарі про тварин-здібності"}
  - {kind: play, url: "https://html-classic.itch.zone/html/10877122/web/index.html", note: "Godot-експорт; index.pck — сцени й скрипти (Pawn.gd, Player, Grid, Animal)"}
  - {kind: steam, url: "https://store.steampowered.com/app/2638340/The_Legend_of_Lumina/", note: "Steam-версія 2024, безкоштовна"}
  - {kind: other, url: "https://itch.io/jam/zeldajam-22/rate/1355825", note: "KB Games Zeldajam '22 — сторінка оцінок"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=The+Legend+of+Lumina+wizbane+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, keyboard-controls, swipe-gestures, push-object, inertia-slide, fill-hole, destructible-blocks, undo-step, restart-level, save-autosave, map-window, main-menu, pause-menu, settings-window, volume-control, movement-animation, particles, sound-effects, background-music, +ability-gating, +open-world-puzzles, +flip-screen-rooms, +bridge-cell, +water-swim, +floating-block, +axis-roll, +stairs-vertical-only, +leap-over-gap, +climb-vertical, +topple-to-roller, +terrain-stops-roller, +undo-by-replay, +companion-hint-map, +collect-companions-ending]
proposes: ["+effect:jump", "+effect:climb", "+effect:topple", "+effect:float", "+cond:roll_axis", "+card:axis-roll", "+card:terrain-stops-roller", "+card:topple-to-roller", "+card:undo-by-replay", "+window:dialogue-window", "+feature:ability-gating"]
author: opus
date: 2026-11-23
---

# The Legend of Lumina — Zelda-подібний ліс зі штовхальних екранів: блоки, колоди, кулі й колони по-різному поводяться з водою, ямами й травою, а кожна знайдена тварина дає нову здатність ходити

## Суть
Покрокова Sokoban-пригода з видом згори на Godot (KB Games Zeldajam '22): світ із ~50 екранів-областей, майже в кожній — пазл. Головне — **кожен тип обʼєкта має свою фізику**: блок зсувається на 1, колода котиться вздовж однієї осі, куля — в будь-який бік, а вода, ями, трава й сходи по-різному їх зупиняють, топлять чи перетворюють на міст. Сім тварин (лис, білка, кролик, ведмідь, олень, видра, сова) дають здатності, що відкривають нові ходи й ділянки — метроїдванія-гейтинг; зібрав усіх — фінал з єдинорогом.

## Поле і час
- Квадратна сітка (клітина 24 px), світ — сітка екранів `(x, y)`; край екрана — клітини-виходи `EXIT_NORTH/SOUTH/EAST/WEST`, що ведуть на сусідній екран, якщо він існує.
- Шари: TileMap-рельєф (тип клітини за назвою тайла) + «пішаки» поверх (блоки, колоди, кулі, лілії, колони, тварини, дерево, невидима стіна); тип клітини = тип пішака, якщо він там є, інакше рельєф.
- Хід = один крок гравця (з можливим поштовхом); анімації — твіни, котіння триває пропорційно відстані. Без вводу світ не змінюється.
- Порядок екранів видно з імен сцен: Tutorial1–7, Logs1–3, Balls1–4, Columns1–3, BrokenBlocks1–2, River1–4, `<Тварина>Intro/Level/Exit`, End1–4, Secret.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Героїня | player | знайдені тварини, стан swimming/climbing/flying | крок 4 напрямки; штовхає; здібності від тварин |
| Підлога (`EMPTY`) | terrain | — | прохідна всім |
| Стіна / `SOLID` / невидима стіна | static | — | непрохідна (`SOLID` не проходить навіть сова) |
| Трава (`GRASS`) | terrain | — | гравець ходить; блок на неї не штовхається; котний обʼєкт у ній зупиняється |
| Хащі (`BUSH`) | terrain | — | прохідні лише з кроликом |
| Сходи (`STEPS`) | terrain | — | гравець — лише вгору/вниз; котний обʼєкт скочується лише вниз |
| Мілководдя (`SHALLOW`) | terrain | — | гравець бреде; котний обʼєкт зупиняється з ударом |
| Глибока вода (`DEEP`) | terrain | — | лише з видрою (плисти) або перестрибнути з оленем; обʼєкти тонуть |
| Яма (`HOLE`) | terrain | — | обʼєкт падає й засипає її; олень перестрибує |
| Засипана яма (`FILLED_HOLE`) | terrain | — | прохідна; котний обʼєкт у ній зупиняється |
| Лоза / дерево (`VINE`, `TREE`) | terrain | — | лише з білкою і лише вертикально |
| Блок (`BLOCK`) | object | `roll: NONE` | зсувається на 1 у підлогу, воду, яму, лілію |
| Колода (`LOGH` / `LOGV`) | object | `roll: HORIZONTAL / VERTICAL` | уздовж своєї осі котиться до упору (≤ 32 клітини), поперек — зсувається на 1 |
| Куля (`BALL`) | object | `roll: BOTH`, `can_break_blocks` | котиться в будь-який бік, розбиває уламки |
| Стояча колона (`COLUMN`) | object | — | не штовхається; ведмідь її валить |
| Повалена колона (ColumnH / ColumnV) | object | `roll` по осі, `can_break_blocks` | котиться як колода й розбиває уламки |
| Уламки (`BROKENBLOCK`) | static | — | не штовхаються; зникають від удару кулі чи колони |
| Лілія / пліт (`LILY`) | platform | на глибокій воді | гравець стає на неї; штовхається лише по воді |
| Тварина (лис, білка, кролик, ведмідь, олень, видра, сова) | pickup | тип, колір | дотик — здібність, діалог, автосейв |
| Таємні тварини (AnimalSecret) | pickup | — | прибираються, якщо тварину вже знайдено (?) |
| Єдиноріг | neutral | — | фінальна сцена, коли зібрано всіх |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `cell(next, floor | grass | shallow | filled_hole | lily)` → ТО `move(player, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, wall | solid)` → ТО `block`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, steps)` і `moving(player, up | down)` → ТО `move(player, dir)`; інакше `block`.
- КОЛИ `reach(player, exit)` → ЯКЩО `custom: «сусідній екран у цьому напрямку існує»` → ТО `custom: «перейти на сусідній екран»`.
- КОЛИ `contact(player, block | log | ball)` → ЯКЩО обʼєкт може рушити (правила нижче) → ТО `push`, `move(player, dir)`; інакше `block` (ланцюгом не штовхаються: обʼєкт у цільовій клітині — перешкода).
- КОЛИ `contact(player, block | log)` → ЯКЩО `custom: «блок, або колода поперек її осі»` і `cell(next, floor | deep | hole | lily)` → ТО `push` на 1; трава, мілководдя, сходи й засипана яма — `block`.
- КОЛИ `contact(player, ball | log | column_roller)` → ЯКЩО `custom: «напрямок уздовж осі котіння»` → ТО `slide(obj, dir)`: проходить підлогу; зупиняється **в** клітині трави, глибокої води, ями, лілії, мілководдя чи засипаної ями; зупиняється **перед** блоком, колодою, колоною, стіною; на сходах котиться лише вниз.
- КОЛИ `contact(ball | column, broken_block)` → ТО `disappear_b`, котний обʼєкт стає на місце уламків; колода без `can_break_blocks` — `block`.
- КОЛИ `enter(obj, hole)` → ТО `disappear_a`, `set_cell(hole, filled_hole)` (тайл «Block / Log / Ball / Column Pit»).
- КОЛИ `enter(block, deep)` → ТО `disappear_a`, `set_cell(cell, floor)` («Water Block» — міст).
- КОЛИ `enter(ball | column, deep)` → ТО `disappear_a`, `set_cell(cell, shallow)`.
- КОЛИ `enter(log, deep)` → ТО `transform(log, raft)` — плавуча колода з типом лілії.
- КОЛИ `contact(obj, lily)` на глибокій воді → ТО `disappear_b` (лілія тоне під обʼєктом).
- КОЛИ `contact(player, raft | lily)` на глибокій воді (лише вплав, див. видру) → ЯКЩО `cell(next, deep)` → ТО `push`; ЯКЩО `cell(next, shallow)` → ТО `push`, `transform(raft, log)` (пліт виходить на берег колодою); ЯКЩО `occupied(next, lily)` → ТО `push` ланцюгом лілій.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, bush)` і `has(player, rabbit)` → ТО `move(player, dir)`; інакше `block`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, deep)` і `has(player, otter)` → ТО `move`, `set_state(player, swimming)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, deep | hole)` і `has(player, deer)` і `not has(player, otter)` → ТО `custom: «стрибок через 1 клітину»`, якщо клітина приземлення прохідна.
- КОЛИ `contact(player, lily)` → ЯКЩО `state(player, swimming)` і `has(player, otter)` → ТО `push` (видра штовхає лілії й плоти вплав).
- КОЛИ `input(up | down)` → ЯКЩО `cell(next, vine | tree)` і `has(player, squirrel)` → ТО `move`, `set_state(player, climbing)`.
- КОЛИ `contact(player, column)` → ЯКЩО `has(player, bear)` і `free(cell_behind)` → ТО `custom: «колона падає в напрямку поштовху»`: `spawn(column_roller)` у наступній клітині, на місці колони — `spawn(broken_block)`.
- КОЛИ `input(dir)` → ЯКЩО `has(player, owl)` і `not cell(next, solid)` → ТО `move(player, dir)`, `set_state(player, flying)` (крізь воду, стіни, обʼєкти).
- КОЛИ `contact(player, animal)` → ТО `pickup`, `unlock(ability)`, `window(dialogue)`, `custom: «автосейв»`.
- КОЛИ `counter(animals, =, 7)` → ТО `custom: «фінальна сцена з єдинорогом»`, `win`.
- КОЛИ `input(undo)` → ТО `undo(1)` (рестарт екрана й повтор усіх ходів, крім останнього).
- Перемога: зібрати всіх тварин. · Поразки нема (глухий кут — undo або «Restart Level»). · Рахунку нема.

## Керування і ввід
- WASD / стрілки — крок і поштовх; утримання — повтор; R — undo на 1 крок; Enter — взаємодія / далі в діалозі; M або Esc — мапа й меню.
- Тач: свайп у 4 боки, екранні кнопки «Menu/Map» і «Undo», тап — далі в діалозі (вмикається в налаштуваннях).

## Вікна, меню, HUD
- `main-menu` (TitleScreen): Continue · New Game · Settings · Quit; посилання на автора.
- `game-screen`: поточний екран, без HUD; діалоги тварин — рамкою на полі.
- `pause-menu` + `map-window` (M/Esc): мапа відвіданих екранів, позиція героїні, кольори знайдених тварин; кнопки Resume · Restart Level · Settings · Quit to Title.
- `settings-window`: Music Volume, Sfx Volume, Enable touch controls.
- `custom-window` — діалог тварини (рядки на кшталт «Let's go swimming!», «My strength can topple columns.»).
- Фінальна сцена: тварини, єдиноріг, титри (?).
- Переходи: title → game-screen ↔ (M) pause/map ↔ settings; зібрано 7 тварин → фінал.

## Фічі поза полем
- `autosave` (JSON у user://): позиція, екран, напрямок погляду, знайдені тварини, відвідані екрани; Continue продовжує.
- `undo` на 1 крок (з v1.1.0, R / кнопка) + `restart-level` з меню; undo реалізовано як перезавантаження сцени й повтор списку ходів.
- Прогресія здібностями (`ability-gating`): лис показує на мапі, де інші тварини; нові ділянки відкриваються новими ходами.
- Тач-керування, гучність музики й звуків, музика з мотивами тварин, частинки (трава, пил, бризки, падіння в яму).

## Варіації й родичі
- Родичі: `push-slide/adventures-of-lolo` (кімнати-пазли), `thinky/a-monsters-expedition` (колоди котяться й стають плотами), `thinky/stephens-sausage-roll`, `push-slide/rpg-dungeon-puzzle-rooms` (Zelda-кімнати), `thinky/isles-of-sea-and-sky` (відкритий світ штовхальних пазлів).
- Осі варіацій:
  - **як рушає обʼєкт**: на 1 (блок) / котиться вздовж осі (колода) / в усі боки (куля) / тільки ведмедем (колона);
  - **що робить вода**: міст-підлога (блок) / мілководдя (куля, колона) / пліт (колода) / лілія тоне;
  - **гейтинг**: здібності тварин відкривають тип клітини (хащі, вода, дерева, колони, ями, усе — сова).

## Цікавинки для курсу
- Таблиця «обʼєкт × тип клітини → рух / зупинка в / зупинка перед / перетворення» як дані замість if-ів — 🌳.
- Котіння до упору з різними стоп-правилами (в клітині чи перед нею) і лімітом 32 — ☘️.
- Обʼєкт, що тоне, і тип рельєфу, який він лишає (міст, мілководдя, пліт, засипана яма) — 🌳.
- Здібності як прапорці, що змінюють прохідність клітин (`has(player, otter)` → deep прохідна) — ☘️.
- Ведмідь валить колону: спавн котного обʼєкта + уламки на місці — 🌳.
- Undo через «перезапусти екран і повтори ходи» замість стека станів — 🌳 (дешево писати, дорожче виконувати).
- Світ з екранів-кімнат, переходи через клітини-виходи, мапа відвіданих — 🥉.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`, `swipe-gestures`; `push-object` ↔ блоки; `inertia-slide` ↔ котіння колод і куль; `fill-hole` ↔ обʼєкт у ямі; `destructible-blocks` ↔ уламки від кулі; `undo-step`, `restart-level`; `save-autosave`; `map-window`, `main-menu`, `pause-menu`, `settings-window`, `volume-control`; `movement-animation`, `particles`, `sound-effects`, `background-music`.
- **Нема** → пропозиції карток:
  - `+ability-gating`, `+open-world-puzzles`, `+flip-screen-rooms`, `+bridge-cell`, `+water-swim`, `+floating-block` — уже пропоновані.
  - `+axis-roll` «Обʼєкт котиться лише вздовж своєї осі, поперек — крок» · entities/move · ☘️.
  - `+terrain-stops-roller` «Рельєф зупиняє котний обʼєкт у собі чи перед собою» · entities/move · ☘️.
  - `+topple-to-roller` «Повалити колону → котний обʼєкт + уламки» · entities/interact · 🌳.
  - `+undo-by-replay` «Undo як рестарт і повтор ходів без останнього» · game-logic/history · 🌳.
  - `+stairs-vertical-only`, `+leap-over-gap`, `+climb-vertical`, `+companion-hint-map`, `+collect-companions-ending` — дрібні, за змістом назви.

## Пропозиції до словників
- `+effect:jump` — перестрибнути 1 клітину (олень через воду чи яму).
- `+effect:climb` — лізти лозою/деревом лише вертикально.
- `+effect:topple` — повалити колону в напрямку поштовху.
- `+effect:float` — обʼєкт у воді стає плавучим (колода → пліт).
- `+cond:roll_axis` — напрямок поштовху збігається з віссю котіння обʼєкта.
- `+card:axis-roll`, `+card:terrain-stops-roller`, `+card:topple-to-roller`, `+card:undo-by-replay` — див. «Мапа на каталог».
- `+window:dialogue-window` — діалог NPC-тварини рамкою на полі.
- `+feature:ability-gating` — нові ділянки відкриває здібність, а не ключ.

## Джерела
- ⭐ [itch.io: The Legend of Lumina](https://wizbane.itch.io/the-legend-of-lumina) — опис, керування (WASD, R — undo, Enter, M/Esc, свайпи), changelog v1.0–v1.2.5, «~50 areas», коментарі (тварини-здібності, видра — плавання, сова, ведмідь, кролик).
- [HTML-експорт Godot](https://html-classic.itch.zone/html/10877122/web/index.html) — `index.pck`: сцени пішаків (`roll_direction`, `can_break_blocks`, типи), скрипти Pawn / Player / Grid / Animal (розібрав байткод GDScript у скретчпаді), рядки діалогів і меню.
- [Steam](https://store.steampowered.com/app/2638340/The_Legend_of_Lumina/) — реліз 8 липня 2024, безкоштовно, «non-linear progression», «~50 areas».
- [Zeldajam '22](https://itch.io/jam/zeldajam-22/rate/1355825) — джем-версія.
- YouTube: пошук «The Legend of Lumina wizbane gameplay».

## Непевне
- (?) Діалогові рядки в пакеті не привʼязані до тварин; привʼязка здібностей — з коду гравця (кролик — хащі, олень — стрибок, білка — дерева, видра — вода, ведмідь — колони, сова — політ), а «лис показує на мапі» — з рядка «Let me show you on the map» і цілей `fox_target`.
- (?) Розмір екрана в клітинах і точна кількість екранів (у коді ~70 сцен, частина — старі «Old…»).
- (?) Що саме роблять таємні тварини (AnimalSecret) і рівень Secret; як виглядає фінал (сцени End1–4, EndAnimals).
- (?) Чи сова ще штовхає обʼєкти (гравці пишуть, що після сови взаємодія з полем зникає).
