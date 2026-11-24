---
title: Pusherfish
slug: pusherfish
aka: []
family: push-slide
also: [thinky]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2024
platforms: [web]
links:
  - {kind: itch, url: "https://galactical.itch.io/pusherfish", best: true, note: "грати в браузері; Ludum Dare 56 Compo (тема «Tiny Creatures»), PuzzleScript, 13 рівнів"}
  - {kind: other, url: "https://html-classic.itch.zone/html/11662437/Pusherfish/index.html", note: "HTML-експорт PuzzleScript: повний сирець гри (обʼєкти, правила, рівні) у змінній sourceCode"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Pusherfish+puzzlescript+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, fill-hole, multi-cell-size, environment-death, reach-exit, undo-unlimited, restart-level, sequential-levels, tutorial-window, +inflate-toggle, +grow-push-ring, +wall-recoil, +size-push-limit, +stuck-overlap, +float-over-hole, +ability-lock-cell]
proposes: ["+card:inflate-toggle", "+card:grow-push-ring", "+card:stuck-overlap", "+card:float-over-hole", "+card:ability-lock-cell"]
author: opus
date: 2026-11-23
---

# Pusherfish — рибка роздувається з 1×1 до 3×3: велика тисне ящики втрьох і пливе над ямами, мала пролазить у вихід

## Суть
Sokoban-головоломка з Ludum Dare 56 (galactical, 48 годин, тема «Tiny Creatures»). Рибка ходить по сітці, штовхає мушлі-ящики й засипає ними ями. Кнопка дії **роздуває** її в тіло 3×3 навколо себе і **здуває** назад. Велика рибка тримається над ямою, поки хоч одна її клітина над сушею, і штовхає всі ящики фронту разом; роздуваючись, вона розштовхує сусідів на всі 8 боків (діагональних — по діагоналі) і сама відскакує від стін. Вийти на ціль може лише мала рибка.

