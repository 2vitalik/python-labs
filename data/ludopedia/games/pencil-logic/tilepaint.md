---
title: Tilepaint (タイルペイント, Tairupeinto)
slug: tilepaint
aka: [Tairupeinto, タイルペイント, Crazy Pavement, Pixel]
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
year: 1995
platforms: [paper, web]
links:
  - {kind: official, url: "https://www.nikoli.co.jp/en/puzzles/tilepaint/", best: true, note: "Nikoli: чотири правила, приклад і розвʼязок картинками"}
  - {kind: other, url: "https://www.janko.at/Raetsel/Tairupeinto/index.htm", note: "Janko: правила (варіант із числами на краю), Toshiharu Yamamoto, Nikoli №53 (1995), Crazy Pavement, техніки, 280 пазлів"}
  - {kind: play, url: "https://www.janko.at/Raetsel/Tairupeinto/001.a.htm", note: "грати в браузері (Janko, пазл №1, 10×10)"}
  - {kind: other, url: "https://puzz.link/js/pzpr-samples/tilepaint.js", note: "puzz.link: правила EN/JA, коди помилок brNoShade / bkMixed / asShadeNe, тести вводу підказок"}
  - {kind: other, url: "https://puzz.link/rules.html?tilepaint", note: "puzz.link: сторінка правил (текст рендериться JS)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=tilepaint+puzzle", note: "пошук; розвʼязання"}
stage: v1
coverage: 70
mechanics: [satisfy-constraints, markup-validity, completion-detection, conflict-highlight, cell-click, keyboard-controls, dot-mark, line-sum-clue, undo-redo, level-bank, level-rating, in-game-editor, import-open-formats, level-solver, unique-puzzle-generation, +cell-shade-toggle, +irregular-regions, +all-or-nothing-group, +picture-reveal, +split-clue-cell, +tile-subset-sum]
proposes: ["+cond:count_in", "+card:split-clue-cell", "+card:tile-subset-sum"]
author: opus
date: 2026-11-23
---

# Tilepaint — фарбуй плитки цілком, щоб у кожному прогоні від підказки було рівно n чорних

## Суть
Поле розрізане жирними лініями на «плитки» (області довільної форми). Гравець фарбує плитки: кожна плитка або зафарбована вся, або вся біла. Числа стоять у клітинках з діагоналлю, як у Kakuro: число рахує зафарбовані клітинки праворуч або донизу — до краю поля чи до наступної клітинки-підказки. Незвичне: одиниця рішення — плитка, а перевірка — по клітинках прогону, тож кожне число стає задачею «вибери плитки, чиї шматки в прогоні дають рівно n». Nikoli додає: готовий розвʼязок малює силует предмета.

