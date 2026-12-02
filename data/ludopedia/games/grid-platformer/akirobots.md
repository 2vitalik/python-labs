---
title: "#AkiRobots"
slug: akirobots
aka: [AkiRobots, Aki Robots]
family: grid-platformer
also: [thinky, push-slide]
klass: figure
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2020
platforms: [iOS, Android, PC (Steam), macOS, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/861520/AkiRobots/", best: true, note: "суть одним реченням, 100 рівнів, редактор, коди рівнів між платформами; скріншоти з сіткою"}
  - {kind: other, url: "https://www.pocketgamer.com/akirobots/app-army-assemble-akirobots-is-this-quirky-puzzle-platformer-a-must-play-mobile/", note: "App Army: усі рухаються разом, інвертовані роботи, ліфти, камені, свайп/кнопки, undo, 7 світів, perfect-бейдж"}
  - {kind: other, url: "https://www.pocketgamer.com/akirobots/akirobots-is-a-quirky-and-colourful-2d-puzzle-platformer-thats-available-now-for/", note: "роботи-блоки, роботи-конвеєри, коди рівнів iOS/Android/PC"}
  - {kind: official, url: "https://flatponies.com/", note: "студія FlatPonies, прескіт"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=AkiRobots+gameplay", note: "пошук; є повні проходження по світах"}
stage: v1
coverage: 40
mechanics: [move-by-input, keyboard-controls, swipe-gestures, gravity-fall, push-object, carrier-platform, row-conveyor, impassable-cells, reach-exit, multi-cell-size, undo-redo, undo-unlimited, restart-level, sequential-levels, level-unlock, world-map, level-select, in-game-editor, editor-palette, editor-playtest, level-exchange, move-counter, game-screen, editor-window, pause-menu, +move-all-at-once, +inverted-actor, +any-reaches-goal, +par-badge, +level-share-code, +hint-by-level-name]
proposes: ["+trigger:input(dir) → all", "+effect:move_all(dir)", "+cond:actor_kind(a, normal|inverted)", "+role:lift", "+role:conveyor", "+ui:undo-move-counter", "+feature:level-share-code", "+feature:par-badge", "+card:move-all-at-once", "+card:inverted-actor", "+axis:actors=swarm-mixed"]
author: opus
date: 2026-11-23
---

# #AkiRobots — один ввід рухає всіх роботів разом, а довести до розетки треба хоча б одного Акі

## Суть
Боковий пазл-платформер на клітинній сітці: на рівні кілька роботів, і **кожне натискання рухає їх усіх одночасно**. Ціль — довести будь-якого рожевого робота Акі до електричної розетки на стіні. Інші роботи реагують на той самий ввід по-своєму: одні дзеркально навпаки, інші працюють як блоки, ліфти чи конвеєри, що везуть сусідів. Гра — про те, як одним спільним вводом розвести різні фігури по місцях.

## Поле і час
- Квадратна сітка (видно в редакторі рівнів), вид збоку, стіни-плитки; розетка закріплена на стіні.
- Покроково: хід = один ввід, після якого всі роботи виконують свою реакцію; лічильник ходів показано на кнопці undo (на скріншотах 1, 2, 6).
- Гравітація: роботи стоять на підлозі, блоки-роботи використовують, щоб «дістатись вище» (?), — точних правил падіння й стрибка не бачив.
- 7 світів, 100 рівнів; у кожного рівня є назва-підказка («What The Snek?!», «Feeding Junior», «Carrying Pigeon», «Coop Co-Op»).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Акі (рожевий) | player | на колесах, 1 клітина | рух за вводом; дійшов до розетки → перемога |
| Інвертований робот | player | (синій/бірюзовий на скріншотах (?)) | рух у протилежний бік від вводу |
| Робот-блок | object | — | його штовхають, на нього стають, щоб дістатись вище |
| Робот-конвеєр | terrain | напрям ↔ або ↕ | везе тих, хто на ньому, вліво/вправо або вгору/вниз |
| Ліфт | terrain | вертикальний | рухається вгору й униз у відповідь на ввід |
| Камінь | object | — | штовхається, щоб відкрити шлях Акі |
| Фіолетові «зубаті» блоки | object | (?) | на скріншотах; роль не підтверджена |
| Великий робот 2×2 | object | 2×2 клітини (?) | на скріншоті «Carrying Pigeon»; роль не підтверджена |
| Розетка | static | на стіні | ціль рівня |
| Стіна / плитка | static | — | непрохідна |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ТО `custom: «кожен робот рухається одночасно»`: звичайний — `move(robot, dir)`, інвертований — `move(robot, −dir)`, решта — `custom: «своя реакція на ввід»`; `counter(moves, +1)`.
- КОЛИ `input(dir)` → ЯКЩО `not free(next_cell)` → ТО `block` для цього робота (?), інші рухаються.
- КОЛИ `contact(robot, block)` → ЯКЩО `custom: «за блоком або рядом рухомих блоків є місце для зсуву»` → ТО `push`.
- КОЛИ `enter(robot, conveyor)` → ТО `move(robot, conveyor_dir)` (вліво/вправо або вгору/вниз).
- КОЛИ `enter(robot, lift)` → ТО `custom: «їде вгору/вниз з ліфтом»` (?).
- КОЛИ `custom: «під роботом порожньо»` → ТО `fall(robot)` (?).
- КОЛИ `reach(aki, socket)` → ТО `win`.
- КОЛИ `win` → ЯКЩО `counter(moves, <=, par)` → ТО `custom: «perfect-бейдж»`.
- КОЛИ `input(undo)` → ТО `undo(1)` (без ліміту); `input(restart)` → `restart`.
- Перемога: Акі в розетці. · Поразка: формально нема — глухий кут → undo/рестарт. · Рахунок: лише бейдж за ходи.

## Керування і ввід
- Два режими на мобільних: свайпи або екранні кнопки; на ПК — клавіатура, повна підтримка контролера.
- Кнопки: undo (з лічильником), рестарт, пауза.
- Один ввід = один хід для всіх роботів; окремого вибору робота нема.

## Вікна, меню, HUD
- `world-map`: світ — платформа з вузлами-рівнями (1…12), замки на закритих, перехід між світами стрілкою.
- `game-screen`: рівень на весь екран; HUD — `undo-button` з `move-counter`, `restart-button`, `pause-button`, назва рівня і логотип унизу.
- `editor-window` «Level Editor»: сітка, `tool-palette` справа (роботи, плитки, розетка), кнопки Play, Save, Save as, очистити, поділитись (код), додому, довідка.
- `pause-menu`; `achievements-window` (17 досягнень Steam).
- Переходи: головне → світ → рівень → (розетка) наступний рівень / світ; головне → редактор → плейтест.

## Фічі поза полем
- `level-editor` з ремікс-режимом готових рівнів і `level-sharing` кодом рівня, сумісним між iOS, Android і ПК.
- `undo` без ліміту, `restart-level`; `par-target` (perfect-бейдж за ліміт ходів).
- `world-map` (7 світів): одночасно можуть бути відкриті кілька рівнів, для доступу до наступного світу необовʼязково пройти всі рівні попереднього; Steam Cloud, досягнення.

## Варіації й родичі
- Один ввід → кілька тіл: [binary-land](../maze-arcade/binary-land.md) (два пінгвіни дзеркально), [stackrobats](stackrobats.md) (звʼязна група рухається разом), [clony](clony.md) (?).
- Осі варіацій:
  - **як інші тіла реагують на ввід**: так само / дзеркально / з поправкою (AkiRobots) / лише звʼязна група (Stackrobats);
  - **мета**: усі на цілях / хоча б один особливий (AkiRobots);
  - **роботи як рельєф**: штовхані блоки, конвеєри, ліфти — тіла, що водночас є терейном.

## Цікавинки для курсу
- Один ввід, N акторів з різними функціями реакції (`dir → dir`, `dir → −dir`, …) і порядок розвʼязання конфліктів, коли двоє хочуть у одну клітину, — 🥉.
- Робот-конвеєр, що везе сусідів у своєму напрямку, — 🌳.
- Мета «хоча б один Акі в розетці» замість «усі на цілях» — ☘️.
- Лічильник ходів на кнопці undo + perfect-бейдж за ліміт — ☘️.
- Код рівня для обміну між платформами (серіалізація сітки в рядок) — 🥉.
- BFS-розвʼязувач: стан = позиції всіх роботів, ввід 4 напрямки, — 🥈.

## Мапа на каталог
- Є: `move-by-input`, `keyboard-controls`, `swipe-gestures` · `gravity-fall` (?) · `push-object` · `carrier-platform` (ліфт), `row-conveyor` (конвеєр) · `impassable-cells` · `reach-exit` · `multi-cell-size` (?) · `undo-redo`, `undo-unlimited`, `restart-level` · `sequential-levels`, `level-unlock`, `world-map`, `level-select` · `in-game-editor`, `editor-palette`, `editor-playtest`, `level-exchange` · `move-counter` · `game-screen`, `editor-window`, `pause-menu`.
- **Нема** → пропозиції карток:
  - `+move-all-at-once` «Один ввід рухає всіх акторів» · entities/move · 🌳 · слот {reaction: same|mirror|custom}.
  - `+inverted-actor` «Актор рухається навпаки вводу» · entities/move · ☘️.
  - `+any-reaches-goal` «Досить одного актора на цілі» · game-logic/win · ☘️.
  - `+par-badge` «Бейдж за ліміт ходів» · levels · ☘️.
  - `+level-share-code` «Рівень як код для обміну» · levels · 🥉 (родич `state-string`).
  - `+hint-by-level-name` «Назва рівня як підказка» · interface · ☘️.

## Пропозиції до словників
- `+trigger:input(dir) → all` — ввід, що застосовується до всіх підконтрольних (варіант `input`).
- `+effect:move_all(dir)` — одночасний рух множини сутностей з розвʼязанням конфліктів.
- `+cond:actor_kind(a, normal|inverted)` — тип реакції актора на ввід.
- `+role:lift`, `+role:conveyor` — тіла-механізми, що везуть інших.
- `+ui:undo-move-counter` — кнопка undo з номером ходу.
- `+feature:level-share-code`, `+feature:par-badge`.
- `+card:move-all-at-once`, `+card:inverted-actor`.
- `+axis:actors=swarm-mixed` — рій підконтрольних із різними правилами.

## Джерела
- ⭐ [Steam: #AkiRobots](https://store.steampowered.com/app/861520/AkiRobots/) — «керуєш кількома персонажами одночасно; доведи Акі до розетки», 100 рівнів, редактор, коди рівнів; скріншоти (сітка редактора, світ 1, рівні з конвеєрами, ліфтом і блоками).
- [Pocket Gamer: App Army](https://www.pocketgamer.com/akirobots/app-army-assemble-akirobots-is-this-quirky-puzzle-platformer-a-must-play-mobile/) — «рухаєш одного — рухаєш усіх», інвертовані роботи, ліфти, камені, 7 світів, назви рівнів-підказки, perfect-бейдж, свайп і кнопки, необмежений undo.
- [Pocket Gamer: реліз](https://www.pocketgamer.com/akirobots/akirobots-is-a-quirky-and-colourful-2d-puzzle-platformer-thats-available-now-for/) — роботи-блоки, роботи-конвеєри, коди рівнів між платформами, 4.12.2020.
- YouTube: пошук «AkiRobots gameplay» — проходження по світах (san VANGUARD, App Unwrapper).

## Непевне
- (?) Чи діє штовхання цілої низки також для каміння.
- (?) Чи є стрибок і як саме працює падіння; чи блокований робот стоїть, а решта йде.
- (?) Повний список типів роботів, їхні назви й кольори (синій = інвертований — лише здогад зі скріншотів; «Birds» — тег Steam, роль птахів невідома).
- (?) Ліміт ходів для perfect-бейджа показано заздалегідь чи ні.
- (?) Мобільні версії, схоже, зняті з App Store (сторінка 404).
- coverage низький: правила реконструйовано з відгуків і скріншотів, не з мануалу.