## Поле і час
- Квадратна сітка, кімната обнесена стіною; ціль (вихід) — клітина в зовнішній стіні. 13 рівнів, перші — навчальні з текстом.
- Шари: підлога · яма / засипана яма · ціль · обʼєкти (рибка, ящик, стіна — один шар) · тіло великої рибки окремим шаром (може накладатися на стіну чи ящик, звідси «застрягання»).
- Покроково: хід = крок або роздування/здування; далі рушій доганяє наслідки кадрами `again` (падіння ящика в яму, падіння рибки) з інтервалом 0,2 с.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Рибка мала | player | 1×1 | рух 4 напрямки; штовхає 1 ящик; над ямою падає |
| Рибка велика | player | 3×3 навколо центру | рух цілим тілом; штовхає ящики всього фронту (до 3); тримається, поки хоч одна клітина тіла над підлогою |
| Ящик (мушля) | object | 1×1 | штовхається на 1; ряд із двох не штовхається; у ямі падає й засипає її |
| Стіна | static | — | непрохідна; виштовхує тіло великої рибки |
| Яма | hazard | — | мала рибка падає (кінець спроби); ящик засипає |
| Засипана яма | terrain | — | звичайна підлога |
| Ціль | static | у стіні | мала рибка на цілі = перемога |
| Заборона роздування | zone | невидимий маркер рівня | у рівні з ним дія не працює (навчальні рівні 1 і 3) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(fish, dir)`.
- КОЛИ `contact(fish, crate)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block` (ящик за ящиком або стіна — хід скасовано).
- КОЛИ `input(dir)` → ЯКЩО `state(fish, large)` → ТО `move(fish, dir)` усім тілом 3×3, `push` кожного ящика на фронті; ЯКЩО хоч один ящик фронту впирається або край тіла впирається в стіну → ТО `block`.
- КОЛИ `input(action)` → ЯКЩО `state(fish, small)` і `not occupied(level, no_puff)` → ТО `grow(fish, 3x3)`, `set_state(fish, large)`.
- КОЛИ `after(grow)` → ТО `push` ящиків у 4 сусідніх клітинах назовні; діагональні ящики — `custom: «зсув по діагоналі, якщо обидві ортогональні клітини за ними не заблоковані»`; ящик, який нема куди зсунути, лишається всередині тіла.
- КОЛИ `after(grow)` → ЯКЩО `occupied(body_cell, wall|crate)` і `free(opposite_cell)` → ТО `move(fish, away)` — тіло відскакує від стіни на 1 (і з центром рибки).
- КОЛИ `after(grow)` → ЯКЩО перекриття з обох протилежних боків → ТО `set_state(fish, stuck)`: рух `block`, доки рибка не здується або не undo.
- КОЛИ `input(action)` → ЯКЩО `state(fish, large)` → ТО `shrink(fish, 1x1)`, `set_state(fish, small)` — тіло зникає, рибка лишається в центрі.
- КОЛИ `enter(crate, hole)` → ТО `disappear_a`, `set_cell(hole, filled_hole)`.
- КОЛИ `enter(fish, hole)` → ЯКЩО `state(fish, small)` → ТО `disappear_a` (падіння; лишається undo/restart).
- КОЛИ `tick` → ЯКЩО `state(fish, large)` і `not supported(fish)` (усі 9 клітин над ямами) → ТО `disappear_a`.
- КОЛИ `enter(fish, goal)` → ЯКЩО `state(fish, small)` → ТО `win`, `next_level`.
- КОЛИ `input(undo)` → ТО `undo`; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: мала рибка на цілі. · Поразка: падіння в яму (тіло зникає, рівень лише відкотити). · Рахунку нема.

## Керування і ввід
- Стрілки або WASD — крок; Space або X — роздутися / здутися.
- Z — undo (без ліміту, стандарт PuzzleScript), R — рестарт рівня.
- Підказки керування — повідомлення між рівнями («Press Space or X to grow», «Growing in a tight space will cause you to become stuck. Undo with Z»).

## Вікна, меню, HUD
- `main-menu` (стандарт PuzzleScript): Start / Continue.
- `game-screen`: кімната, рибка; HUD нема.
- `tutorial-window`: текстові екрани PuzzleScript між рівнями (керування, попередження про застрягання).
- `end-screen`: «Thanks for Playing!».
- Переходи: main-menu → game-screen → (рибка на цілі) повідомлення/наступний рівень → … → end-screen.

## Фічі поза полем
- `levels-sequential` (13 рівнів), `continue` (рушій памʼятає рівень).
- `undo` без ліміту, `restart-level`.
- `onboarding-hints` — текст у перших рівнях; навчальні рівні вимикають роздування маркером.
- Нема вибору рівня, редактора, рахунку.

## Варіації й родичі
- Родичі: `scalebox` (розмір аватара визначає, що штовхає), `room-to-grow` (ріст у стіну відсуває себе — тут те саме при роздуванні), `kwirk` і `sokoban` (ящик засипає яму).
- Осі варіацій «зміна розміру аватара»:
  - **як**: кнопкою туди-назад (Pusherfish) / ріст за кроком (`room-to-grow`) / портали розміру (`scalebox`);
  - **що робить ріст із сусідами**: розштовхує на 8 боків (Pusherfish) / штовхає лише вперед / нічого;
  - **що робить ріст зі стіною**: тіло відскакує, а з двох боків — застрягає (Pusherfish) / ріст заборонено.
- Велике тіло як «міст» над ямами: тримається, поки хоч одна клітина над сушею.

## Цікавинки для курсу
- Sokoban-ядро + ящик засипає яму — ☘️.
- Тіло 3×3 з центром і рух цілим фронтом (штовхання до 3 ящиків, скасування, якщо хоч один уперся) — 🌳.
- Роздування: розштовхати 8 сусідів (діагональ — лише якщо обидві ортогональні клітини дозволяють) — 🥉.
- Відскок від стіни й «застрягання», коли перекриття з двох боків — 🥉 (розвʼязання перекриття, як у фізичних рушіях, але на сітці).
- Опора великого тіла: «падає, лише коли всі 9 клітин над ямами» — ☘️.
- Розвʼязувач BFS: стан = позиція + розмір + ящики + засипані ями — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `fill-hole` ↔ мушля в ямі; `multi-cell-size` ↔ тіло 3×3; `environment-death` ↔ падіння в яму; `reach-exit` ↔ ціль у стіні; `undo-unlimited`, `restart-level`; `sequential-levels`; `tutorial-window` ↔ текст між рівнями.
- **Нема** → пропозиції карток:
  - `+inflate-toggle` «Аватар перемикає розмір 1×1 ↔ 3×3 дією» · entities/state · 🌳 · слоти {sizes: [1, 3]}.
  - `+grow-push-ring` «Ріст розштовхує сусідів на 8 боків» · entities/interact · 🥉.
  - `+wall-recoil` (уже пропонована, `room-to-grow`) — тіло відскакує від стіни при рості.
  - `+size-push-limit` (уже пропонована, `scalebox`) — тут навпаки: велика рибка штовхає ширшим фронтом.
  - `+stuck-overlap` «Перекриття без виходу блокує рух» · entities/legality · 🌳.
  - `+float-over-hole` «Великий обʼєкт тримається над ямою, поки є опора» · entities/legality · ☘️.
  - `+ability-lock-cell` «Маркер рівня вимикає здібність» · game-logic/difficulty · ☘️.

## Пропозиції до словників
- Нових слів у реченнях не знадобилось: `shrink` (⏳, пара до `grow`) і `supported` уже є в словниках.
- `+card:inflate-toggle`, `+card:grow-push-ring`, `+card:stuck-overlap`, `+card:float-over-hole`, `+card:ability-lock-cell` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Pusherfish](https://galactical.itch.io/pusherfish) — «A block-pushing puzzle game about a tiny creature who doesn't stay tiny for long», LD56 Compo, теги PuzzleScript/Sokoban.
- [HTML-експорт гри](https://html-classic.itch.zone/html/11662437/Pusherfish/index.html) — сирець PuzzleScript: шари, правила росту/відскоку/застрягання/падіння, умова `some SmallPlayer on Goal`, 13 рівнів із повідомленнями керування.
- YouTube: пошук «Pusherfish puzzlescript gameplay».

## Непевне
- (?) Рік 2024 — LD56 проходив у жовтні 2024; дати на сторінці itch нема (коментарі «2 years ago»).
- (?) Точний порядок розвʼязання перекриттів при рості (вертикаль раніше за горизонталь, `random` у правилах зсуву) — з сирця; у грі «Movement resolution can be wacky» (коментар автора до рівня 12).
- (?) Чи мала рибка, що впала, дає окреме повідомлення про поразку — у сирці лише звук і зникнення.
