---
title: The Golem
slug: the-golem
aka: [Golem, Grandmaster, "The Golem: Level of the Day"]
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
year: 2020
platforms: [Windows, macOS, web]
links:
  - {kind: itch, url: "https://bateleur.itch.io/the-golem-level-of-the-day-january-1st-2019", best: true, note: "безкоштовний прототип у браузері (січень 2019, 32 рівні A1–D8); коментар автора: undo відкочує останній поштовх, а не крок"}
  - {kind: play, url: "https://html-classic.itch.zone/html/1213926/index.html", note: "Unity WebGL прототипу; текстури плиток, вікно інструкцій, рівні lvlA1–lvlD8"}
  - {kind: steam, url: "https://store.steampowered.com/app/1270390/", note: "реліз 10.09.2020; «Challenging block-pushing puzzles», 5 скріншотів фінальної гри"}
  - {kind: itch, url: "https://bateleur.itch.io/the-golem", note: "повна гра; коментар про hold-to-rewind"}
  - {kind: other, url: "https://steamcommunity.com/stats/1270390/achievements", note: "13 досягнень: зони Creation, Deletion, Descent, Prohibition, Momentum, Broadcast"}
  - {kind: other, url: "https://gamebrain.co/game/the-golem", note: "уривки відгуків: «objects that change shape when touching + or - blocks», кожен світ — нова механіка"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=The+Golem+Dom+Camus+puzzle", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, multi-cell-size, rewind, undo-step, restart-level, level-select, level-unlock, world-map, settings-window, end-screen, help-window, +polyomino-push, +clear-all-goal, +grow-on-tile, +shrink-on-tile, +undo-last-push, +step-run-speed, +zone-unlock-by-solves, +mechanic-per-zone, +solution-upload]
proposes: ["+effect:add_cell", "+effect:remove_cell", "+trigger:all_cleared", "+card:grow-on-tile", "+card:shrink-on-tile", "+card:undo-last-push", "+card:mechanic-per-zone"]
author: opus
date: 2026-11-23
---

# The Golem — маленький голем штовхає блоки-поліоміно по плитках «+» і «−», що додають і відрізають клітини: форму ключа треба виростити самому

## Суть
Складна покрокова Sokoban-гра Dom Camus (FastRam Design): маленький голем штовхає кольорові блоки з кількох клітин, а плитки підлоги «+» і «−» змінюють їхню форму. Мета кімнати в прототипі прямо названа: **погасити всі блимаючі плитки підлоги**. Без таймера, без дослідження й секретів; кожна зона додає одну нову механіку, і гравці хвалять, що розвʼязок — це дедукція цілі й «перекроювання» фігур, а не перебір.

## Поле і час
- Кімната — квадратна сітка зі стінами; у прототипі поле до 40×32, рівень займає ділянку всередині.
- Шари (за кодом прототипу): плитки, блоки, персонаж, рух, редактор.
- Хід = крок голема; поштовх рухає весь блок. Shift — біг (швидший рух, логіка та сама).
- Фінальна гра — 3D-вид згори; хаб-сад із дисками-пазлами, які голем обходить пішки (скріншот: пазл «TUNNEL», підпис «Expedition Logistics», «NOT DONE»).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Голем | player | — | рух 4 напрямки; штовхає блоки; біг з Shift |
| Стіна | static | — | непрохідна |
| Блок | object | колір; клітини, зʼєднані ребрами (поліоміно) | рухається цілим від поштовху будь-якої клітини |
| Плитка «+» | mark | блимає | зникає після дії; блок, що її торкнувся, отримує клітину (?) |
| Плитка «−» | mark | блимає | зникає після дії; клітина блока на ній зникає (?) |
| Плитка з обличчям голема | mark | блимає | третій тип «блимаючих плиток» прототипу; як гаситься — не перевірено (?) |
| Блок зі стрілками «вниз» | object | — | елемент зони Descent; поведінка не перевірена (?) |
| Сірий голем | object | — | зʼявляється в рівнях D прототипу разом із плитками-големами (?) |
| Смуга клітин «X» | zone | — | елемент зони Prohibition (скріншот); що забороняє — не перевірено (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(golem, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next_cell, wall)` → ТО `block`.
- КОЛИ `contact(golem, block)` → ЯКЩО `custom: «кожна клітина блока має вільну клітину попереду»` → ТО `push` (увесь блок), `move(golem, dir)`; інакше `block`.
- (?) КОЛИ `contact(block, block)` під час поштовху → ТО `push` ланцюгом (у коді прототипу — `recursiveAddPushable`).
- (?) КОЛИ `enter(block, plus_tile)` → ТО `custom: «блок отримує нову клітину»`, `set_cell(plus_tile, floor)` — зона Creation.
- (?) КОЛИ `enter(block, minus_tile)` → ТО `custom: «клітина блока на плитці зникає»`, `set_cell(minus_tile, floor)` — зона Deletion.
- (?) КОЛИ `contact(block, block)` → ЯКЩО `same(block, block, color)` → ТО `merge` (у коді — `isMergeable`, `joinableTiles`; Thinky Games: «merge and destroy blocks»).
- (?) Зона Momentum: КОЛИ `contact(golem, block)` → ТО `slide(block, dir)` до упору (скріншот зі шлейфом руху).
- КОЛИ `all_gone(flashing_tile)` → ТО `win` («PUZZLE COMPLETE / CONGRATULATIONS!»).
- КОЛИ `input(undo)` → ТО `undo(1)` до попереднього **поштовху** (кроки без поштовху оборотні й так); у повній грі — утримання = безперервне перемотування.
- КОЛИ `input(reset)` → ТО `restart`.
- КОЛИ `counter(solved_in_zone, >=, n)` → ТО `unlock(next_zone)` (досягнення «Unlocked Deletion / Descent / Prohibition / Momentum / Broadcast»).
- Перемога: усі блимаючі плитки погашено. · Поразки нема. · Рахунку нема (досягнення за зони).

## Керування і ввід
- WASD / стрілки — рух; утримання Shift — біг; Z — undo (у повній грі — утримання для перемотування); R — рестарт; Q — вихід; Esc — закрити вікно.
- Прототип: на мапі рівнів W/A/S/D — вибір пазла, Space — підтвердити.

## Вікна, меню, HUD
- `help-window` (прототип): «INSTRUCTIONS — Clear all flashing floor tiles: [+] [−] [голем]», список клавіш, Esc.
- `custom-window` «CONTROLS»: WASD, Shift to run, Z undo, R reset.
- `game-screen`: кімната, без HUD.
- `end-screen`: «PUZZLE COMPLETE — CONGRATULATIONS!».
- `level-select` (прототип): сітка мініатюр A1–D8, рядки E–H порожні; повна гра — `map-window`-хаб із дисками-пазлами й підказкою назви та статусу «NOT DONE».
- `settings-window` (Options): віконний режим (додано після релізу).
- Прототип: поле вводу імені й відправка розвʼязків на сервер (`uploadReplays`, `listSolutions`).

## Фічі поза полем
- Шість зон, кожна з власною механікою й розблокуванням: Creation → Deletion → Descent → Prohibition → Momentum → Broadcast; досягнення «X Master» за всі рівні зони і «Grandmaster» за все.
- Undo до останнього поштовху / hold-to-rewind; рестарт.
- Steam Cloud — прогрес; 13 досягнень.
- «Level of the Day» (січень 2019) — по одному безкоштовному рівню на день у браузері.
- Після релізу два рівні (Odyssey, Balance) змінено, щоб закрити непередбачені розвʼязки.

## Варіації й родичі
- Родичі: `push-slide/sokoban`, `push-slide/block-in-the-lock` (зліпити фігуру з квадратів), `thinky/stephens-sausage-roll` (складні «дедуктивні» Sokoban-пазли), `push-slide/kwirk` (блоки різних розмірів).
- Осі варіацій:
  - **форма блока**: фіксована (Sokoban, Kwirk) / змінна: «+» додає, «−» відрізає (The Golem);
  - **мета**: ящики на цілях / погасити всі плитки-події;
  - **undo**: до останнього кроку / до останнього поштовху / перемотування утриманням.

## Цікавинки для курсу
- Блок як множина клітин з ребрами-звʼязками; поштовх перевіряє весь фронт — 🌳.
- «+» / «−»: зміна форми поліоміно з перевіркою звʼязності після вирізання клітини — 🥉.
- Мета «усі плитки погашено» як лічильник подій, а не позицій — ☘️.
- Undo, що стрибає до останнього поштовху (кроки без поштовху пропускає) — 🌳.
- Злиття блоків одного кольору при дотику (обʼєднання множин клітин) — 🌳.
- Розвʼязувач для блоків змінної форми (стан — набір поліоміно + погашені плитки) — 🥇.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`; `push-object` + `multi-cell-size` ↔ блоки-поліоміно; `rewind` ↔ hold-to-rewind; `undo-step`, `restart-level`; `level-select`, `level-unlock`, `world-map` ↔ хаб і зони; `settings-window`, `end-screen`, `help-window`.
- **Нема** → пропозиції карток:
  - `+polyomino-push`, `+clear-all-goal`, `+step-run-speed` — уже пропоновані.
  - `+grow-on-tile` «Плитка додає клітину блоку, що на неї зайшов» · entities/interact · 🥉.
  - `+shrink-on-tile` «Плитка відрізає клітину блока» · entities/interact · 🌳.
  - `+undo-last-push` «Undo до останнього поштовху, не кроку» · game-logic/history · 🌳.
  - `+mechanic-per-zone`, `+zone-unlock-by-solves` — зона = одна нова механіка, відкривається кількістю розвʼязків · levels/progression · ☘️.
  - `+solution-upload` — прототип відправляє розвʼязки на сервер для аналізу.

## Пропозиції до словників
- `+effect:add_cell` — блок отримує клітину (форма росте).
- `+effect:remove_cell` — клітина блока зникає, решта лишається одним чи кількома блоками.
- `+trigger:all_cleared` — погашено всі плитки-події рівня (окремо від `all_gone` сутностей).
- `+card:grow-on-tile`, `+card:shrink-on-tile`, `+card:undo-last-push`, `+card:mechanic-per-zone` — див. «Мапа на каталог».

## Джерела
- ⭐ [The Golem: Level of the Day, 1 січня 2019](https://bateleur.itch.io/the-golem-level-of-the-day-january-1st-2019) — грається в браузері; коментар автора про undo «last push, not last move».
- [Unity WebGL прототипу](https://html-classic.itch.zone/html/1213926/index.html) — розпакував у скретчпаді: вікно INSTRUCTIONS («clear all flashing floor tiles» + / − / голем), CONTROLS, текстури плиток (блоки з ребрами, «+», «−», голем, блоки зі стрілками), 32 рівні A–D (A — лише «+», B — «−», C — стрілки, D — сірий голем і плитки-големи), імена методів (`pushFromDir`, `specialAddBlock`, `specialSubBlock`, `isMergeable`, `canFall`, `teleport`).
- [Steam](https://store.steampowered.com/app/1270390/) — опис, дата, Windows; 5 скріншотів (+/− плитки, хаб-сад, зона зі смугами «X», ковзний блок зі шлейфом, блок зі стрілкою).
- [itch.io: The Golem](https://bateleur.itch.io/the-golem) — Windows/macOS, коментар про hold-to-rewind.
- [Досягнення Steam](https://steamcommunity.com/stats/1270390/achievements) — назви зон і порядок розблокування.
- [Gamebrain](https://gamebrain.co/game/the-golem) — уривки відгуків про «+ / − blocks» і «each world introduces a new mechanic».

## Непевне
- (?) Точна дія «+» і «−»: відгук каже «change shape when touching + or − blocks», прототип — «clear flashing tiles»; куди саме виростає нова клітина і чи «торкнутись» означає зайти на плитку — не перевірено.
- (?) Плитка з обличчям голема, сірий голем, блоки зі стрілками (Descent), смуги «X» (Prohibition), Momentum і Broadcast — поведінку бачив лише на картинках і в назвах; Momentum як «ковзання до упору» — висновок зі скріншота.
- (?) Злиття блоків одного кольору — лише з імен методів і підпису Thinky Games.
- (?) Прототип 2019 (Unity, 2D) і реліз 2020 (3D) можуть відрізнятися правилами; кількість рівнів релізу невідома.
