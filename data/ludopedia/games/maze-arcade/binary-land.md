---
title: Binary Land
slug: binary-land
aka: [binarY·land, バイナリィランド]
family: maze-arcade
also: []
klass: avatar
axes:
  field: square
  time: realtime
  opponent: ai
  info: full
  random: runtime
  goal: state
year: 1983
platforms: [PC-8801, FM-7, PC-6001mkII, MZ-2200, MZ-5500, Sharp X1, MSX (1984), Famicom (1985), i-appli (2001), GBA (2005), Wii VC (2011), 3DS VC (2013)]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Binary_Land", note: "два пінгвіни дзеркально, стіна посередині, сітка 10×15, спільна клітина з серцем, павутиння, спрей, таймер, топ-5"}
  - {kind: other, url: "https://www.nintendo.co.jp/data/software/manual/TDAJ.pdf", note: "офіційний електронний мануал 3DS VC: керування, правило дзеркала, три види «міс», екран, обʼєкти з очками, бонусний раунд, топ-5"}
  - {kind: wiki, url: "https://ja.wikipedia.org/wiki/バイナリィランド", note: "99 стадій і цикл, птах міняє місцями, карта-кит, спецпанелі зі спрею, курча-помічник, версії"}
  - {kind: play, url: "https://oldgames.games/games/binary-land-nes", best: true, note: "Binary Land для NES у браузері"}
stage: v1
coverage: 70
mechanics: [move-4dir, impassable-cells, random-walk, touch-death, player-death, time-out, time-bonus, event-points, item-pickup, temporary-modes, cell-transform, sequential-levels, character-select, game-pause, score-records, game-screen, end-screen, background-music, +mirrored-twin-control, +simultaneous-goal, +trap-control-handoff, +avatar-swap-hazard, +short-spray, +bonus-round-rescue]
proposes: ["+axis:actors=mirrored-pair", "+card:mirrored-twin-control", "+card:simultaneous-goal", "+card:trap-control-handoff", "+card:avatar-swap-hazard", "+card:short-spray", "+window:bonus-round", "+window:name-entry"]
author: opus
date: 2026-11-09
---

# Binary Land — два пінгвіни в дзеркальному лабіринті: ліво-право навпаки, зійтись біля серця одночасно

## Суть
Гравець одним джойстиком керує двома пінгвінами — Гріном і Мароном, які стоять по різні боки вертикальної стіни. Вгору-вниз вони йдуть однаково, а ліворуч-праворуч — **дзеркально**, тож вирівнювати їх доводиться, упираючи одного в стіну свого лабіринту, поки другий іде. Мета раунду — щоб обидва **одночасно** дісталися клітини з серцем у клітці вгорі посередині. Павутиння зупиняє одного пінгвіна, і тоді рухається лише другий; вільний пінгвін може спреєм зняти павутиння з напарника або вбити павука.

