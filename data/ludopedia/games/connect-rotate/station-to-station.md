---
title: Station to Station
slug: station-to-station
aka: []
family: connect-rotate
also: [build-sim]
klass: cursor
axes:
  field: free
  time: static
  opponent: none
  info: full
  random: none
  goal: state
year: 2023
platforms: [PC]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2272400/Station_to_Station/", best: true, note: "трейлер, опис: станції й колії, опційні виклики, stack-бонуси; Steam News — регіони, потяги-бонуси, режими Custom і Creative"}
  - {kind: other, url: "https://gamegrin.com/reviews/station-to-station-review", note: "огляд: усе коштує грошей, гроші лише за повні звʼязки, stack-бонус, картки на наступну покупку, Fund і Special челенджі"}
  - {kind: other, url: "https://www.impulsegamer.com/station-to-station-review", note: "огляд: станція лише біля ресурсу, до 4 ліній на станцію, колія за метр, мережа передає товари транзитом"}
  - {kind: other, url: "https://www.pixelbandits.org/2023/10/station-to-station-review/", note: "огляд: 6 регіонів по 5–6 сценаріїв, картки, вимкнення грошей, пісочниця"}
  - {kind: other, url: "https://fingerguns.net/games/2023/10/17/station-to-station-pc-review-all-aboaaaard/", note: "огляд: колію після зʼєднання не перенести, пагорби й мости дорогі, ланцюжки виробництва"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Station+to+Station+game+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [round-currency, connectivity-check, completion-detection, restart-level, sequential-levels, level-unlock, level-select, in-game-editor, level-exchange, game-screen, main-menu, settings-window, controls-remap, +production-chain, +stack-bonus, +one-shot-cost-card, +terrain-cost, +station-line-limit, +procedural-custom-level]
proposes: ["+effect:build_edge", "+trigger:chain_complete", "+cond:connected", "+feature:money-toggle", "+feature:photo-mode", "+card:production-chain", "+card:stack-bonus"]
author: opus
date: 2026-11-23
---

# Station to Station — постав станції біля будівель і зʼєднай їх коліями в ланцюжки виробництва в межах бюджету

## Суть
Затишний пазл-будівник у воксельному світі: на мапі стоять ферми, шахти, заводи й міста; біля них ставиш станції й прокладаєш між станціями колії так, щоб кожна будівля отримала те, що їй треба (зерно → млин → місто). Будівництво коштує грошей, гроші приходять лише за **повні** звʼязки, а одночасне зʼєднання кількох ресурсів однією лінією дає **stack-бонус**. Одноразові картки здешевлюють наступну покупку. Межа сімʼї: граф станцій у вільних координатах, не клітини; поряд із [mini-metro](mini-metro.md) і [train-valley](train-valley.md).

## Поле і час
- 3D воксельна мапа з рельєфом, водою, лісом; станції ставляться лише біля будівель-ресурсів, колія — лінія з кривими й ухилами, ціна — за метр (`field: free`; логічно — граф «станції + колії»).
- Час статичний: потяги їздять для краси, рахунок не залежить від часу (?).
- Рівень = сценарій у регіоні (біомі): 6 регіонів, 32 рівні на релізі, далі — нові регіони й малі рівні.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Будівля-ресурс (ферма, шахта, ліс, док) | source | продукт | дає продукт, коли зʼєднана мережею з тим, кому він потрібен |
| Будівля-переробник (млин, сталеварня, сироварня) | sink | входи → вихід | працює, коли зʼєднано всі входи |
| Місто | sink | кілька потреб | приймає кілька видів товарів; два міста — пасажирська лінія |
| Станція | object | ціна, до 4 ліній | ставиться лише біля будівлі |
| Колія | conduit (custom) | довжина, ухил, мости | ціна за метр; пагорби й мости дорожчі; після зʼєднання не переноситься |
| Непрохідні скелі | static | — | знімаються лише карткою TNT |
| Картка | supply | ефект | одноразова: дешевші рейки, мости, лісоруб, вищі виплати; діє на наступну покупку |
| Потяг (Heavy Freight, Luxury, Mountain…) | object | бонус | бонус за вантаж однієї колії, пасажирів, підйоми (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click, building)` → ЯКЩО `counter(money, >=, cost)` → ТО `place(station)`, `currency(-cost)`.
- КОЛИ `input(drag, station → station)` → ЯКЩО `custom: «у станцій < 4 ліній, ухил і кривизна в межах»` → ТО `custom: «прокласти колію»`, `currency(-length × terrain_price)`.
- КОЛИ `custom: «колія зʼєднала»` → ЯКЩО `connected(producer, consumer)` (транзитом через будь-які станції мережі) → ТО `currency(+payout)`, `custom: «місцевість оживає»`.
- КОЛИ `custom: «одна дія зʼєднала N ресурсів»` → ТО `multiplier(N)` — stack-бонус.
- КОЛИ `input(play_card)` → ТО `set_state(next_purchase, discount)`, `take(player, card)`.
- КОЛИ `custom: «усі будівлі рівня зʼєднано»` → ТО `win`, `window(end-screen)`; ЯКЩО `counter(money, >=, fund_goal)` → ТО `custom: «⭐ Fund Challenge»`.
- Перемога: усі будівлі в мережі. · Поразка: формально гроші скінчились (?) → рестарт. · Рахунок: гроші наприкінці + зірки челенджів.

## Керування і ввід
Миша: клік — станція, протяг між станціями — колія; картки з руки; повне перепризначення клавіш; камера обертається й зумиться (?).

## Вікна, меню, HUD
- `game-screen`: мапа; HUD — гроші, рука карток, цілі челенджів (?).
- `level-select` / `map-window` регіонів зі сценаріями; `end-screen` з виконаними зірками.
- `settings-window`: керування, глибина різкості; `custom-window` Photo mode (зум, фокус, слідувати за потягом).
- `editor-window` Creative Mode: пензлі рельєфу, біоми, стартові гроші, цілі, доступні картки й будівлі; публікація рівнів.

## Фічі поза полем
- `levels-sequential` + `level-unlock` по регіонах; опційні челенджі Fund і Special (без мостів, ≥ 3000 м колій тощо).
- `mode-sandbox` Custom Mode: процедурна мапа за параметрами (розмір, висота, ліс, seed, ціна рейок, макс. ухил і крива); вимкнути гроші.
- `level-editor` + `level-sharing` (Creative Mode, червень 2024); імпорт GLB-моделей як декорацій.
- `restart-level` будь-коли; undo — (?).

## Варіації й родичі
- Натхнення за Steam: [mini-metro](mini-metro.md), [train-valley](train-valley.md), Dorfromantik, Terra Nil, Islanders. Інші в корпусі: [transamerica](transamerica.md), [empire-builder](empire-builder.md) (ціна колії за рельєф).
- **Осі варіацій**: **поле** — гекс/клітини (TransAmerica) / вільні координати з рельєфом; **гроші** — нема / бюджет з виплатами за звʼязки; **що зʼєднуємо** — пари / ланцюжки з кількома входами.

## Цікавинки для курсу
- Граф станцій: перевірка «виробник і споживач в одній компоненті» BFS-ом — ☘️.
- Ланцюжок виробництва: переробник працює, коли зʼєднані всі входи (DAG залежностей) — 🌳.
- Stack-бонус: скільки нових пар зʼєднала одна дія (порівняти компоненти до/після) — 🌳.
- Картка-знижка на наступну покупку — ☘️.
- Ціна колії за рельєфом — найдешевший шлях Дейкстрою по сітці висот — 🥉.

## Мапа на каталог
- Є: `round-currency` ↔ бюджет; `connectivity-check` ↔ мережа; `completion-detection` ↔ усі будівлі; `restart-level`; `sequential-levels` + `level-unlock` + `level-select` ↔ регіони; `in-game-editor` + `level-exchange` ↔ Creative Mode; `game-screen`, `main-menu`, `settings-window`, `controls-remap`.
- **Нема** → пропозиції карток:
  - `+production-chain` «Ланцюжок виробництва: вузол працює, коли зʼєднані всі входи» · game-logic/economy · 🌳.
  - `+stack-bonus` «Бонус за кілька звʼязків однією дією» · game-logic/score · 🌳.
  - `+one-shot-cost-card` «Одноразова картка-знижка» · game-logic/economy · ☘️.
  - `+terrain-cost` «Ціна будівництва за рельєфом» · game-logic/economy · 🌳.
  - `+station-line-limit` «Ліміт ліній на вузол» · entities/legality · ☘️.
  - `+procedural-custom-level` «Генерація рівня за параметрами гравця» · levels/generation · 🥈.

## Пропозиції до словників
- `+effect:build_edge` — прокласти ребро графа між двома вузлами (колія, лінія метро).
- `+trigger:chain_complete` — ланцюжок виробництва отримав усі входи.
- `+cond:connected` ⏳ — підтверджується.
- `+feature:money-toggle` — вимкнути економіку й лишити чистий пазл.
- `+feature:photo-mode` — фоторежим із камерою й паузою.
- `+card:production-chain`, `+card:stack-bonus` — див. «Мапу».

## Джерела
- ⭐ [Steam: Station to Station](https://store.steampowered.com/app/2272400/Station_to_Station/) — опис, реліз 3.10.2023 (Galaxy Grove / Prismatika); Steam News: 6 регіонів, 32 рівні, потяги з бонусами, пасажири між містами, скелі й TNT, Custom/Creative Mode, Photo mode.
- [GameGrin](https://gamegrin.com/reviews/station-to-station-review) — гроші за повні звʼязки, stack-бонус, картки, Fund і Special челенджі.
- [Impulse Gamer](https://www.impulsegamer.com/station-to-station-review) — станції біля ресурсу, до 4 ліній, ціна за метр, транзит мережею.
- [Pixel Bandits](https://www.pixelbandits.org/2023/10/station-to-station-review/) — регіони, картки, вимкнення грошей, пісочниця.
- [Finger Guns](https://fingerguns.net/games/2023/10/17/station-to-station-pc-review-all-aboaaaard/) — колію не перенести, рельєф і мости, ланцюжок сироварні.

## Непевне
- (?) Як саме кладеться колія: протяг між станціями з автотрасою чи по точках; чи є undo / знесення.
- (?) Формула stack-бонусу й виплат; чи можна програти, коли гроші скінчились.
- (?) Чи впливають потяги й час на рахунок; склад HUD і керування камерою — не перевірено (відео й знімки не дивився).
