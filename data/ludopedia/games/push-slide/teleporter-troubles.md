---
title: Teleporter Troubles
slug: teleporter-troubles
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2026
platforms: [web]
links:
  - {kind: itch, url: "https://tetramouse.itch.io/teleporter-troubles", best: true, note: "грати в браузері; 22 рівні, Z — undo, R — рестарт, Esc — вибір рівня; у коментарях — «куди перенесе, залежить від напрямку входу»"}
  - {kind: play, url: "https://html-classic.itch.zone/html/16858583/index.html?v=1782320205", note: "сама гра без обгортки itch; у коді сторінки — повний текст PuzzleScript: правила, легенда, усі рівні"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Teleporter+Troubles+puzzlescript", note: "пошук; геймплей"}
stage: v1
coverage: 80
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, all-on-targets, teleport, undo-unlimited, restart-level, level-select, sequential-levels, level-from-txt, sound-effects, +teleport-jump, +teleport-charges, +teleport-carry-merge, +pushable-teleporter, +elevated-walk, +secret-collectibles]
proposes: ["+cond:stationary", "+effect:jump", "+card:teleport-jump", "+card:teleport-charges", "+card:teleport-carry-merge", "+card:pushable-teleporter", "+card:elevated-walk", "+feature:secrets"]
author: opus
date: 2026-11-23
---

# Teleporter Troubles — Sokoban з телепортами-стрибками: число на телепорті каже, на скільки клітин перенесе

## Суть
PuzzleScript-сокобан (автор tetramouse): треба накрити ящиками всі цілі. Телепорт тут не має пари — він **перекидає** гравця чи ящик на N клітин уперед у напрямку входу, крізь стіни (N = 1…4). Три кольори — три закони: синій вічний, помаранчевий з кожним стрибком слабшає й зникає, зелений «їде» разом з тим, хто ним скористався, і додає свою силу телепорту на місці приземлення. Гравець крізь телепорт стрибає, а ящик його спершу штовхає; секретна глава «Висота» додає прихований трюк — стати на ящик і ходити по стінах.

