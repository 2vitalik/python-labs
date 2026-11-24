---
title: Lab Rat
slug: lab-rat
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
year: 2025
platforms: [Windows]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1304610/Lab_Rat/", best: true, note: "опис: 100+ просторових задач — рухати об'єкти, відводити лазери, керувати електрикою; ШІ-наглядач, опитування, аналітика з реальних даних гравців"}
  - {kind: other, url: "https://indiecator.org/2021/07/08/lab-rat-first-impressions/", note: "враження з бети 2021: куб на кнопки в сітковій камері, заряди на гранях куба, удар струмом, лазер заряджає гравця"}
  - {kind: other, url: "https://store.epicgames.com/p/lab-rat-d2b044", note: "сторінка Epic Games Store"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Lab+Rat+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 30
mechanics: [move-4dir, keyboard-controls, push-object, pull-object, all-on-targets, beam-tracing, orientation-state, undo-unlimited, rewind, restart-level, level-select, leaderboard, profile-stats, controls-remap, save-multi-slot, achievements-window, +charge-match-grab, +laser-charges-player, +drag-sideways, +stack-climb, +ai-narrator, +player-survey, +live-player-analytics, +hub-world]
proposes: ["+cond:charge_match", "+card:charge-match-grab", "+card:ai-narrator", "+feature:player-survey"]
author: opus
date: 2026-11-23
---

# Lab Rat — сітковий Sokoban з кубами, зарядами й лазерами під глузування ШІ-наглядача

## Суть
Сатирична 3D-головоломка Chump Squad (режисерка Gwen Frey, пазли Lucas Le Slo; видавець Klei, 2025): «піддослідна» проходить 100+ камер на сітці, ставлячи блоки на клітини-цілі. Блоки можна не лише штовхати, а й тягти, волочити вбік і вилазити на них; грані куба мають заряди, і взятися за грань можна лише з тим самим зарядом, що в гравця, — інакше б'є струмом. Лазери не вбивають, а перезаряджають гравця, тож маршрут крізь промені — частина розвʼязку. Між камерами ШІ-наглядач коментує, опитує й показує «аналітику» з реальних даних гравців.

## Поле і час
- Камери — квадратна сітка в 3D-сцені («grid-based chamber»); блоки можуть ставати сходинками, тож є висота (?).
- Шари: підлога / цілі / кнопки → блоки → гравець → промені лазерів.
- Хід = дія гравця (крок, поштовх, тягнення) — пазли покрокові, «stepwise» (Thinky Games) (?).
- Хаб-«село», Old Labs з вибором рівнів, тири I–IV, окремі камери з порталами й трубою, бос-павук, «combat simulator» (з патчноутів).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гравець (піддослідна) | player | заряд | ходить сіткою; штовхає, тягне, волочить вбік, вилазить на блоки (?) |
| Куб / блок | object | заряди на 4 гранях; орієнтація | рухається від дій гравця; може повертатись (кольорові позначки граней) |
| Клітина-ціль / кнопка | zone | — | на ній має стояти блок |
| Лазерна гармата | hazard | заряд | промінь заряджає гравця своїм зарядом, не вбиває |
| Ворота камери | gate | зачинено / відчинено | відчиняються після розвʼязку (бос-рівень) |
| Портал і труба | static | — | окремі камери (з патчноутів) (?) |
| ШІ-наглядач (S.A.R.A.) | neutral | — | коментує, ставить питання, складає профіль гравця |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `contact(player, cube)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(grab)` → ЯКЩО `same(player, cube_side, charge)` → ТО `custom: «взятись за грань»`; інакше `custom: «удар струмом»`, `block`.
- КОЛИ `input(dir)` (тримає грань) → ЯКЩО `free(cell)` → ТО `pull(cube)` або `custom: «волочити куб убік»` (?).
- КОЛИ `input(dir)` → ЯКЩО `occupied(next_cell, cube)` і `custom: «висота блока 1»` → ТО `custom: «вилізти на блок»` (?).
- КОЛИ `line_of_sight(laser, player)` → ТО `set_state(player, charge = laser_charge)`.
- КОЛИ `all_on(cube, target)` → ТО `custom: «камера розвʼязана, ворота відчиняються»`, `win`; кожне поставлення на ціль — `sound(correct | incorrect)`.
- КОЛИ `level_end` → ТО `message(коментар ШІ)`, `window(custom-window: опитування)` (?).
- КОЛИ `input(undo)` → ТО `undo(1)` (зі звуком перемотки); КОЛИ `input(reset)` → ТО `restart`.
- Перемога: усі блоки на цілях / кнопках. · Поразки нема: удар струмом лише зупиняє дію. · Рахунок: таблиця часу в окремих камерах (Tier 1, Level 3 — з мілісекундами).

## Керування і ввід
- Клавіатура (перепризначення з v1.4.0) або контролер (Full controller support).
- Рух, взятись / відпустити грань, undo, reset (призначення клавіш — ?).

## Вікна, меню, HUD
- `main-menu` (?) → `save-slots` (кілька слотів збереження).
- `map-window` / хаб: «село» і Old Labs з `level-select` (кнопка виходу).
- `game-screen`: камера; HUD — позначки зарядів (кольори + символи для дальтоніків) (?).
- `custom-window` — опитування / poll response screen після камер.
- `stats-window` — «tester profile»: риси гравця, «Time Not Solving».
- `leaderboard` — час окремих камер.
- `settings-window`: роздільність і режим екрана, субтитри, гучність ambient SFX, вимкнути музику з авторськими правами, клавіші, кольорові позначки.

## Фічі поза полем
- `hub-world` (село, Old Labs), тири I–IV, бос-рівень.
- `undo` з перемоткою, `restart-level`.
- `save-slots`, `stats` (профіль тестувальника), `leaderboard-online` (?), `achievements`.
- Сатирична «аналітика» з реальними даними гравців і опитування — частина сюжету.
- `colorblind-palette`, `remap-controls`, `localization` (13 мов, повна озвучка англійською).

## Варіації й родичі
- Родичі: `sokoban`, `pipe-push-paradise` і `hiding-spot` (Corey Martin, сітковий Sokoban у 3D), Kine (попередня гра Gwen Frey), Portal-подібна оповідь «ШІ-наглядач».
- Осі варіацій:
  - **дії з блоком**: лише штовхати (Sokoban) / штовхати й тягти / ще й волочити вбік і вилазити (Lab Rat);
  - **дозвіл на дію**: завжди / за збігом заряду гравця й грані (Lab Rat);
  - **лазер**: вбиває / блокує / перезаряджає гравця (Lab Rat).

## Цікавинки для курсу
- Заряди на гранях куба й перевірка збігу з зарядом гравця перед захопленням — 🌳.
- Орієнтація куба: які заряди на яких гранях після повороту — 🥉 (`orientation-state`).
- Лазер як трасування променя, що змінює стан гравця, а не вбиває — 🌳.
- Набір дій «штовхнути / тягти / волочити вбік» над одним обʼєктом — 🌳.
- ШІ-коментатор, що реагує на метрики гравця (ходи, час, undo) і опитування — 🥉.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`, `pull-object`; `all-on-targets` ↔ блоки на цілях; `beam-tracing` ↔ лазери; `orientation-state` ↔ грані куба; `undo-unlimited` + `rewind` ↔ undo з перемоткою; `restart-level`; `level-select`; `leaderboard`; `profile-stats` ↔ профіль тестувальника; `controls-remap`; `save-multi-slot`; `achievements-window`.
- **Нема** → пропозиції карток:
  - `+charge-match-grab` «Взятись за обʼєкт можна лише зі збігом заряду» · entities/legality · 🌳 · слот {charges: n}.
  - `+laser-charges-player` «Промінь змінює стан гравця замість шкоди» · entities/interact · 🌳.
  - `+drag-sideways`, `+stack-climb` (уже пропонована) — інші дії з блоком.
  - `+ai-narrator` «Коментатор, що реагує на метрики гравця» · interface/hud · 🥉; `+player-survey`, `+live-player-analytics`, `+hub-world`.

## Пропозиції до словників
- `+cond:charge_match` — заряд гравця збігається із зарядом грані, за яку він береться.
- `+card:charge-match-grab` · `+card:ai-narrator` — див. «Мапа на каталог».
- `+feature:player-survey` — опитування гравця між рівнями, відповіді впливають на коментарі й профіль.

## Джерела
- ⭐ [Steam: Lab Rat](https://store.steampowered.com/app/1304610/Lab_Rat/) — опис, команда, 100+ задач; Steam News: патчі 1.3.0–1.4.2 (цілі для блоків, поворот блоків і позначки для дальтоніків, undo/reset, перемотка, ворота боса-павука, село, Old Labs, тири, портали, таблиця часу, профіль тестувальника, опитування, перепризначення клавіш, 13 мов).
- [Indiecator: перші враження (2021)](https://indiecator.org/2021/07/08/lab-rat-first-impressions/) — куб на кнопки в сітковій камері, 4 грані із зарядами, «you'll end up getting zapped», лазер заряджає гравця, S.A.R.A. і питання.
- Thinky Games (огляд — сторінка віддає 403; бачив лише сніпет у пошуку) — «push the crates on the grid, but also pull them, drag them sideways, and climb on them», пазли покрокові.
- [Epic Games Store](https://store.epicgames.com/p/lab-rat-d2b044) — ще одна крамниця.
- YouTube: пошук «Lab Rat gameplay».

## Непевне
- (?) Тягнення, волочіння вбік і вилазіння на блоки — лише зі сніпета Thinky Games, сторінку не відкрив.
- (?) Як саме працює заряд після удару струмом і чи змінюється заряд гравця ще чимось, крім лазерів; «electricity» з опису може бути окремою механікою (дроти, провідність).
- (?) Покроковість: бета 2021 і «stepwise»-пазли кажуть так, але є таблиця часу з мілісекундами — час іде, хоч і не впливає на правила.
- (?) Призначення «combat simulator», «MVH characters», порталів і труби — з патчноутів, без опису.
- (?) Платформи: на Steam лише Windows; Xbox анонсували у 2021, вихід на Xbox не перевірив.
