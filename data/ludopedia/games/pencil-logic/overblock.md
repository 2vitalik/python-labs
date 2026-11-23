---
title: Overblock
slug: overblock
aka: []
family: pencil-logic
also: [thinky]
klass: puzzle
axes:
  field: layers
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2025
platforms: [print]
links:
  - {kind: itch, url: "https://xxuurruuii.itch.io/overblock", best: true, note: "«a small puzzle set featuring packing puzzles»; безкоштовно overblock.pdf (17 с.) і overblock solution.pdf (31 с.) з правилами червоним"}
  - {kind: other, url: "https://xxuurruuii.itch.io", note: "сторінка автора xxuurruuii: інші набори без інструкцій (Draw a Loop!, Lyth) і веб-пазли"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Overblock+xxuurruuii", note: "пошук"}
stage: v1
coverage: 55
mechanics: [polyomino-placement, piece-rotate-flip, satisfy-constraints, completion-detection, sequential-levels, level-solver, +polycube-packing, +cross-puzzle-overflow, +hidden-bonus-puzzle, +post-game-reveal, +rule-discovery, +reveal-solution, +print-version]
proposes: ["+card:polycube-packing", "+card:cross-puzzle-overflow", "+card:hidden-bonus-puzzle", "+cond:overflow_target_free", "+effect:overflow", "+role:layer"]
author: opus
date: 2026-11-23
---

# Overblock — заповни порожнини обʼємними блоками, які стирчать у наступний пазл

## Суть
Маленький PDF-набір пакувальних пазлів від xxuurruuii (playtest — SoMall_dumpling, Luna5akura). На кожній сторінці — квадратна дошка з заштрихованими твердими клітинами й білою порожниною, поруч — блоки-полікуби в ізометрії; треба заповнити порожні клітини даними блоками. Правил у пазл-PDF нема: їх по одному відкривають червоні примітки в PDF розвʼязків — блоки можна віддзеркалювати, вони обʼємні й можуть «переливатися» в наступні пазли, перевертатися в 3D. Фінал: пазл 21 «can not be solved», після сторінки «Thank you for playing!» захований пазл 0, і вся книжка виявляється одним стосом шарів.

## Поле і час
- Пазл = квадратна дошка 5×5 (видно на пазлі 1; інші дошки того ж розміру на око); заштриховані клітини тверді, білі — порожнина.
- Пазли нумеровані 0–21 і в розвʼязку складаються в стос за номером («Puzzles are sorted by its id.»): пазл N+1 — шар над пазлом N.
- Кубик, що стирчить із пазла N, займає ту саму клітину в пазлі N+1 (центр пазла 0 → права клітина порожнини пазла 1).
- Час не йде; паперова гра.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Дошка-пазл | zone | 5×5, номер 0–21 | шар стосу; має свої блоки |
| Тверда клітина (штрихування) | static | — | займати не можна |
| Порожня клітина | terrain | — | має бути заповнена кубиком |
| Блок | piece | полікуб з 2–5 кубиків (?), ізометричний малюнок | кладеться на свою дошку; віддзеркалення й перевертання в 3D дозволено |
| Кубик над шаром (↑, ⇈) | object | висота 1–2 шари | займає ту саму клітину в наступному пазлі (⇈ — двома шарами вище) (?) |
| Клітина, зайнята знизу (↓) | mark | — | уже заповнена блоком попереднього пазла |
| Пазл 0 | zone | 1 порожня клітина + доміно | стоїть після «Thank you for playing!»; доміно стає сторч і починає ланцюг |
| Пазл 21 | zone | 1 порожня клітина, блоків нема | сам не розвʼязується; його клітину закриває кубик з пазла 20 |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(place, block, cells)` → ЯКЩО `fits(block, empty_cells)` → ТО `place(block)` («Fill the empty tiles with given blocks.»).
- КОЛИ `input(place, block)` → ТО дозволено `custom: «віддзеркалити блок»` («Blocks can be reflected.», пазл 3) і `rotate(block, 90)` у 3D («Blocks can flip in 3D space.», пазл 15).
- КОЛИ `input(place, block)` → ЯКЩО `custom: «частина блока вища за шар»` → ТО `custom: «кубик займає ту саму клітину в наступному пазлі»` («Blocks are three-dimensional and can overflow to later puzzles.», пазли 7–8).
- ЯКЩО `custom: «блок чужого пазла»` → ТО `block` («Blocks can only be placed on the puzzle they belong to.», пазли 9–10): чужі блоки на дошку не кладуть, з неї — лише переливаються (?).
- Переливання — лише в пізніші пазли («overflow to later puzzles»), не назад.
- КОЛИ `all_constraints_met` (усі порожні клітини всіх пазлів заповнено, `cover_all(empty_cells)`) → ТО `win`.
- Пазл 21: ЯКЩО `count(block, =, 0)` → ТО `custom: «нерозвʼязний сам по собі»` («This puzzle can not be solved.»); розвʼязок — через пазл 0 і ланцюг ↑/↓ від 0 до 21 (другий прохід розвʼязків).
- Перемога: заповнено все · Поразка: нема · Рахунок: нема.

## Керування і ввід
- Папір: обвести на дошці клітини блока (у розвʼязках — червоні контури), позначити ↑ у клітині, звідки кубик іде в наступний пазл, і ↓ — у клітині, зайнятій знизу.
- Цифрова версія (уявна): `drag-drop-piece` з дзеркалом і поворотами в 3D, перемикання сторінок-шарів, показ «привидів» кубиків із сусідніх шарів (?).

## Вікна, меню, HUD
- Папір: обкладинка (на сітчастому папері), 21 сторінка-пазл (часом по два на сторінці), «Thank you for playing!», захований пазл 0.
- PDF розвʼязків: червоні контури, ↑ / ↓ / ⇈ і примітки-правила; перший прохід — пазли 1–21 окремо, другий — «Puzzles are sorted by its id.», пазли 0–21 ланцюгом.
- Цифрова версія: `game-screen` — дошка згори + лоток блоків в ізометрії; `puzzle-select` — сторінки 0–21; `solutions-window` — розвʼязки з примітками; HUD — маркери ↑/↓ на клітинах (?).
- Переходи: пазл N → N+1; після «Thank you» — пазл 0 → повернення до пазла 1 з новим знанням.

## Фічі поза полем
- `levels-sequential`: правила вводяться по одному в певних пазлах (1, 3, 7, 9, 15, 21, 0).
- `show-solution`: окремий PDF розвʼязків, який і є книгою правил.
- `+feature:print-version` — набір лише паперовий, без цифрової версії.
- Мета-розкриття: «нерозвʼязний» пазл 21 і захований пазл 0 перебудовують усі попередні розвʼязки (коментар «the reveal at the end was good»).

## Варіації й родичі
- `pentominous`, `statue-park`, `pentopia` — розміщення поліміно на папері як обмеження; тут — пакування в порожнину без підказок.
- `polyomino-placement` у настільних (Blokus, Patchwork, Ubongo) — плоскі фігури; Overblock — полікуби, що виходять у третій вимір.
- Від того ж автора: Draw a Loop!, Lyth (набори без інструкцій), A Rule-Explorer's Adventure (SoMall-dumpling) — правила теж відкриваються з самих пазлів.
- **Осі варіацій**: фігури (поліміно / полікуби) · перетворення (лише поворот / + дзеркало / + перевертання в 3D) · межі пазла (замкнений / переливання в наступний шар) · мета-рівень (пазли незалежні / вся книжка — один обʼєм).

## Цікавинки для курсу
- Пакування поліміно в порожнину з поворотами й дзеркалом (exact cover, backtracking) — 🥉.
- Орієнтації полікуба в 3D (24 повороти, з дзеркалом 48) і нормалізація форм — 🥈.
- Стос шарів: кубик над шаром займає клітину наступного пазла; перевірка всіх шарів разом — 🥉.
- Розвʼязувач усієї книжки як одного 3D exact cover (Algorithm X / DLX) — 🥇.
- Рендер блоків в ізометрії за списком кубиків — 🥉.
- Мета-розкриття: «нерозвʼязний» фінал і захований нульовий рівень — 📎 (дизайн рівнів, не код).

## Мапа на каталог
- Є: `polyomino-placement` ↔ блоки в порожнині; `piece-rotate-flip` ↔ дзеркало й поворот; `satisfy-constraints` + `completion-detection` ↔ заповнено все; `sequential-levels` ↔ 0–21; `level-solver` ↔ цікавинки.
- Перевикористано: `+post-game-reveal`, `+rule-discovery` (правила — лише в розвʼязках), `+reveal-solution`, `+print-version`.
- **Нема** → пропозиції карток:
  - `+polycube-packing` «Пакування полікубів у порожнину шару» · entities/legality · 🥈 · слоти {mirror: bool, flip3d: bool}.
  - `+cross-puzzle-overflow` «Фігура виходить за межі рівня в наступний» · levels/progression · 🥈.
  - `+hidden-bonus-puzzle` «Захований рівень поза списком (після фіналу), що змінює розвʼязок інших» · levels/progression · 📎.

## Пропозиції до словників
- `+effect:overflow` — частина фігури займає клітину сусіднього шару/рівня.
- `+cond:overflow_target_free` — клітина над/під у сусідньому шарі вільна.
- `+role:layer` — шар стосу як сутність (сторінка-пазл), коли `zone` замало.
- `+card:polycube-packing`, `+card:cross-puzzle-overflow`, `+card:hidden-bonus-puzzle` — див. мапу.

## Джерела
- ⭐ [itch.io: Overblock](https://xxuurruuii.itch.io/overblock) — опис «a small puzzle set featuring packing puzzles», файли overblock.pdf і overblock solution.pdf, playtesters, коментарі (про розкриття наприкінці, «правило варто було ввести раніше»). Переглянуто обидва PDF: пазли 0–21 і всі червоні примітки-правила, процитовані вище.
- [itch.io: xxuurruuii](https://xxuurruuii.itch.io) — інші ігри автора.
- YouTube: [пошук «Overblock xxuurruuii»](https://www.youtube.com/results?search_query=Overblock+xxuurruuii) — окремих відео не шукав.

## Непевне
- (?) Рік: на itch дати нема; 2025 — з черги й віку коментарів (≈ травень 2025).
- (?) Розмір усіх дощок 5×5 і розмір блоків 2–5 кубиків — на око з малюнків.
- (?) ⇈ — тлумачу як «два шари вгору»; пунктир між двома ↓ у розвʼязку пазла 8 не зрозумів.
- (?) Точний зміст «Blocks can only be placed on the puzzle they belong to.» — цитата є, тлумачення (чужі блоки лише переливаються) моє.
- (?) Чи всі дані блоки обовʼязково використати — розвʼязки використовують усі, словами не сказано.