## Поле і час
- Прямокутна сітка; два види клітинок: клітинки плиток і клітинки-підказки з діагоналлю (одне число праворуч, друге донизу, як блоки Kakuro).
- Плитка — область, обведена жирною лінією; форма довільна, плитка може перетинати кілька прогонів, а прогін — кілька плиток.
- Прогін — клітинки праворуч (донизу) від підказки до краю поля або до наступної клітинки з діагоналлю.
- Варіант Janko (Crazy Pavement): підказок усередині нема, числа стоять за краєм поля й рахують зафарбовані клітинки цілого рядка чи стовпця; розміри 10×10, 12×12, 15×15.
- Шари: межі плиток і підказки (незмінні) · стан клітинки: невідомо / зафарбовано / крапка.
- Час статичний; хід — зміна стану клітинки чи плитки.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Плитка | zone | набір клітинок у жирній межі | фарбується цілком або лишається білою |
| Клітинка плитки | mark | unknown / shaded / dot | клік змінює стан; у розвʼязку — як уся плитка |
| Клітинка-підказка з діагоналлю | static | число праворуч і/або донизу | не фарбується; починає й обриває прогони |
| Прогін | zone | клітинки від підказки до краю чи наступної підказки | зафарбованих рівно стільки, скільки в підказці |
| Підказка за краєм (Janko) | static | число рядка або стовпця | рахує зафарбовані клітинки всього рядка/стовпця |
| Межа плитки | static | жирна лінія | лише показує, які клітинки фарбуються разом |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(left_click, cell)` → ЯКЩО `cell(cell, tile_cell)` → ТО `paint(cell, black)`; повтор → `unmark(cell)` (цифрова версія (?)).
- КОЛИ `input(right_click, cell)` → ТО `mark(cell, dot)` — позначка «біла» (?).
- КОЛИ `input(click, tile)` → ТО `fill(tile)` — аплет Janko фарбує сіру область цілком чорним або білим («färben Sie die grauen Gebiete … schwarz oder weiß») (?).
- КОЛИ `input(click, clue_cell)` → ТО `block` (підказка не фарбується).
- КОЛИ `constraint_broken(tile_mixed)` → ЯКЩО `not same(cells_of_tile, shade)` → ТО конфлікт: плитка зафарбована частково (puzz.link `bkMixed`).
- КОЛИ `constraint_broken(clue)` → ЯКЩО `not sum(run_right(clue), n)` (зафарбована = 1, біла = 0) → ТО конфлікт (`asShadeNe`); так само для `run_down(clue)`.
- КОЛИ `constraint_broken(board_empty)` → ЯКЩО `count(shaded, ==, 0)` → ТО конфлікт (`brNoShade`).
- Варіант Janko: КОЛИ `constraint_broken(edge_clue)` → ЯКЩО `custom: «зафарбованих у рядку/стовпці ≠ числу за краєм»` (`+cond:count_in`) → ТО конфлікт.
- КОЛИ `all_constraints_met` → ТО `win`, `custom: «зафарбоване малює силует предмета»` (Nikoli).
- Внесок плитки в прогін = кількість її клітинок у цьому прогоні; плитка, що перетинає два прогони, входить в обидві суми одночасно.
- Дедукції (Janko): почати з дуже малих чи дуже великих чисел; плитка, чий внесок більший за залишок числа, — біла; плитка, без якої число не набрати, — чорна; допомагають і міркування про парність.
- Перемога: жодна плитка не змішана, усі числа збігаються. Поразки й рахунку нема.

## Керування і ввід
- Папір: заштрихувати плитки, білі позначити крапками.
- puzz.link, режим гри: клік по клітинках (ліва — фарба, права — крапка (?)); кнопки Check, Undo/Redo (?).
- puzz.link, редактор: курсор на клітинку, цифри з клавіатури; одна клітинка набирає два числа (тест: послідовність `q`, `0`, `Shift`, `1`, `Shift` дає підказку «1,0») — `q` ставить клітинку-підказку, `Shift` перемикає половинку (?).
- Janko: аплет — клік по сірій області фарбує її (?); пазли записані з послідовністю ходів розвʼязання.

## Вікна, меню, HUD
- `game-screen`: сітка з жирними межами плиток, клітинки з діагоналлю й двома числами, `conflict-highlight` (змішана плитка, хибне число).
- Кнопки: Check, Undo, Redo, Clear (puzz.link (?)).
- `editor-window` — puzz.link edit: розмір, межі плиток, підказки, експорт URL.
- `puzzle-select` — Janko: 280 пазлів за датою, розміром (10×10 / 12×12 / 15×15) і складністю (leicht, 1–8, schwer).
- `help-window` — правила Nikoli / Janko / puzz.link.
- `end-screen` — розвʼязано (цифрова версія).
- Переходи: puzzle-select → game-screen → (розвʼязано) end-screen → наступний пазл.

## Фічі поза полем
- `puzzle-bank` (Janko 280; Nikoli — у більшості номерів журналу) з сортуванням за складністю, що рахується лише за часом розвʼязання.
- `auto-check` за кнопкою з кодом першого порушення (puzz.link); `undo`/`redo`.
- `level-editor` + `share-code` (puzz.link URL).
- Друк пазлів (Janko) (?).

## Варіації й родичі
- **Crazy Pavement** (Hns Eendebak, 2003; Breinbrekers 2004–2013; WPC 2013, Китай) і **Pixel** (raetsel.ch) — підказки за краєм поля на весь рядок/стовпець.
- **Campixu** (Johannes Kestler; у Conceptis — CAP / Cross-a-Pix) — крім кількості чорних клітинок, дано ще кількість чорних областей у рядку й стовпці.
- Родичі: `kakuro` (клітинка з діагоналлю, прогін до наступної підказки), `nonogram` (картинка, числа рядків/стовпців), `nuri-maze` (Nurimeizu — фарбування областей цілком), `homgard` (група «уся або нічого»), `heyawake` (кімнати як одиниця правила).
- **Осі варіацій**: де підказка (клітинка з діагоналлю всередині / за краєм поля) · що рахує (зафарбовані клітинки / ще й кількість областей — Campixu) · одиниця фарбування (клітинка / уся плитка) · чи має розвʼязок бути картинкою (Nikoli — так).

## Цікавинки для курсу
- Прогін від підказки до краю чи наступної підказки, у двох напрямках з однієї клітинки — ☘️ (той самий код, що в Kakuro).
- Перевірка «плитка або вся, або нічого» + перерахунок зафарбованих у кожному прогоні — ☘️.
- Внесок плитки в прогін і задача «підмножина плиток із сумою внесків = n» для одного прогону — 🌳 (перебір підмножин, малий n).
- Розвʼязувач: 0/1-змінна на плитку, лінійні рівняння по прогонах; поширення обмежень + бектрекінг — 🥇.
- Рендер і ввід клітинки з діагоналлю й двома числами — 🌳.
- Генератор: силует → нарізка на плитки → підказки → перевірка єдиності — 👑.

## Мапа на каталог
- Є: `satisfy-constraints`, `markup-validity`, `completion-detection` ↔ коди bkMixed / asShadeNe / brNoShade; `conflict-highlight`; `cell-click`, `keyboard-controls`, `dot-mark`; `line-sum-clue` ↔ кількість зафарбованих у прогоні; `undo-redo`; `level-bank`, `level-rating` ↔ банк Janko; `in-game-editor`, `import-open-formats` ↔ puzz.link; `level-solver`, `unique-puzzle-generation`.
- Перевикористано: `+cell-shade-toggle`, `+irregular-regions`, `+all-or-nothing-group` (Homgard), `+picture-reveal` (Nonogram).
- **Нема** → пропозиції карток:
  - `+split-clue-cell` «Клітинка-підказка з діагоналлю: два числа, праворуч і донизу» · interface/render · 🌳 — Kakuro, Tilepaint.
  - `+tile-subset-sum` «Число прогону складається з внесків цілих областей» · game-logic/constraints · 🥉 · слот {unit: tile, contribution: cells_in_run}.

## Пропозиції до словників
- `+cond:count_in` — кількість клітинок стану в заданій множині (рядок, стовпець, прогін) порівняно з n (Star Battle, Tilepaint-Janko).
- `+card:split-clue-cell`, `+card:tile-subset-sum` — див. мапу.

## Джерела
- ⭐ [Nikoli: Tilepaint](https://www.nikoli.co.jp/en/puzzles/tilepaint/) — чотири правила (плитки, число в клітинці з діагоналлю, плитка цілком, силует у розвʼязку), приклад і розвʼязок картинками.
- [Janko: Tairupeinto](https://www.janko.at/Raetsel/Tairupeinto/index.htm) — правила варіанта з числами на краю, Toshiharu Yamamoto, Nikoli №53 (1995), Crazy Pavement / Pixel / Campixu, техніки, 280 пазлів.
- [Janko: пазл №1](https://www.janko.at/Raetsel/Tairupeinto/001.a.htm) — 10×10: числа рядків і стовпців, карта областей, розвʼязок і запис ходів.
- [puzz.link tilepaint.js](https://puzz.link/js/pzpr-samples/tilepaint.js) — правила EN/JA, Puzzle Communication Nikoli vol. 53, коди помилок, тести вводу.
- YouTube: [пошук «tilepaint puzzle»](https://www.youtube.com/results?search_query=tilepaint+puzzle).

## Непевне
- (?) Як саме фарбує клік у puzz.link і в аплеті Janko — по клітинці чи цілою плиткою; є лише формулювання правил і код `bkMixed` (отже, частково зафарбувати плитку в puzz.link можна).
- (?) Призначення `q` і `Shift` у редакторі puzz.link — виведено з одного тесту.
- (?) Чи всі пазли Nikoli справді малюють картинку, чи це правило лише для частини випусків.
- (?) Рік 1995 — з Janko; puzz.link і Nikoli називають лише vol. 53.