## Поле і час
- Сітка 10×15 клітин (EN-вікі), поділена вертикальною стіною на дві половини; у кожній — свій лабіринт, навмисно несиметричний.
- Єдина клітина, доступна обом, — верхня центральна, з кліткою-серцем.
- Real-time з таймером раунду; до очок додається залишок часу з відкиданням двох останніх цифр.
- 99 стадій, після 99-ї — знову з першої без фіналу (JA-вікі; EN-вікі каже про цикл після 17-ї — див. «Непевне»).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Грін (хлопчик) | player | обраний або другий | обраний іде туди, куди натиснуто |
| Марон (дівчинка) | player | обраний або другий | другий іде вгору/вниз так само, ліворуч/праворуч — навпаки |
| Стіна лабіринту | static | — | непрохідна; упор одного пінгвіна не зупиняє другого |
| Центральна стіна | static | — | розділяє половини |
| Клітка з серцем | static | верх посередині | обидва одночасно → раунд пройдено |
| Павутиння | hazard | знімається спреєм: 100 | дотик → пінгвін застряг |
| Павук | enemy | убивається спреєм: 200 | рухається випадково; дотик → міс |
| Вогняна куля | enemy | спрей не діє | дотик → міс; знищується лише в стані невразливості |
| Птах | neutral | невразливий | летить через екран; дотик → пінгвіни міняються місцями |
| Бонус (торт, парасолька, арфа, туз черв, …) | pickup | 500 / 1000 / 2000 / 5000 | зʼявляється час від часу |
| Карта-кит | pickup | — | тимчасова невразливість і швидкість (JA-вікі) |
| Спецпанель (свічка, планета, скрипка, пінгвін) | pickup | 1000 / 3000 / 5000 / +1 життя | зʼявляється, якщо обприскати певну перешкоду (JA-вікі) |
| Курча | ally | невразливе | збирає предмети, знищує птахів і кулі, ходить випадково (JA-вікі) |
| Спрей | projectile | короткий | летить у бік погляду; знімає павутиння, вбиває павука |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(up|down)` → ТО `move(selected, dir)` і `move(other, dir)`, кожен ЯКЩО `free(next_cell)` — інакше `block` лише для того, хто вперся.
- КОЛИ `input(left|right)` → ТО `move(selected, dir)` і `mirror_input` для другого: `move(other, opposite dir)`; упор одного не зупиняє другого.
- КОЛИ `contact(penguin, web)` → ТО `set_state(penguin, stuck)`; далі рухається лише другий пінгвін.
- КОЛИ `contact(spray, web)` → ТО `disappear(web)`, `score(100)`; ЯКЩО `state(penguin, stuck)` у цій клітині → ТО `clear_state(penguin, stuck)` — керування знову парне.
- КОЛИ `contact(spray, spider)` → ТО `disappear(spider)`, `score(200)`.
- КОЛИ `contact(spray, fireball)` або `contact(spray, bird)` → ТО `custom: «без ефекту»`.
- КОЛИ `state_on(penguin, stuck)` → ЯКЩО `state(gurin, stuck)` and `state(malon, stuck)` → ТО `lives(-1)` (міс).
- КОЛИ `contact(penguin, spider)` або `contact(penguin, fireball)` → ЯКЩО `not state(penguin, invincible)` → ТО `lives(-1)`.
- КОЛИ `contact(penguin, bird)` → ТО `swap(gurin, malon)`.
- КОЛИ `contact(penguin, bonus)` → ТО `disappear(bonus)`, `score(n)` (500 / 1000 / 2000 / 5000).
- КОЛИ `contact(penguin, whale_card)` → ТО `set_state(penguin, invincible, dur)`, `speed(penguin, +1)`.
- КОЛИ `contact(penguin, fireball)` → ЯКЩО `state(penguin, invincible)` → ТО `disappear(fireball)`.
- КОЛИ `contact(spray, special_obstacle)` → ТО `transform(special_obstacle, panel)`; КОЛИ `contact(penguin, panel)` → ТО `score(n)` або `lives(+1)`.
- КОЛИ `custom: «умова виклику курчати»` → ТО `spawn(chick)`; КОЛИ `contact(chick, bird|fireball)` → ТО `disappear(bird|fireball)`.
- КОЛИ `rng(p)` → ТО `move(spider|fireball, rng_dir)` (вороги блукають випадково).
- КОЛИ `all_on(penguin, heart_cage)` (одночасно) → ТО `score(time_left)`, `next_level`.
- КОЛИ `counter(time_left, ==, 0)` → ЯКЩО `not mode(bonus_round)` → ТО `lives(-1)`.
- КОЛИ `counter(lives, ==, 0)` (міс при останньому) → ТО `game_over`, ЯКЩО рекорд — `window(name-entry)`.
- Бонусний раунд (кожні кілька раундів): КОЛИ `level_start` → ТО `set_state(one_penguin, stuck)`; КОЛИ `picked(penguin, bonus_item)` → ТО `score(800)`; КОЛИ `all_on(penguin, heart_cage)` → ЯКЩО `all_gone(bonus_item)` → ТО `score(50000)`; КОЛИ `counter(time_left, ==, 0)` → ТО `next_level` без міса.
- Перемога: окремого фіналу нема — стадії по колу. Поразка: обидва в павутинні, дотик павука чи кулі, кінець часу; життя скінчились → кінець. Рахунок: павутиння 100, павук 200, бонуси 500–5000, спецпанелі 1000–5000, залишок часу, бонусний раунд 800 за предмет і 50000 за все.

## Керування і ввід
- Хрестовина — рух (обраний пінгвін — як натиснуто, другий — дзеркально по горизонталі); A або B — спрей; Start — пауза.
- На титулі гравець обирає, ким керувати «прямо» — Гріном чи Мароном.
- Коли один пінгвін застряг, хрестовина рухає лише другого.

## Вікна, меню, HUD
- `main-menu` (титул) → `character-select` — вибір Гріна або Марона.
- `game-screen` — два лабіринти поруч; HUD: `score`, залишок часу (`timer-countdown`), номер раунду (`level-number`), запас життів (`lives`).
- `bonus-round` — раунд з одним пінгвіном у павутинні від старту, предметами по 800 і без міса за час.
- `pause-menu` — пауза кнопкою Start.
- `name-entry` (Best 5) — після кінця гри, якщо очки в топ-5: курсор, перебір літер угору/вниз, реєстрація; за бездіяльності реєструється сам; таблиця стирається з вимкненням живлення.
- Переходи: титул → вибір персонажа → раунд → (обидва біля серця) наступний раунд, кожні кілька — бонусний → (життя скінчились) топ-5 → титул.

## Фічі поза полем
- `leaderboard-local` — топ-5 на сесію (до вимкнення).
- Музика: Ерік Саті «Je te veux» під час раунду, «Ода до радості» Бетховена при зустрічі пінгвінів.
- 3DS VC: призупинення зі збереженням стану й «повний бекап» в один слот (функції VC, не оригіналу); перемикання контролера 1P/2P.

## Варіації й родичі
- PC-версії (1983) і MSX (1984): замість пінгвінів — хлопчик і дівчинка, механіка та сама; Famicom (1985) — пінгвіни, 99 стадій; мобільні римейки 2001–2005, GBA-збірка 2005, Virtual Console 2011/2013.
- [Libble Rabble](libble-rabble.md) — два підконтрольні разом, але двома джойстиками і з мотузкою; [Kwirk](../push-slide/kwirk.md) — кілька аватарів з перемиканням; [Pac-Man](pac-man.md) — однекранний лабіринт із ворогами.
- **Осі варіацій** звʼязку двох аватарів: незалежні з перемиканням (Kwirk) / одночасні однакові / **дзеркальні по одній осі** (Binary Land) / звʼязані мотузкою (Libble Rabble); мета пари — кожен до своєї цілі / зустрітись в одній клітині одночасно; пастка — вбиває / вимикає одного, керування переходить до другого.

## Цікавинки для курсу
- Дзеркальне керування двома аватарами з незалежним упором у стіни — 🥉 (один ввід → два ходи з окремою перевіркою `free`).
- Мета «обидва в цілі одночасно» — 🌳.
- Павутиння вимикає одного аватара, і керування переходить до другого, доки той не визволить — 🌳.
- Птах міняє аватарів місцями — ☘️.
- Спрей перетворює певні перешкоди на бонус-панелі — ☘️.
- Розвʼязувач раунду: BFS по парах позицій (до (10×15)² станів) з урахуванням дзеркала й упорів — 🥇.

## Мапа на каталог
- Є: `move-4dir` · `impassable-cells` · `random-walk` ↔ павуки й кулі · `touch-death` + `player-death` ↔ міс · `time-out` + `time-bonus` ↔ таймер і залишок часу в очки · `event-points` · `item-pickup` · `temporary-modes` ↔ карта-кит · `cell-transform` ↔ перешкода → спецпанель · `sequential-levels` ↔ 99 стадій · `character-select` ↔ Грін або Марон · `game-pause` · `score-records` ↔ топ-5 · `game-screen` · `end-screen` · `background-music`.
- **Нема** → пропозиції карток:
  - `+mirrored-twin-control` «Два аватари від одного вводу, один дзеркально» · entities/move · 🥉 · слот {mirror_axis: horizontal|vertical|both}.
  - `+simultaneous-goal` «Усі аватари в цілі в один тік» · game-logic/win · 🌳.
  - `+trap-control-handoff` «Пастка вимикає одного аватара, керування — другому» · entities/state · 🌳.
  - `+avatar-swap-hazard` «Сутність міняє аватарів місцями» · entities/interact · ☘️.
  - `+short-spray` «Короткий спрей перед собою» · entities/combat · ☘️ (дитина `shoot-modes`).
  - `+bonus-round-rescue` «Бонус-раунд: визволи напарника, збери все» · levels/progression · 🌳.

## Пропозиції до словників
- `+axis:actors=mirrored-pair` — два підконтрольні від одного вводу з дзеркалом по осі (поруч із `actors=pair` Libble Rabble).
- `+card:mirrored-twin-control`, `+card:simultaneous-goal`, `+card:trap-control-handoff`, `+card:avatar-swap-hazard`, `+card:short-spray` — див. «Мапу на каталог».
- `+window:bonus-round` (вже Amidar, Rally-X, Pipe Mania) — окремий раунд з іншими правилами.
- `+window:name-entry` (вже Miner 2049er) — введення імені для топ-5.

## Джерела
- [Wikipedia: Binary Land](https://en.wikipedia.org/wiki/Binary_Land) — дзеркальний рух, стіна посередині, сітка 10×15, спільна верхня центральна клітина з серцем, павуки, птахи, спрей, павутиння й визволення, таймер, топ-5, музика, порти.
- [Мануал 3DS VC (PDF, nintendo.co.jp)](https://www.nintendo.co.jp/data/software/manual/TDAJ.pdf) — вибір персонажа, правило «вгору-вниз однаково, ліво-право навпаки», павутиння й керування другим, три види міса, топ-5 з введенням імені, екран (очки, час, раунд), обʼєкти з очками, бонусний раунд.
- [Wikipedia JA: バイナリィランド](https://ja.wikipedia.org/wiki/バイナリィランド) — 99 стадій і цикл, вороги рухаються випадково, птах міняє позиції, вогняну кулю знищує лише невразливість, карта-кит, спецпанелі, курча, версії й римейки.
- ⭐ [Binary Land для NES у браузері](https://oldgames.games/games/binary-land-nes).

## Непевне
- (?) Чи вільний пінгвін, поки другий застряг, рухається «прямо» чи дзеркально, якщо застряг обраний.
- (?) Цикл стадій: JA-вікі — після 99-ї на першу; EN-вікі — «після 17-ї знову з першої».
- (?) Умова появи курчати; які саме перешкоди дають спецпанелі; тривалість невразливості від карти-кита.
- (?) Бонуси: мануал — торт 500, JA-вікі — перстень 500; «є й інші бонуси» — список неповний.
- (?) Початкова кількість життів і тривалість таймера раунду; як часто бонусний раунд («кожні кілька раундів»).
