---
title: N-Chessmen
slug: n-chessmen
aka: [N Chessmen]
family: pencil-logic
also: [chess-abstract]
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2024
platforms: [web]
links:
  - {kind: itch, url: "https://tsuhre.itch.io/n-chessmen", best: true, note: "сторінка гри: правила, схема HUD (moves, полиця, покриття, червоні X), редактор (~), грати в браузері"}
  - {kind: other, url: "https://html-classic.itch.zone/html/10845303/Thinky_Puzzle_Game%20-%20Copy/script.js", note: "сирці p5.js: патерни шести фігур, покриття з дірами, перевірка розвʼязку, ліміт фігур"}
  - {kind: other, url: "https://html-classic.itch.zone/html/10845303/Thinky_Puzzle_Game%20-%20Copy/assets/puzzles.json", note: "17 рівнів JSON: розмір, дозволені фігури, ліміт, рядок активних клітинок"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Eight_queens_puzzle", note: "натхнення: задача N ферзів"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Mathematical_chess_problem", note: "задачі незалежності й домінування, числа для 8×8"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=n-chessmen+puzzle", note: "пошук"}
stage: v1
coverage: 80
mechanics: [piece-move-patterns, cursor-place, cell-click, hover-highlight, threat-range, conflict-highlight, impassable-cells, satisfy-constraints, completion-detection, markup-validity, remaining-counter, sequential-levels, in-game-editor, level-exchange, splash-screen, end-screen, editor-window, +attack-lines-overlay, +independent-domination, +piece-budget, +allowed-piece-set, +line-blocking-holes]
proposes: ["+cond:attacked", "+card:independent-domination", "+card:piece-budget", "+card:allowed-piece-set", "+card:line-blocking-holes"]
author: opus
date: 2026-11-23
---

# N-Chessmen — розстав шахові фігури так, щоб усі клітинки були під боєм, а жодна фігура — ні

## Суть
Джемова гра Ben Matthews (Thinky Puzzle Game Jam 4, 2024), натхнена задачею N ферзів. На дошці (часом із дірами) треба розставити фігури з полиці так, щоб кожна вільна клітинка була під боєм, а жодна фігура не стояла під боєм іншої. На рівень дозволено лише певні типи фігур і не більше «moves» штук — рівно стільки, скільки в розвʼязку автора. Математично це незалежне домінування з різнотипними фігурами: рядок «N ферзів» додає вимогу покрити все.

## Поле і час
- Прямокутна дошка rows × cols: у рівнях від 1×1 до 6×6 і 5×8; редактор — до 14×14.
- Діри (вимкнені клітинки): не малюються, на них не ставлять, вони обривають лінії слона, тури й ферзя; кінь їх перестрибує.
- Фігури лінії одна одній не перекривають — у розвʼязку це неважливо: фігура на чужій лінії вже під боєм.
- Дальність ліній — до 7 клітинок (зсуви −7…7 у сирцях), помітно лише на дошках, ширших за 8.
- Час статичний; хід — поставити, замінити чи зняти фігуру.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Пішак ♟ | piece | 2 клітинки | бʼє по діагоналі вгору: (x±1, y−1) |
| Кінь ♞ | piece | 8 стрибків | (±1, ±2), (±2, ±1); діри не заважають |
| Слон ♝ | piece | діагоналі ≤ 7 | лінія обривається на дірі |
| Тура ♜ | piece | рядок і стовпець ≤ 7 | лінія обривається на дірі |
| Ферзь ♛ | piece | 8 напрямків ≤ 7 | лінія обривається на дірі |
| Король ♚ | piece | 8 сусідів | — |
| Клітинка | mark | активна; covered | зелена, коли під боєм або зайнята |
| Діра | static | — | не існує для гри; блокує лінії |
| Полиця фігур | supply | 6 типів, маска дозволених | недозволені — чорні й не обираються мишею |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(left_click, cell)` → ЯКЩО `cell(cell, active)` і `count(piece, <, limit)` → ТО `place(player, selected_piece)`; фігура, що там стояла, знімається.
- КОЛИ `input(left_click, cell)` → ЯКЩО `count(piece, ==, limit)` → ТО `block`, `custom: «напис moves блимає червоним»` — навіть заміну не дозволено.
- КОЛИ `input(right_click, cell)` → ТО `disappear(piece)`.
- КОЛИ `input(click, shelf_slot)` → ЯКЩО `custom: «тип дозволений на рівні»` → ТО `choose(piece_type)`.
- КОЛИ `input(key 1–6)` → ТО `choose(piece_type)` — без перевірки дозволу (у сирцях) (?).
- Після кожної зміни покриття перераховується: клітинка covered, якщо `custom: «вона в патерні фігури й усі проміжні клітинки лінії — не діри»` (`+cond:attacked`).
- КОЛИ `constraint_broken(attacked_piece)` → ЯКЩО `custom: «фігура стоїть на covered-клітинці»` → ТО `custom: «червоний X на фігурі»`.
- КОЛИ `all_constraints_met` — ЯКЩО `cover_all(active_cell)` (кожна активна клітинка зайнята або під боєм) і жодна фігура не під боєм → ТО `win`, анімація (зелене коло, смуга), `next_level`.
- КОЛИ `level_end` останнього рівня → ТО `window(end-screen)` «You Win!».
- Ліміт: «moves» = ліміт − поставлені; ліміт рівня — кількість фігур у розстановці автора, яку редактор записав у JSON.
- Перемога: розвʼязано всі рівні. Поразки нема; рестарту теж — лише знімати фігури ПКМ (автор у коментарях).

## Керування і ввід
- Лише миша: ЛКМ — поставити/замінити вибрану фігуру на клітинці під курсором, ПКМ — зняти.
- Клік по полиці — вибрати тип; клавіші 1–6 — пішак … король.
- Наведення показує напівпрозору фігуру й клітинки, які вона покриє.
- `` ` `` / `~` — перемкнути редактор; у редакторі середня кнопка вмикає/вимикає клітинку (діра).

## Вікна, меню, HUD
- `splash-screen`: «N-Chessmen», миготливе «click to start».
- `game-screen`: назва рівня, `remaining-counter` «moves: k» (червоніє при спробі понад ліміт), дошка з `threat-range` (зелені covered-клітинки), `conflict-highlight` (червоні X), превʼю під курсором, полиця `element-picker` з шести фігур.
- `editor-window` (поверх game-screen): повзунки Rows / Cols (0–14), поле назви, textarea JSON, кнопки «get puzzle data» / «load puzzle».
- `end-screen`: зелене тло, «You Win!».
- Переходи: splash → (клік) рівень 1 → (розвʼязано, ~80 кадрів анімації) наступний → … → end-screen.

## Фічі поза полем
- `levels-sequential`: опис каже 16 рівнів, у `puzzles.json` — 17 записів (Tutorial 1–3, Horseback, Monarchy, Crooks, Roads, Crossroads, Outpost, Diagonals, Clergy, Cavalerie 1–2, Castling, Gaps, Occlusion, Throne Room).
- `level-editor` («somewhat buggy»): нове поле повзунками, діри, експорт/імпорт JSON (`export-import`); ліміт і дозволені фігури редактор бере з поточної розстановки.
- Нема undo, рестарту, вибору рівня, збережень.

## Варіації й родичі
- `n-queens-knights-tour` — N ферзів: лише незалежність, без вимоги покрити все.
- Задачі незалежності й домінування (Wikipedia): на 8×8 найбільше 8 незалежних ферзів, 8 тур, 14 слонів, 16 королів, 32 коні; щоб домінувати, треба щонайменше 5 ферзів, 8 тур, 8 слонів, 9 королів, 12 коней.
- `light-up` (Akari): лампи світять рядком і стовпцем до стіни, не бачать одна одну, усе має бути освітлене — рівні лише з турами й дірами (Crossroads) мають ту саму структуру, тільки без чисел на стінах.
- `chess-abstract/chess` — ті самі патерни ходів.
- **Осі варіацій**: набір фігур (один тип / кілька / маска на рівень) · вимога (незалежність / домінування / обидві) · ліміт кількості (нема / рівно як у розвʼязку) · перешкоди (нема / діри обривають лінії) · чи фігури перекривають лінії одна одній.

## Цікавинки для курсу
- Патерни фігур як списки зсувів і перевірка проміжних клітинок для ліній — ☘️ (`piece-move-patterns`).
- Карта покриття, що перераховується після кожної дії, і превʼю покриття під курсором — 🌳.
- Перевірка розвʼязку: усі активні клітинки зайняті або під боєм, жодна фігура не під боєм — ☘️.
- «Дизайн через розвʼязок»: редактор сам виводить ліміт і дозволені типи з розстановки автора — 🌳.
- Розвʼязувач: незалежна домінуюча множина з обмеженням розміру й типів — бектрекінг із відсіканням — 🥇.
- Генератор рівнів з єдиним розвʼязком під задану маску фігур — 👑.

## Мапа на каталог
- Є: `piece-move-patterns` ↔ шість фігур; `cursor-place` ↔ поставити на клітинку; `cell-click`, `hover-highlight`; `threat-range` ↔ зелені covered; `conflict-highlight` ↔ червоні X; `impassable-cells` ↔ діри; `satisfy-constraints`, `completion-detection`, `markup-validity`; `remaining-counter` ↔ moves; `sequential-levels`; `in-game-editor`, `level-exchange` ↔ JSON; `splash-screen`, `end-screen`, `editor-window`.
- Перевикористано: `+attack-lines-overlay` (N-queens).
- **Нема** → пропозиції карток:
  - `+independent-domination` «Покрити всі клітинки фігурами, що не бʼють одна одну» · game-logic/constraints · 🥉.
  - `+piece-budget` «Не більше N фігур на рівень, лічильник лишку» · entities/legality · ☘️ — на відміну від `move-limit`, нуль не провал, а заборона ставити.
  - `+allowed-piece-set` «Маска дозволених типів на рівень» · levels/format · ☘️.
  - `+line-blocking-holes` «Діри поля обривають лінійні атаки, стрибки — ні» · entities/legality · 🌳.

## Пропозиції до словників
- `+cond:attacked` — клітинка під боєм фігури (уже пропонували в chess і 5D Chess — підтверджую).
- `+card:independent-domination`, `+card:piece-budget`, `+card:allowed-piece-set`, `+card:line-blocking-holes` — див. мапу.

## Джерела
- ⭐ [itch.io: N-Chessmen](https://tsuhre.itch.io/n-chessmen) — правила, схема HUD (A moves, B превʼю, C зелені, D полиця), колізії червоними X, редактор, 16 рівнів, джем, коментар автора про відсутній рестарт.
- [Сирці script.js](https://html-classic.itch.zone/html/10845303/Thinky_Puzzle_Game%20-%20Copy/script.js) — патерни, обрив ліній на дірах, умова розвʼязку, ліміт, клавіші, екрани старту й перемоги.
- [puzzles.json](https://html-classic.itch.zone/html/10845303/Thinky_Puzzle_Game%20-%20Copy/assets/puzzles.json) — 17 рівнів: розміри, маски фігур, ліміти, діри.
- [Wikipedia: Eight queens puzzle](https://en.wikipedia.org/wiki/Eight_queens_puzzle) — натхнення.
- [Wikipedia: Mathematical chess problem](https://en.wikipedia.org/wiki/Mathematical_chess_problem) — розділи Independence і Domination, числа для 8×8.

## Непевне
- (?) Клавіші 1–6 обирають і недозволену фігуру — так у сирцях; чи це помічали гравці й чи виправлено — не знаю.
- (?) 16 рівнів в описі проти 17 у JSON — можливо, один навчальний не рахували.
- (?) Термін «незалежне домінування» — мій, у джерелах гри його нема; Wikipedia розглядає незалежність і домінування окремо.
- (?) Гру не запускав: поведінка — з опису й сирців.
