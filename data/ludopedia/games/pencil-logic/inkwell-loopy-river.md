---
title: Loopy River (Inkwell Games)
slug: inkwell-loopy-river
aka: [Inkwell Loopy River, Lazy River, Inkwell Lazy River]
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
year: 2026
platforms: [web]
links:
  - {kind: official, url: "https://inkwellgames.com/games/loopy-river/intro", best: true, note: "інтерактивне навчання: кути, каньйон, mini-loops (сторінка рендериться JS)"}
  - {kind: play, url: "https://inkwellgames.com/games/loopy-river", note: "щоденний пазл; стара адреса /games/lazy-river переадресовує сюди"}
  - {kind: other, url: "https://inkwellgames.com/games/loopy-river/mathjams", note: "вбудована версія для MathJams"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Inkwell+Games+Loopy+River", note: "пошук; геймплей"}
stage: v1
coverage: 70
mechanics: [single-loop-check, path-drawing, edge-marking, impassable-cells, satisfy-constraints, markup-validity, completion-detection, conflict-highlight, daily-puzzle, puzzle-select, difficulty-levels, share-result, tutorial-window, help-window, settings-window, game-screen, +hamiltonian-cycle, +mistake-check, +hint-reveal, +elapsed-timer, +pause-on-blur, +auto-check-on-full, +weekly-difficulty-ramp, +weekly-challenge, +checkerboard-toggle, +practice-collections, +embed-partner]
proposes: ["+cond:degree(cell, n)", "+effect:mark_edge", "+feature:checkerboard-toggle", "+feature:practice-collections", "+feature:embed-partner", "+card:hamiltonian-cycle"]
author: opus
date: 2026-11-23
---

# Loopy River (Inkwell Games) — проведи одну замкнену «річку» через усі білі клітини без розгалужень і перетинів

## Суть
Щоденний пазл сайту Inkwell Games поруч зі Stars, [Fields](inkwell-fields.md) і Mosaic. Правило одне: «Draw a single continuous loop (river!) that flows through every cell». Річка йде через центри сусідніх клітин, оминає чорні клітини, ніде не галузиться й не перетинає себе — тобто це гамільтонів цикл на сітці з дірками. Уся гра — в дедукції: кути, «каньйони», відрізки з одним виходом і заборона міні-петель.

## Поле і час
- Квадратна сітка; білі клітини мусять бути на річці, чорні — поза нею (`BLACK_CELL` у коді пропускається при перевірці).
- Навчальна дошка — щонайменше 6 рядків × 5 стовпців (кроки тутора звертаються до клітин [5,4]); розміри щоденних — (?).
- «Стіни» в навчанні — край поля й чорні клітини: дві паралельні стіни дають «каньйон».
- Ребро між двома клітинами: порожнє / річка / X (гравець певен, що річки тут нема).
- Статичний пазл; таймер лише рахує час (пауза без фокуса вікна — налаштовується). Запуск гри — 4 травня 2026 (`earliestDate` у коді).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Біла клітина | zone | 0 або 2 відрізки річки | у розвʼязку — рівно 2 виходи |
| Чорна клітина | static | — | річка в неї не заходить (`impassable`) |
| Відрізок річки | mark | між двома сусідніми клітинами | малюється й стирається drag-ом |
| Позначка X | mark | на ребрі | «тут річки нема», допомога гравцю й частина перевірки |
| Річка | zone | одна компонента | замкнений цикл через усі білі клітини |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag, cells)` → ЯКЩО `custom: «відрізка між клітинами ще нема»` → ТО `mark(edge, river)`; інакше `unmark(edge)` («Drag to draw and erase»).
- КОЛИ `input(tap, edge)` → ТО `mark(edge, x)` («Tap to mark an X where you know the loop won't flow»).
- Обмеження: `cover_all(white_cell)` — «The river must flow through all white cells».
- Обмеження: `custom: «у клітині не більше 2 відрізків»` — «The river should never branch».
- Обмеження: `custom: «річка не перетинає себе»` — «The river cannot intersect itself».
- Обмеження: `single_loop` — «The river must be one single continuous loop».
- Обмеження: `custom: «річка не заходить у чорну клітину»`.
- КОЛИ `input(check)` → ЯКЩО `constraint_broken(rule)` → ТО `message(rule)` і `custom: «підсвітити клітини»`; хибні X — `message("This X is incorrect.")` (?: чи є окрема кнопка Check, як у Fields).
- КОЛИ `custom: «усі клітини заповнено»` → ЯКЩО `mode(auto_check)` → ТО `custom: «автоматична перевірка»`.
- КОЛИ `all_constraints_met` → ТО `win`, `timer(stop)`.
- Перемога: одна петля через усі білі клітини. · Поразки нема. · Рахунок: час (?).

## Керування і ввід
- Drag по клітинах — малювати й стирати річку; tap по ребру — X.
- Свайп-жести для Loopy River не перемикаються (налаштування «Disable swipe» — лише для інших ігор), бо drag — основний ввід.
- Навчання покрокове: кожен крок підсвічує клітини й чекає саме цього ходу (зафарбувати кути, «Extend all segments that only have one exit», «Flow through the canyon», «Block edges that would form mini-loops»).

## Вікна, меню, HUD
- `tutorial-window` «Welcome to Loopy River!» → «Move on Down the River» → «Turn the Corner» → «Stay the Course» → «Bring it Home!» → «Tutorial Complete! 🎉🎉».
- `game-screen`: сітка, таймер, повідомлення над полем; `conflict-highlight` для хибних клітин і X.
- `help-window` (How to play): правило й два жести.
- `settings-window`: «Checkerboard grid» (лише Loopy River), автоперевірка при заповненні, вимкнути автопаузу таймера, сховати коментарі, додавати посилання при поширенні.
- `puzzle-select`: щоденні пазли тижня й практичні збірки easy / medium / hard (по 3); `+weekly-challenge` «Weekly Challenge».

## Фічі поза полем
- `daily-puzzle` спільний для сайту; складність росте від понеділка до кінця тижня (як у Fields, ?).
- Практика: три рівні по три пазли (`practiceCollections`).
- `hint` увімкнено для гри (`enableHints`); тексту підказок для Loopy River у коді не бачив (?).
- `share-result` з посиланням на сайт; вбудовування в MathJams (`/games/loopy-river/mathjams`, `*.puzzles.mathjam.run`).
- Акаунт і підписка — спільні з рештою сайту (див. [Fields](inkwell-fields.md)).

## Варіації й родичі
- Жанр — «Simple Loop» з колекцій pencil-пазлів (петля через усі нечорні клітини) (?).
- [Masyu](masyu.md), [Slitherlink](slitherlink.md), [Yajilin](yajilin.md) — одна петля з підказками; тут підказок нема, лише форма поля й чорні клітини.
- [Nagareru Loop](nagareru-loop.md), [Tracks](tracks.md) — петля чи шлях з додатковими умовами; [Inkwell Fields](inkwell-fields.md) — сусід по сайту.
- **Осі варіацій**: що дає дедукцію (лише форма поля / числа / перлини) · клітини поза петлею (задані чорні / вибирає гравець, як Yajilin) · одна петля чи кілька · поле (прямокутник / з дірками).

## Цікавинки для курсу
- Перевірка: ступінь кожної білої клітини = 2 і BFS по відрізках дає одну компоненту — 🌳.
- Дедукції тутора як правила розвʼязувача: кут — одна форма, клітина з двома можливими виходами, каньйон, заборона міні-петель — 🥈.
- Генератор: випадковий гамільтонів цикл на сітці й вибір чорних клітин, що лишають розвʼязок єдиним, — 🥇.
- Drag-малювання з перемиканням «малювати / стирати» за першою клітиною жесту — 🌳.
- Покрокове навчання: крок = набір очікуваних відрізків + текст — 🥉.

## Мапа на каталог
- Є: `single-loop-check` ↔ одна петля; `path-drawing` ↔ drag; `edge-marking` ↔ X на ребрі; `impassable-cells` ↔ чорні клітини; `satisfy-constraints`, `markup-validity`, `completion-detection`; `conflict-highlight`; `daily-puzzle`, `puzzle-select`, `difficulty-levels` ↔ практика easy/medium/hard; `share-result`; вікна `tutorial-window`, `help-window`, `settings-window`, `game-screen`.
- **Нема** → пропозиції карток:
  - `+hamiltonian-cycle` «Петля через усі вільні клітини» · game-logic/constraints · 🥉 (родич `+hamiltonian-path-check` з N-queens).
  - `+checkerboard-toggle` «Шахове тло сітки для орієнтації» · interface/render · ☘️.
  - `+practice-collections` «Практичні пазли за рівнями поза щоденним» · levels/bank · ☘️.
  - `+embed-partner` «Гра вбудовується на сайт партнера» · support/sites · 🌳.
  - `+mistake-check`, `+hint-reveal`, `+elapsed-timer`, `+pause-on-blur`, `+auto-check-on-full`, `+weekly-difficulty-ramp`, `+weekly-challenge` — повтори з Fields.

## Пропозиції до словників
- `+cond:degree(cell, n)` — у клітині рівно n відрізків (петлі, Hashi, Masyu).
- `+effect:mark_edge(edge, v)` — розмітка ребра між клітинами (річка / X).
- `+feature:checkerboard-toggle` · `+feature:practice-collections` · `+feature:embed-partner`.
- `+card:hamiltonian-cycle` — див. мапу.

## Джерела
- ⭐ [Inkwell Games: Loopy River — intro](https://inkwellgames.com/games/loopy-river/intro) — навчання; сторінка на Next.js, тексти правил, жестів, кроків навчання, повідомлень перевірки, налаштувань і метадані гри (`gameId 4`, `earliestDate 2026-05-04`, практичні збірки, `enableHints`) прочитано з її JS-бандлів.
- [Inkwell Games: Loopy River](https://inkwellgames.com/games/loopy-river) — щоденний пазл; `/games/lazy-river` дає 301 сюди (стара назва).
- [MathJams embed](https://inkwellgames.com/games/loopy-river/mathjams) — вбудована версія.
- YouTube: пошук «Inkwell Games Loopy River».

## Непевне
- (?) Розміри щоденних сіток і як часто бувають чорні клітини.
- (?) Чи є в Loopy River окрема кнопка Check і Undo, як у Fields (перевірку з повідомленнями в коді бачив).
- (?) Текст підказок для цієї гри.
- (?) Чи щотижневе зростання складності діє й тут.
- (?) Зв'язок із жанром Simple Loop — за правилом, джерела не відкривав.
