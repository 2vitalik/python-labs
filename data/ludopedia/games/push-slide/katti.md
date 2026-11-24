---
title: Katti
slug: katti
aka: []
family: push-slide
also: [connect-rotate]
klass: hybrid
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2023
platforms: [web, Windows]
links:
  - {kind: itch, url: "https://kultisti.itch.io/katti", best: true, note: "грати в браузері; опис «move around, shift the world / make yourself a new path home», 20+ пазлів, лише миша"}
  - {kind: play, url: "https://html-classic.itch.zone/html/8911441/index.html", note: "HTML5-збірка GameMaker (Slideon.js): назви об'єктів, рівнів і діалогів"}
  - {kind: other, url: "https://www.bontegames.com/2023/10/katti-browser.html?m=1", note: "Bart Bonte, 16.10.2023: 20+ рівнів; коментарі — 25 рівнів, B-side, «утримати, щоб повернути»"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Katti+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [cell-click, path-drawing, path-preview, pipe-connectors, tile-rotate, button-toggle, undo-step, restart-level, level-select, level-unlock, save-progress, tutorial-window, settings-window, sound-effects, background-music, +sliding-tile-board, +auto-pathfind-command, +hold-all-switches, +fixed-tile, +path-through-empty-slots, +b-side-levels, +story-chapters, +mouse-only]
proposes: ["+cond:ports_match", "+card:path-through-empty-slots", "+feature:b-side-levels"]
author: opus
date: 2026-11-23
---

# Katti — пересувай і повертай плитки-доріжки, щоб кіт дострибав до своєї коробки

## Суть
Маленька мишача головоломка Kultisti (GameMaker, жовтень 2023): поле 3×3–4×4 з плиток-доріжок і порожніх місць, кіт стоїть на одній плитці, його коробка — на іншій. Гравець робить дві речі: пересуває рухомі плитки в порожні місця (і повертає особливі плитки на 90°), а тоді веде кота доріжкою з плитки на плитку, де виходи сусідніх плиток дивляться один на одного. Пізніше з'являються кнопки на плитках: коробка відчиняється, лише коли всі кнопки ввімкнені, а кіт, проходячи по кнопці, перемикає її. Між рівнями — комікс-діалоги з відьмами Dusk і Eclipse.

## Поле і час
- Квадратна сітка місць (крок 24 px у сирці); частина місць зайнята плитками, частина порожня; гравці згадують поля «3x3 or 4x4».
- Шари: місце (порожнє / зайняте) → плитка (доріжка з виходами U/D/L/R, кнопка, коробка) → кіт.
- Хід = одна дія гравця: переїзд плитки, поворот, прохід кота; поки кіт іде або плитка їде, нові дії не приймаються (undo теж) — `time: turn`.
- Камера статична, видно все поле.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Кіт | player | — | ходить ланцюжком плиток зі зустрічними виходами; підстрибує з плитки на плитку |
| Плитка-доріжка | tile | виходи: будь-яка підмножина U/D/L/R (тупик, пряма, кут, Т, хрест) | рухома: їде в досяжне порожнє місце |
| Нерухома плитка (`_NO`) | static | виходи як у доріжки | не пересувається |
| Поворотна плитка (`_R`) | tile | виходи | повертається на 90° (ПКМ або утримання ЛКМ) |
| Плитка без доріжки (Normal) | object | рухома / нерухома | перешкода-«стіна»; рухому можна відсунути |
| Кнопка на плитці (`_butt`) | switch | увімкнена / вимкнена | кіт, що ступив, перемикає її; може стартувати ввімкненою |
| Коробка (дім кота) | gate | відчинена / зачинена | зачинена, доки є вимкнена кнопка; їде разом зі своєю плиткою |
| Порожнє місце | zone | — | сюди можна перевезти рухому плитку |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag_path)` (від плитки кота по сусідніх) → ЯКЩО `custom: «у кожної пари сусідніх плиток зустрічні виходи»` → ТО `custom: «шлях малюється стрілками»`; відпустив — `move(cat, path)` по плитці за раз.
- КОЛИ `input(click, tile)` (кіт стоїть) → ЯКЩО `path_exists(cat, tile)` (через зустрічні виходи) → ТО `move(cat, tile)` найкоротшим шляхом (?).
- КОЛИ `enter(cat, button_tile)` → ТО `set_state(button, toggle)` (увімк ↔ вимк).
- КОЛИ `counter(buttons_on, =, all)` → ТО `set_state(box, open)`; інакше `set_state(box, closed)`.
- КОЛИ `enter(cat, box_tile)` → ЯКЩО `state(box, open)` → ТО `win`, `next_level` (кіт стрибає в коробку).
- КОЛИ `input(click, tile)` → ЯКЩО `custom: «плитка рухома»` і `not occupied(tile, cat)` → ТО `set_state(tile, selected)`, `custom: «підсвітити досяжні порожні місця»`.
- КОЛИ `input(click, empty_slot)` → ЯКЩО `state(tile, selected)` і `path_exists(tile, empty_slot)` (ланцюжком порожніх місць, сусідство 4) → ТО `move(tile, empty_slot)` клітинка за клітинкою; плитка з коробкою везе коробку.
- КОЛИ `input(right_click | hold_lmb, rot_tile)` (утримання ≈ 0,66 с) → ЯКЩО `not occupied(rot_tile, cat)` → ТО `rotate(rot_tile, 90)`; на плитці кіт → `block` (плитка лише здригається, кіт підскакує).
- КОЛИ `input(undo_button)` → ЯКЩО `custom: «кіт не йде, плитка не їде»` → ТО `undo(1)` (зі станом кнопок).
- КОЛИ `input(restart_button)` → ТО `restart`; КОЛИ `input(home_button)` → ТО `window(level-select)`; КОЛИ `input(esc)` → ТО `window(main-menu)`.
- Перемога: кіт у відчиненій коробці. · Поразки нема. · Рахунку нема.

## Керування і ввід
- Лише миша. ЛКМ: провести шлях кота по плитках, клікнути плитку й місце для переїзду. ПКМ або утримання ЛКМ — поворот поворотної плитки.
- Екранні кнопки: undo, restart, home. Esc — у головне меню (гравець скаржився, що Esc «одразу перезапустив гру»).

## Вікна, меню, HUD
- `splash-screen` — лого Kultisti.
- `main-menu`: Play · Settings · Exit (об'єкти `oBtn_PLAY / SETTINGS / EXIT`).
- `custom-window` — вибір сторони: «диски» A side / B side (?).
- `level-select` — мапа плиток-рівнів, по якій ходить кіт (`oLevelSelect`, `oLevelTile`, власний пошук шляху) (?).
- `game-screen`: поле, назва рівня (`oLevelName`: BEGINNING, TWO BLOCKS, ELEVATOR…), кнопки undo / restart / home; `path-preview` — стрілки шляху кота.
- `dialogue-window` — комікс-діалоги між рівнями й кінцівки (`rCUT1–6`, `rEnding`), «click to continue»; клік під час репліки показує її цілком.
- `settings-window`: WINDOW SIZE, SOUND EFFECTS (і музика (?)).
- Переходи: splash → main-menu → level-select → game-screen → (кіт у коробці) наступний рівень / катсцена → … → кінцівка → B side.

## Фічі поза полем
- `levels-sequential` + `level-unlock`: A side — 25 рівнів (BEGINNING … THE FINAL PUZZLE), B side — 14 (USELESS … THE FINAL MESS) після вступу «B SIDE!».
- `tutorial` інтерактивний (кімнати `rTuto_*`, окремий урок повороту); `undo`, `restart-level`.
- `save-progress` — збереження відкритих рівнів і налаштувань (`scr_SAVELEVEL`, `scr_SAVESETTINGS`).
- Секрети (`oSecret1–9`, гравці питають про «secret button») (?).
- Сюжет: кіт Mr. Furmoon, відьми Dusk і Eclipse, банка суничного варення.

## Варіації й родичі
- Родичі: `sliding-tile-permutation` / пʼятнашки (плитки в порожні місця), `connect-rotate/pipe-mania` (плитки з виходами), Bonte-подібні міні-пазли; `adventures-of-lolo` (вихід відчиняється після умови).
- Осі варіацій:
  - **як рухається плитка**: на сусіднє порожнє (пʼятнашки) / у будь-яке досяжне порожнє ланцюжком (Katti) / ковзанням до упору;
  - **статус плитки**: рухома / нерухома / поворотна;
  - **хто йде шляхом**: ніхто, лише перевірка звʼязності (Pipe Mania) / аватар, якого ведуть (Katti);
  - **умова виходу**: дійти / дійти після «усі кнопки ввімкнені» (перемикач, а не натиск).

## Цікавинки для курсу
- Плитки з виходами U/D/L/R і перевірка «зустрічні виходи» для кроку кота — ☘️.
- Малювання шляху drag-ом по сусідніх плитках з відкатом — 🌳.
- Переїзд плитки в будь-яке досяжне порожнє місце: BFS по порожніх і анімація по шляху — 🥉.
- Поворот плитки на 90° з перестановкою виходів (бітова маска UDLR) — ☘️.
- Кнопки-перемикачі й коробка, що відчиняється лише коли всі ввімкнені, з урахуванням в undo — 🌳.
- Розвʼязувач рівня: стан = розстановка плиток + повороти + кнопки + кіт — 🥇.

## Мапа на каталог
- Є: `cell-click`; `path-drawing` ↔ шлях кота drag-ом; `path-preview` ↔ стрілки; `pipe-connectors` ↔ плитки з виходами; `tile-rotate` ↔ поворотні плитки; `button-toggle` ↔ кнопки; `undo-step`, `restart-level`; `level-select`, `level-unlock`; `save-progress`; `tutorial-window`; `settings-window`; `sound-effects`, `background-music`.
- **Нема** → пропозиції карток:
  - `+sliding-tile-board` (уже пропонована) — поле з порожніх місць і плиток.
  - `+path-through-empty-slots` «Плитка їде в будь-яке досяжне порожнє місце ланцюжком порожніх» · entities/move · 🥉 · слот {neighborhood: 4}.
  - `+auto-pathfind-command` (уже пропонована) — клік по плитці, кіт іде сам.
  - `+hold-all-switches` (уже пропонована) — вихід відчинений, лише коли всі кнопки ввімкнені.
  - `+fixed-tile` «Нерухома плитка серед рухомих» · entities/legality · ☘️.
  - `+b-side-levels` «Друга, складніша серія рівнів після кінцівки» · levels/progression · ☘️; `+story-chapters`, `+mouse-only`.

## Пропозиції до словників
- `+cond:ports_match` — у двох сусідніх плиток виходи дивляться один на одного (Katti, Pipe Mania, Net).
- `+card:path-through-empty-slots` — див. «Мапа на каталог».
- `+feature:b-side-levels` — друга серія рівнів після проходження (B side).

## Джерела
- ⭐ [itch.io: Katti](https://kultisti.itch.io/katti) — опис, «20+ tiny puzzles», лише миша, GameMaker, web + Windows, devlog «bugfixes 1.1» (17.10.2023); коментарі: «platforms you can move+spin», кнопки, «3x3 or 4x4», undo, Esc, B-side.
- [HTML5-збірка](https://html-classic.itch.zone/html/8911441/index.html) — `Slideon.js`: об'єкти `oBlock_T_<UDLR>[_NO|_R][_butt]`, `oBox`/`oBox_closed`, `oButtonUndo/Restart/Home`, `oPathFindingCheck`, `oMoveSelector`; перемикання кнопки котом; поворот ПКМ або утриманням 0,66 с; назви 40 рівнів; діалоги.
- [Bonte Games: Katti](https://www.bontegames.com/2023/10/katti-browser.html?m=1) — анонс 16.10.2023; коментарі: 25 рівнів, «hold for a bit to turn», B-side.
- YouTube: пошук «Katti gameplay».

## Непевне
- (?) Клік по плитці, щоб кіт пішов сам, — з назви `oPathFindingCheck`; чи працює і клік, і drag — не перевірив у грі.
- (?) Наведення на рухому плитку показує стрілку напрямку (`oArrow`) — можливо, є й переїзд на 1 клітину без вибору місця.
- (?) Вибір сторони дисками A/B і мапа рівнів, по якій ходить кіт, — з назв об'єктів (`oSideDisk_A/B`, `oLevelSelect_Cat`).
- (?) Напрям повороту (за чи проти годинникової) і глибина undo.
- (?) Що відкривають секрети `oSecret1–9`.
