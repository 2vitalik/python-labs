---
title: Dungeons & Diagrams
slug: dungeons-and-diagrams
aka: [Advanced Dungeons & Diagrams, Dungeons and Diagrams]
family: pencil-logic
also: []
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2022
platforms: [PC, paper]
links:
  - {kind: other, url: "https://trashworldnews.com/files/advanced_dungeons_and_diagrams.pdf", best: true, note: "паперова версія Зака Барта: 8 правил, розвʼязаний приклад 6×6 і 9 підземель 8×8"}
  - {kind: steam, url: "https://store.steampowered.com/app/1511780/", note: "Last Call BBS (Zachtronics, 03.08.2022) — збірка з 8 ігор, серед них Dungeons & Diagrams"}
  - {kind: official, url: "https://www.zachtronics.com/last-call-bbs/", note: "сторінка збірки: «tile-based logic puzzles… steal all the treasure»"}
  - {kind: other, url: "https://tangled.org/euphory.gay/dnd-ce", note: "порт на TI-84 Plus CE: 4 правила стисло, керування, «gem» не перевіряється"}
  - {kind: play, url: "https://www.lexaloffle.com/bbs/?pid=116022", note: "PICO-8 демейк choo-t (2022): грати в браузері, генератор, gem-позначки"}
  - {kind: other, url: "https://github.com/MischaU8/dungeons_diagrams", note: "розвʼязувач на Nim; набір підземель з номерами до 64"}
  - {kind: other, url: "https://github.com/halfburnttoast/Dungeon-Cross", note: "клон на Python + Pygame: ЛКМ — стіна, ПКМ — позначка, undo/redo"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Dungeons+and+Diagrams+Last+Call+BBS", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [satisfy-constraints, markup-validity, completion-detection, connectivity-check, line-sum-clue, cell-click, dot-mark, conflict-highlight, sequential-levels, level-select, game-screen, +cell-coloring, +no-2x2-check, +dead-end-clue, +treasure-room-check, +room-single-entrance, +diagonal-not-adjacent]
proposes: ["+cond:dead_end", "+cond:room_3x3_single_exit", "+card:dead-end-clue", "+card:treasure-room-check"]
author: opus
date: 2026-11-23
---

# Dungeons & Diagrams — заштрихуй стіни за лічильниками рядів і стовпців: монстри стоять у тупиках, скарб — у кімнаті 3×3

## Суть
Логічний пазл Зака Барта: на сітці 8×8 гравець ставить стіни так, щоб вийшла мапа підземелля. Числа над стовпцями й ліворуч від рядів кажуть, скільки в них стін; на полі вже стоять монстри й скрині. Решта — правила архітектури: коридори завширшки в одну клітину, кожен тупик має монстра й кожен монстр стоїть у тупику, скриня лежить у кімнаті 3×3 з єдиним входом, усе відкрите — один звʼязний шматок.

Вийшов як мінігра в Last Call BBS (2022), останній грі Zachtronics; раніше — паперовий лист «Advanced Dungeons & Diagrams» з девʼятьма підземеллями. Жанрово — нонограм-лічильники поверх Nurikabe-подібних правил звʼязності.

## Поле і час
- Квадратна сітка 8×8 (у паперовому прикладі — 6×6); над стовпцями й ліворуч від рядів — числа стін.
- Клітина: стіна (заштрихована) або відкрита; відкрита — коридор або частина скарбниці.
- Сусідство лише по сторонах: «Diagonally adjacent squares are never considered to be adjacent».
- Статичний пазл без часу й без випадковості.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Стіна | mark | — | ставить гравець; рахується в лічильнику ряду й стовпця |
| Відкрита клітина | terrain | коридор / скарбниця | усе, що не стіна |
| Позначка «не стіна» (gem / крапка) | mark | — | допоміжна; при перевірці не враховується |
| Лічильник ряду / стовпця | static | n | рівно n стін у лінії |
| Монстр | static | — | стоїть на відкритій клітині; клітина обовʼязково тупик |
| Скриня зі скарбом | static | — | відкрита клітина всередині скарбниці 3×3, будь-де в ній |
| Скарбниця | zone | 3×3, один вхід, одна скриня | відкритий квадрат; єдине місце, де можна 2×2 відкритих |
| Тупик | zone | 1 відкритий сусід | має містити монстра |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click, c)` → ЯКЩО `not occupied(c, monster|chest)` → ТО `mark(c, wall)`; повторний клік — `unmark(c)`.
- КОЛИ `input(alt_click, c)` → ТО `mark(c, gem)` — нагадування «тут не стіна» (у порті TI-84 «not checked for level completion»).
- Обмеження: `count(wall_in_row, ==, n)` і `count(wall_in_col, ==, n)` для кожного ряду й стовпця.
- Обмеження: ЯКЩО `adjacent_count(c, open, ==, 1)` (тупик) → `occupied(c, monster)`; і навпаки — кожен монстр стоїть у тупику.
- Обмеження: `custom: «кожна скриня — у відкритому квадраті 3×3 з єдиним входом і єдиною скринею; скриня в будь-якій його клітині»`.
- Обмеження: `no_2x2(open)` поза скарбницями — коридори завширшки в одну клітину.
- Обмеження: `connected(open)` — усі відкриті клітини — один шматок.
- Обмеження: `custom: «відкрита клітина — або коридор, або частина скарбниці»`; діагональ — не сусідство.
- КОЛИ `all_constraints_met` → ТО `win`, `next_level` (?).
- КОЛИ `constraint_broken(c)` → ТО `custom: «підсвітка порушеного лічильника чи клітини»` (?).
- Перемога: усі стіни на місці й усі правила виконано. · Поразки нема. · Рахунку нема.

## Керування і ввід
- Мишею: клік — поставити або зняти стіну; другий тип кліку — позначка «не стіна» (gem у демейку й порті, крапка в клонах) (?) для оригіналу.
- Клони додають undo / redo (Ctrl+Z / Ctrl+Y) і рестарт (R); чи є undo в Last Call BBS — (?).
- На папері: заштрихувати клітини олівцем.

## Вікна, меню, HUD
- Last Call BBS — вигаданий ретро-компʼютер Z5 Powerlance, що «дзвонить» на BBS; D&D — одна з програм-ігор у його меню.
- `level-select` (?) — список підземель з назвами (Brightleaf Iron Mine, The Secret Tunnels, … The True Maze of the Minotaur); нумерація у фанатському наборі сягає 64.
- `game-screen`: сітка 8×8, лічильники ліворуч і згори, монстри й скрині на полі, назва підземелля (?).
- `end-screen` / позначка «розвʼязано» (?).
- Паперова версія: лист з правилами, прикладом «до/після» й девʼятьма названими підземеллями (Tenaxxus's Gullet, The Maze of the Minotaur, The Lair of the Elemental King…).

## Фічі поза полем
- Набір рукотворних пазлів з назвами; генератора в оригіналі не бачив (?) — генератори є у фанатів (PICO-8 демейк, `saolsen/dandd`).
- Фанатські порти: PICO-8 (choo-t), TI-84 Plus CE (пакети рівнів, «boss button»), Pygame-клон Dungeon-Cross (undo/redo), розвʼязувачі на Nim і C.
- Решта Last Call BBS — сім інших ігор (Sawayama Solitaire, Kabufuda Solitaire, HACK*MATCH, ChipWizard™ Professional, X'BPGH, STEED FORCE, 20th Century Food Court).

## Варіації й родичі
- Родичі в сімʼї: [Nurikabe](nurikabe.md) — стіни/вода без 2×2 і звʼязність; [Tents](tents.md) — лічильники рядів і стовпців; [Nonogram](nonogram.md) — числа на краях; [Light Up](light-up.md) — заштриховані клітини як обмеження; [Yajilin](yajilin.md) — шрафування плюс шлях.
- Інші ігри Zachtronics у корпусі — [TIS-100](../program-robots/tis-100.md), [EXAPUNKS](../program-robots/exapunks.md).
- **Осі варіацій**: що дають числа на краях — кількість стін (D&D) / довжини блоків (нонограм) / кількість наметів (Tents); «особливі» клітини — монстр = тупик, скриня = кімната; винятки з «без 2×2» — дозволена кімната фіксованого розміру; звʼязність — обовʼязкова / ні.

## Цікавинки для курсу
- Перевірка лічильників рядів і стовпців — ☘️.
- Тупики: кількість відкритих сусідів = 1 ⇔ монстр — ☘️.
- Звʼязність відкритих (BFS) і заборона 2×2 поза кімнатами — 🌳.
- Розпізнати скарбницю: знайти квадрат 3×3 навколо скрині, перевірити, що він увесь відкритий, має рівно один вихід назовні й одну скриню — 🥉.
- Генератор пазлів з єдиним розвʼязком (будувати лабіринт-дерево з кімнатами, ставити монстрів у тупики, лишати лише лічильники) — 🥇.
- Розвʼязувач (SAT / backtracking з відсіканням по лічильниках) — 🥈.

## Мапа на каталог
- Є: `satisfy-constraints`, `markup-validity`, `completion-detection`; `connectivity-check` ↔ один шматок; `line-sum-clue` ↔ лічильники стін; `cell-click` ↔ стіна; `dot-mark` ↔ gem; `conflict-highlight` (?); `sequential-levels` + `level-select` ↔ названі підземелля (?); `game-screen`.
- Повтори з корпусу: `+cell-coloring` (штрихування), `+no-2x2-check`.
- **Нема** → пропозиції карток:
  - `+dead-end-clue` «Символ стоїть рівно в тупиках: клітина з одним відкритим сусідом» · game-logic/constraints · ☘️.
  - `+treasure-room-check` «Кімната фіксованого розміру навколо символу з одним входом» · game-logic/constraints · 🥉.
  - `+room-single-entrance` — у кімнати рівно один вихід; `+diagonal-not-adjacent` — явне правило «діагональ не сусідство».

## Пропозиції до словників
- `+cond:dead_end(cell)` — відкрита клітина з рівно одним відкритим сусідом (зручніше за `adjacent_count(c, open, ==, 1)` у тексті правил).
- `+cond:room_3x3_single_exit(cell)` — клітина в повністю відкритому квадраті 3×3 з одним входом.
- `+card:dead-end-clue`, `+card:treasure-room-check`.

## Джерела
- ⭐ [Advanced Dungeons & Diagrams (PDF)](https://trashworldnews.com/files/advanced_dungeons_and_diagrams.pdf) — 8 правил дослівно, розвʼязаний приклад 6×6, 9 підземель 8×8 з назвами; лист — растрове зображення (вилучено pypdf).
- [Steam: Last Call BBS](https://store.steampowered.com/app/1511780/) — дата 03.08.2022, список восьми ігор, рекламний рядок D&D.
- [Zachtronics: Last Call BBS](https://www.zachtronics.com/last-call-bbs/) — той самий рядок, без правил.
- [dnd-ce (TI-84)](https://tangled.org/euphory.gay/dnd-ce) — правила в чотирьох пунктах («A cell contains a monster if and only if it is a dead end…»), 8×8, gem не перевіряється.
- [PICO-8 демейк](https://www.lexaloffle.com/bbs/?pid=116022) — «all non-wall cells are connected», «chests… don't have to be in the middle», кнопки стіна / gem.
- [MischaU8/dungeons_diagrams](https://github.com/MischaU8/dungeons_diagrams) — розвʼязувач; список файлів підземель (01…08, 49…64, p01…p09).
- [Dungeon-Cross](https://github.com/halfburnttoast/Dungeon-Cross) — клон: ЛКМ / ПКМ, undo/redo, R.

## Непевне
- (?) Інтерфейс оригіналу в Last Call BBS (список підземель, позначки, підсвітка помилок, undo) — описано з клонів і номерів файлів, гри не відкривав.
- (?) Кількість підземель у грі: номери фанатського набору сягають 64, повного списку не бачив.
- (?) Монстр із короною в «The Lair of the Elemental King» на папері — схоже, лише малюнок боса без окремого правила.
- (?) Рік: Last Call BBS — 2022; паперовий лист, судячи з метаданих PDF, — лютий 2019.