## Поле і час
- Квадратна сітка з цегляною рамкою; рівні від 6×7 до 28×3 клітин (з коду рівнів). Часто — кілька окремих «кімнат» на одному екрані, повʼязаних лише телепортами.
- Шари: підлога · ціль · телепорт · ящик · стіна · секрет · гравець. Усі на різних шарах рушія, тож обʼєкт може стояти на клітині телепорта, а гравець — на ящику чи стіні; заборони роблять правила, а не рушій.
- Хід = натискання; без вводу нічого не рухається (`time: turn`). Анімацій і таймера нема.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гравець | player | стан `on_walls` | рух 4 напрямки; штовхає ящики; телепорт не штовхає, а стрибає крізь нього |
| Ящик | object | — | штовхається ланцюгом; штовхає телепорти; крізь нерухомий телепорт стрибає |
| Ціль | zone | — | на кожній має стояти ящик |
| Стіна | static | — | непрохідна; телепорт перекидає крізь неї |
| Синій телепорт | object | N = 1…4 | перекидає на N клітин за собою; не змінюється; ящик його штовхає |
| Помаранчевий телепорт | object | N = 1…4 | як синій, але після стрибка N зменшується на 1; при N = 1 зникає |
| Зелений телепорт | object | N = 1…4 | після стрибка зникає й зʼявляється в клітині приземлення; там додається до наявного телепорта |
| Секрет (×4) | pickup | номер 1–4 | захований у стіні; підібрати можна лише в стані `on_walls` |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next_cell, wall)` і `not state(player, on_walls)` → ТО `block`.
- КОЛИ `contact(player, crate)` → ЯКЩО `custom: «увесь ланцюг попереду може зсунутись»` → ТО `push`. Ящик штовхає ящик і телепорт; телепорт штовхає телепорт і ящик. Ланцюг, що вперся в стіну чи нерухомий ящик, стоїть увесь (`block`).
- КОЛИ `contact(player, teleporter)` → ЯКЩО `free(landing)` і `custom: «у проміжних клітинах нема ящика, що рухається цього ходу»` → ТО `teleport(player, «N клітин за телепортом у напрямку руху»)`, `sound(teleport)`. Проміжні клітини можуть бути стінами.
- КОЛИ `contact(crate, teleporter)` → ЯКЩО `free(cell_behind_teleporter)` → ТО `push(teleporter)`; інакше (телепорт уперся) → ящик стрибає за тим самим правилом, що й гравець.
- КОЛИ `contact(player|crate, teleporter)` → ЯКЩО `not free(landing)` (стіна, нерухомий ящик або край поля) → ТО `sound(blocked)`, `custom: «обʼєкт просто стає на клітину телепорта»`.
- КОЛИ `custom: «стрибок крізь помаранчевий N»` → ТО `set_value(teleporter, N−1)`; ЯКЩО N = 1 → ТО `disappear(teleporter)`.
- КОЛИ `custom: «стрибок крізь зелений N»` → ТО `disappear(teleporter)`; ЯКЩО `not occupied(landing, teleporter)` → ТО `spawn_at(green_teleporter[N], landing)`; інакше `set_value(teleporter_at_landing, ((M+N−1) mod 4)+1)` — колір того телепорта лишається.
- КОЛИ `turn_end` → ЯКЩО `occupied(player_cell, crate)` або `occupied(player_cell, wall)` → ТО `set_state(player, on_walls)`; інакше `clear_state(player, on_walls)`.
- КОЛИ `input(dir)` → ЯКЩО `state(player, on_walls)` → ТО `move(player, dir)` крізь стіни й ящики, без `push`; зійшов на підлогу — стан знімається.
- Стати на ящик можна одним способом (з коду рівня «???»): гравець штовхає ящик, що стоїть на телепорті A, у заблокований телепорт B — обидва стрибки закінчуються в одній клітині.
- КОЛИ `enter(player, secret)` → ТО `disappear(secret)`, `sound(secret)`, `message(«Found Secret Nr. k!»)`.
- КОЛИ `all_on(target, crate)` → ТО `win`, `next_level`.
- КОЛИ `input(undo)` → ТО `undo(1)`; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: кожна ціль накрита ящиком. · Поразки нема — глухий кут знімає undo. · Рахунку нема.

## Керування і ввід
- Стрілки / WASD — крок (стандарт PuzzleScript); Z — undo без ліміту; R — рестарт; Esc — вибір рівня.
- Дії «використати» нема: телепорт спрацьовує від входу в його клітину.

## Вікна, меню, HUD
- `splash-screen` — титул PuzzleScript: назва й автор (?).
- `custom-window` повідомлення між рівнями: «Press Esc to go to the level select», «Chapter 1: Blue» / «Chapter 2: Orange» / «Chapter 3: Green», «Found Secret Nr. k!», «Thanks for playing!».
- `level-select` (Esc): розділи 1.1–1.7, 2.1–2.7, 3.1–3.7 і «???».
- `game-screen`: лише поле, HUD нема.
- Переходи: splash → повідомлення → 1.1 → … (глава — повідомлення з назвою) → «???» → «Thanks for playing!»; Esc з будь-якого рівня → level-select.

## Фічі поза полем
- `levels-sequential` + `level-select`: 3 глави × 7 рівнів + секретний «???» (розділ «Elevation»).
- `undo` без ліміту, `restart-level`.
- 4 секрети в стінах (рівні 1.5, 2.7, 3.5, «???») — `collectibles` з повідомленням.
- Збереження прогресу — стандарт PuzzleScript у браузері (?).

## Варіації й родичі
- Родичі: `portalbox` (парні портали на стінах і гранях ящиків), `sokoban`, `escape-tom7`; телепорти з Chip's Challenge (`chips-challenge`) — інша вісь (пара/ланцюг, а не стрибок).
- Осі варіацій:
  - **куди переносить**: у пару (Chip's Challenge, PortalBox) / на N клітин уперед у напрямку входу (Teleporter Troubles);
  - **ресурс телепорта**: вічний (синій) / тане від використань (помаранчевий) / переїжджає з користувачем (зелений);
  - **хто користується**: лише гравець / гравець і ящик (тут — ящик лише коли телепорт уперся);
  - **висота**: усі на підлозі / гравець на ящику ходить по стінах (секретний шар).

## Цікавинки для курсу
- Стрибок на N з перевіркою проміжних і цільової клітини та «заблоковано → стати на телепорт» — 🌳.
- Порядок ланцюга: ящик спершу штовхає телепорт, а крізь заблокований стрибає — 🥉 (штовхання різнотипного ланцюга з відкатом).
- Помаранчевий телепорт з лічильником використань — ☘️.
- Зелений телепорт, що переїжджає з користувачем і додається до телепорта на місці за модулем 4 — 🌳.
- Висота: гравець на ящику ходить по стінах; два стрибки одного ходу в ту саму клітину — 🥉.
- Розвʼязувач BFS по станах (гравець, ящики, телепорти з числами й кольорами) — 🥇.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ ящики й телепорти в ланцюгу; `impassable-cells` ↔ цегла; `all-on-targets` ↔ цілі; `teleport` ↔ стрибок крізь телепорт; `undo-unlimited` + `restart-level`; `level-select` + `sequential-levels` ↔ глави й Esc; `level-from-txt` ↔ рівні як ASCII у PuzzleScript; `sound-effects` ↔ звуки стрибка, блоку, секрету.
- **Нема** → пропозиції карток:
  - `+teleport-jump` «Телепорт перекидає на N клітин у напрямку входу» · entities/interact · 🌳 · слот {n: 1..4, through_walls: bool}.
  - `+teleport-charges` «Телепорт слабшає з кожним використанням» · entities/interact · ☘️ · слот {n}.
  - `+teleport-carry-merge` «Телепорт переїжджає з користувачем і додається до іншого» · entities/interact · 🌳.
  - `+pushable-teleporter` «Телепорт штовхається, крізь заблокований проходять» · entities/legality · 🥉.
  - `+elevated-walk` «На ящику — ходити по стінах» · entities/legality · 🥉.
  - `+secret-collectibles` «Секрети в стінах з повідомленням» · levels/progression · ☘️.

## Пропозиції до словників
- `+cond:stationary` — обʼєкт не рухався цього ходу (телепорт працює лише нерухомий; ящик штовхає рухомий).
- `+effect:jump` — перестрибнути на N клітин у напрямку руху, ігноруючи проміжні (відрізняється від `teleport` у пару).
- `+card:teleport-jump` · `+card:teleport-charges` · `+card:teleport-carry-merge` · `+card:pushable-teleporter` · `+card:elevated-walk` — див. «Мапа на каталог».
- `+feature:secrets` — приховані колекційні предмети з повідомленням «знайдено k із n».

## Джерела
- ⭐ [itch.io: Teleporter Troubles](https://tetramouse.itch.io/teleporter-troubles) — гра в браузері, «Features 22 levels», Z/R/Esc, теги PuzzleScript і Sokoban; коментарі березня 2026 («Where you teleport is dependent on which direction you entered from»).
- [Збірка гри на itch.zone](https://html-classic.itch.zone/html/16858583/index.html?v=1782320205) — повний текст PuzzleScript: обʼєкти, легенда, правила кожного кольору, умова перемоги `all Target on Crate`, усі 22 рівні, секрети; експорт зроблено PuzzleScript Next.
- YouTube: пошук «Teleporter Troubles puzzlescript».

## Непевне
- (?) Правила записано з читання коду PuzzleScript, а не з гри; найтонше місце — коли ящик стрибає, а коли штовхає телепорт, і як саме стати на ящик (висновок з рівня «???»).
- (?) Чи «???» і секрети відкриті у вікні вибору рівня одразу, чи після проходження глав.
- (?) Титульний екран і збереження прогресу — стандартна поведінка PuzzleScript Next, окремо не перевірено.
- (?) Сторінка itch пише «Made with PuzzleScript», а збірка — PuzzleScript Next (з ним вибір рівня `level_select`).
