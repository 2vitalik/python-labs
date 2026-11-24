---
title: Rondoku
slug: rondoku
aka: []
family: pencil-logic
also: []
klass: puzzle
axes:
  field: graph
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2025
platforms: [PC, Linux, Steam Deck, print]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3791600/Rondoku/", best: true, note: "сторінка гри: «three simple rules», 70 пазлів, вигляд книжки-журналу, демо, контролер, доступність, 11 мов"}
  - {kind: other, url: "https://drive.google.com/drive/folders/1oiqNylFkOg1v3nOxvR4uwQW2kg-8xinL?usp=sharing", note: "офіційний print-and-play PDF (11 мов, 75 с.): сторінки правил і всі пазли"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3791600", note: "новини Steam: Next Fest (демо easy–medium, «over 70 handcrafted puzzles», геймпад/клавіатура/миша/Deck), реліз 23.10.2025, лінк на PDF і книжку"}
  - {kind: other, url: "https://www.amazon.com/dp/B0FSYQPMQN", note: "паперова книжка Rondoku (тверда палітурка)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Rondoku+puzzle+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [satisfy-constraints, completion-detection, markup-validity, cell-click, keyboard-controls, sequential-levels, level-select, level-solver, unique-puzzle-generation, +node-graph-field, +overlapping-grids, +all-different-group, +no-consecutive-neighbors, +equal-marked-cells, +print-version, +puzzle-book-ui]
proposes: ["+cond:consecutive", "+role:node", "+card:no-consecutive-neighbors", "+card:equal-marked-cells", "+card:all-different-group", "+feature:print-version"]
author: opus
date: 2026-11-23
---

# Rondoku — числа на кільцях: без повторів у кільці, без сусідів-послідовників, квітки — однакові

## Суть
Числова логіка на кругових діаграмах (Lucas Demo, 2025). Поле — кільця з вузлами-кружками, частина чисел дана; гравець вписує решту за трьома правилами: у кільці числа не повторюються, сусідні на дузі вузли не можуть бути послідовними числами, а всі вузли під «квітками» мають одне й те саме число. Кільця перетинаються й діляться вузлами, тому обмеження одного кільця передаються в інше — як у самурай-судоку, але на графі з кіл. Гра оформлена як книжка-журнал пазлів; той самий набір є безкоштовним PDF і паперовою книжкою.

## Поле і час
- Поле — граф: вузли лежать на колах (кільцях); у більшості кілець 8 вузлів на дузі й вузол у центрі (PDF, правила й перші пазли).
- Сусідство — лише вздовж дуги: два вузли поруч на колі; центр із вузлами дуги не сусідить (на сторінці правил центр 1 поруч із 2 не позначено як помилку).
- Кільця бувають поодинокі, концентричні (кільце в кільці), перекриті, як діаграми Венна, ланцюги малих кілець і великі «мандали» з десятками кілець (PDF, с. 3–74).
- Вузол на перетині двох кіл належить обом кільцям.
- Час не йде: стан змінюють лише вписані числа (`time: static`); у Steam — «Playable without Timed Input».

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Кільце | zone | вузли дуги + центр (якщо є) | у ньому числа без повторів |
| Вузол дуги | mark | число 1–9 або порожньо | два сусіди по дузі; не може бути на 1 більшим чи меншим за сусіда |
| Центр кільця | mark | число | входить у «без повторів» свого кільця; сусідів по дузі не має |
| Спільний вузол | mark | у 2+ кільцях | підпорядковується правилам усіх своїх кілець |
| Квітка | zone | позначка на кількох вузлах | усі вузли під квітками — одне число, навіть у різних кільцях |
| Дане число | static | число | незмінне; з нього починається виведення |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(choose_number, node)` → ТО `set_value(node, n)`; спосіб вибору числа в цифровій версії — (?).
- КОЛИ `constraint_broken(«повтор у кільці»)` → ЯКЩО `not unique(ring)` → ТО `custom: «показати конфлікт»` (на сторінці правил — пунктир між двома шістками і ✗).
- КОЛИ `constraint_broken(«послідовні сусіди»)` → ЯКЩО `custom: «|a − b| = 1 для сусідів по дузі»` → ТО `custom: «показати конфлікт»` (✗ між 6–5 і 8–9 на прикладі).
- 9 і 1 послідовними не вважаються: у правильному прикладі вони стоять поруч.
- КОЛИ `constraint_broken(«квітки різні»)` → ЯКЩО `not same(flower_a, flower_b, value)` → ТО `custom: «показати конфлікт»` (приклад з 9 і 1 під квітками — ✗).
- Спільний вузол: КОЛИ `input(choose_number, shared_node)` → ТО перевіряються `unique` і сусіди в кожному кільці, якому він належить.
- КОЛИ `all_constraints_met` → ТО `win`, `next_level` (?).
- Перемога: усі вузли заповнені, три правила виконано · Поразка: нема · Рахунок: нема; розвʼязок єдиний (виведено: без «центр у кільці» перший пазл PDF має кілька розвʼязків).

## Керування і ввід
- Steam: повна підтримка контролера (DualShock, DualSense), окремо «лише клавіатура», «лише миша» й «лише тач»; Steam Deck.
- Як саме вибирається число у вузлі (колесо, цифри, циклічний клік) — (?).
- Чи є олівцеві позначки кандидатів, undo, підказки — на сторінці гри не згадано (?).
- Паперова версія: вписати числа ручкою в кружки.

## Вікна, меню, HUD
- `game-screen`: діаграма на «сторінці» книжки; дані числа — в кружках, порожні — пусті кружки, квітки — малюнок під вузлом.
- `level-select` / `puzzle-select`: книжка пазлів, сторінки гортаються (сторінка Steam) — точний вигляд (?).
- `help-window`: сторінки-правила, як у PDF — «No repeats around the ring.», «No consecutive neighbors.» (с. 2) і «Flowers must share the same number.» (с. 14, перед першими квітками) — у цифровій версії так само (?).
- `settings-window`: розмір тексту, альтернативні кольори, гучність (категорії доступності Steam).
- `achievements-window` — досягнення Steam (оверлей Steam).
- HUD: `conflict-highlight` — у PDF показано пунктиром і ✗; чи підсвічує цифрова версія конфлікти — (?).
- Переходи: книжка → сторінка-пазл → (розвʼязано) наступна сторінка (?).

## Фічі поза полем
- `levels-sequential`: 70 пазлів «зі зростанням складності»; нове правило (квітки) зʼявляється посеред книжки — у PDF після 11 пазлів.
- `autosave` («Save Anytime»), `cloud-save` (Steam Cloud), Steam Achievements, Family Sharing.
- Доступність: `font-scale` (Adjustable Text Size), `colorblind-palette` (Color Alternatives), `volume-sliders`, `gamepad-support`, `touch-controls`.
- `localization`: інтерфейс 11 мовами; PDF — теж 11 мовами.
- Демо (Next Fest, жовтень 2025) — пазли easy–medium.
- `+feature:print-version`: безкоштовний PDF «Print and Play» з усіма пазлами + паперова книжка.

## Варіації й родичі
- `sudoku` — «без повторів у групі», але групи тут — кільця графа, а не рядки й блоки.
- `sudoku-line-dot-variants` і `sudoku-variants` — non-consecutive як окреме обмеження; `sudoku-topology` — судоку на незвичних поверхнях.
- Самурай-судоку (у `sudoku-variants`) — перекриті сітки зі спільними клітинками; тут перекриваються кільця.
- **Осі варіацій**: форма групи (рядок / блок / кільце / довільний цикл графа) · заборона сусідам (нема / послідовні / різниця ≥ k) · глобальні мітки (квітки = одне число / різні числа) · спільні вузли (нема / пара кілець / мандала).

## Цікавинки для курсу
- Поле як граф: вузли, списки кілець і пари сусідів по дузі замість сітки — 🌳 (нова структура даних, але проста).
- Перевірка трьох правил із підсвіткою конфліктних пар — ☘️.
- Рендер діаграми: вузли на колах, перетини кіл як спільні вузли, концентричні й перекриті кільця — 🥉.
- Розвʼязувач backtracking із поширенням обмежень по спільних вузлах — 🥉.
- Генератор пазлів з єдиним розвʼязком для довільного графа кілець — 🥇 (картка `unique-puzzle-generation`).
- Книжка-пазлів: гортання сторінок, позначка «розвʼязано», нове правило — окремою сторінкою — 🌳.

## Мапа на каталог
- Є: `satisfy-constraints` + `completion-detection` ↔ усі вузли заповнені й правила виконано; `markup-validity` ↔ три правила; `cell-click`, `keyboard-controls` ↔ ввід числа; `sequential-levels` + `level-select` ↔ книжка з 70 пазлів; `level-solver`, `unique-puzzle-generation` ↔ цікавинки.
- Перевикористано: `+node-graph-field` (поле-граф), `+overlapping-grids` (перекриті кільця), `+print-version` (PDF і книжка).
- **Нема** → пропозиції карток:
  - `+all-different-group` «Без повторів у довільній групі вузлів» · game-logic/constraints · ☘️ — узагальнення рядків і блоків судоку.
  - `+no-consecutive-neighbors` «Сусіди не можуть бути послідовними числами» · game-logic/constraints · ☘️ · слоти {neighborhood, wrap_9_1: bool}.
  - `+equal-marked-cells` «Усі позначені клітини — одне число» · game-logic/constraints · ☘️.
  - `+puzzle-book-ui` «Пазли як сторінки книжки з гортанням» · interface/menus · 🌳.

## Пропозиції до словників
- `+cond:consecutive` — значення двох сутностей відрізняються на 1 (non-consecutive у Rondoku і варіантах судоку).
- `+role:node` — вузол графа як місце для позначки (поле `graph`), коли «клітина» не підходить.
- `+card:no-consecutive-neighbors`, `+card:equal-marked-cells`, `+card:all-different-group` — див. мапу.
- `+feature:print-version` — офіційна паперова/PDF-версія цифрової гри.

## Джерела
- ⭐ [Steam: Rondoku](https://store.steampowered.com/app/3791600/Rondoku/) — опис «Fill circular puzzles with the correct numbers using just three simple rules», 70 пазлів, стиль книжки-журналу, демо, категорії (контролер, доступність, Cloud, досягнення), 11 мов, Lucas Demo, 23.10.2025.
- [Print and Play PDF (Google Drive)](https://drive.google.com/drive/folders/1oiqNylFkOg1v3nOxvR4uwQW2kg-8xinL?usp=sharing) — `rondoku_digital_files_en.pdf`, 75 с.: с. 2 — два правила з прикладами ✗/✓, с. 14 — правило квіток, далі пазли, с. 75 — «Written by Lucas Demo».
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3791600) — «Rondoku coming soon!» (Next Fest, демо easy–medium, over 70 puzzles, геймпад/клавіатура/миша/Deck) і «Rondoku is Out!» (лінки на PDF і книжку).
- [Amazon: книжка](https://www.amazon.com/dp/B0FSYQPMQN) — паперове видання (лінк із новини).
- YouTube: [пошук «Rondoku puzzle gameplay»](https://www.youtube.com/results?search_query=Rondoku+puzzle+gameplay).

## Непевне
- (?) Центр кільця входить у «без повторів» — виведено з прикладів і з єдиності першого пазла PDF, словами правило цього не каже.
- (?) Діапазон 1–9 — побачено лише числа 1–9; для кілець без центру (8 вузлів) одне число з 1–9 лишається вільним.
- (?) Ввід числа, undo, олівцеві позначки, підсвітка конфліктів, вигляд меню-книжки в цифровій версії — гру не запускав, сторінка Steam цього не описує.
- (?) Кількість пазлів у PDF (≈71 сторінка з пазлами) — мій підрахунок; Steam каже «70», новина — «over 70».
