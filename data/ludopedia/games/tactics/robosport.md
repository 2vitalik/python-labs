---
title: RoboSport
slug: robosport
aka: [Robosport for Windows]
family: tactics
also: [program-robots]
klass: figure
axes:
  field: square
  time: wego
  opponent: online
  info: hidden
  random: runtime
  goal: score
year: 1991
platforms: [Mac, Windows 3.0, Amiga]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/RoboSport", best: true, note: "суть за дві хвилини: команди роботів програмуються на хід, потім усі ходи виконуються одночасно; режими, платформи, автор Edward Kilham"}
  - {kind: other, url: "https://archive.org/details/robosport_202505", note: "повний мануал (PDF + OCR-текст): тіки дій, постави, скан 180°, зброя й таблиця шкоди, 5 типів роботів, 5 спортів з очками, формації, арени, мізки ШІ, вікна"}
  - {kind: other, url: "https://archive.org/details/robo-sport-1992", note: "образ дискет DOS/Windows 3.x"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=RoboSport+Maxis+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 65
mechanics: [hp-damage, melee-vs-ranged, explode-area, blast-wave, bomb-fuse, line-of-sight-attack, impassable-cells, floor-types, command-program, sensor-predicates, replay, replay-window, fog-of-war, ai-opponent, hot-seat, online-multiplayer, event-points, time-out, move-timer, item-pickup, spawn-random-cell, rule-variants, match-setup, code-editor-window, game-screen, end-screen, save-game, destroy-all-enemies, +wego-turns, +tick-cost-model, +vision-cone, +stance-system, +cover-system, +hit-chance, +damage-formula, +friendly-fire, +stealth-reveal, +last-seen-ghost, +capture-the-flag, +rescue-carry, +kamikaze-last-unit, +program-carryover, +ai-personalities]
proposes: ["+trigger:scanned", "+effect:execute_program", "+cond:in_scan_arc", "+ui:program-bar", "+ui:turn-clock", "+ui:location-indicator", "+window:movie-window", "+window:final-ceremony", "+window:team-design", "+feature:preset-battles", "+feature:pov-replay", "+card:tick-budget-program", "+card:scan-and-fire", "+card:sport-rule-modules"]
author: opus
date: 2026-11-23
---

# RoboSport — програмуєш кожного робота на 15 секунд, потім дивишся «фільм», де всі програми виконуються одночасно

## Суть
Покрокова тактика Maxis (1991) про спорт роботів: 2–4 команди на арені з укриттями. Хід — **програма**: для кожного робота мишею записуєш рух, поставу, напрям скану, постріли й «стріляй у будь-кого, хто зайде в сектор» на відрізок часу (типово 15 с), і кожна дія коштує тіки. Коли всі команди закінчили, гра генерує **фільм**, у якому всі програми йдуть одночасно, і його переглядають з точки зору своєї команди. Пʼять «спортів» (Survival, Treasure Hunt, Capture the Flag, Hostage, Baseball) — різні правила перемоги й очок на тому самому рушії.

## Поле і час
- Арена — сітка «клітин» (spaces) з координатами X, Y; рух — на 1 або 2 клітини, скан і приціл — у 8 напрямках; дальність будь-якої зброї — до 18 клітин.
- Шари: тип місцевості клітини (7 типів) + роботи + предмети спорту (монети, прапори, заручники, бази); у кожному куті — Home Area своєї команди, поза полем — Dock.
- Час: **wego**. Фаза Edit — кожна команда (людина чи ШІ) програмує роботів на Turn Length (1–40 с гри, типово 15; 60 тіків = 1 с); фаза Movie — усі програми виконуються одночасно, результат — відтворюваний фільм.
- Видимість: у формації Beginner видно всіх; в інших — ворога видно, лише коли він у секторі скану твого робота; на початку ходу хрестики показують, де вороги були в кінці минулого.
- Випадковість: випадковий фактор у шкоді («вітер, різниця роботів, удача») і розкидання монет щоходу.
- Розмір арени — за довжиною гри: Skirmish (2 роботи, tiny) · Melee (4, small) · Battle (6, large) · Campaign (8, huge).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Rifle Robot | piece | точність висока, броня 140, рейтинг 40 | гвинтівка: до 2 пострілів/с, до 25 шкоди, набоїв ∞ |
| Burst Robot | piece | середня, 120, 50 | burst gun: до 4 пострілів/с, до 31 шкоди |
| Auto Robot | piece | низька, 100, 60 | кулемет: до 6 пострілів/с, до 29 шкоди |
| Missile Robot | piece | середня, 100, 80; ракет 3 / 5 (custom 0–9) | ракета: вибух радіусом 2, шкодить і своїм; запасна гвинтівка |
| Stealth Robot | piece | середня, 120, 100 | burst gun; невидимий, доки не рухається, не стріляє і не сканований з ≤1 клітини |
| Zap | — | 60–123 шкоди, раз на секунду | електроудар упритул; вмикається налаштуванням гри |
| Граната | projectile | 0–9 на робота | летить повільно, неточна, вибух радіусом 2, шкодить своїм |
| Time Bomb | object | 1 на команду, запал | ставиться за 60 тіків; вибух радіусом 4 |
| Монета (Treasure Hunt) | pickup | 4 / 6 / 8 / 10 за хід | зʼявляється поза Home Area; взяти — стати на неї або поруч |
| Прапор (Capture the Flag) | object | у своїй Home Area | видно лише зі скану ≤8 клітин; падає, якщо носія знищено |
| Заручник (Hostage) | neutral | робот команди в полоні | кулі його не беруть, вибухи вбивають; врятований — знову робот |
| База (Baseball) | zone | 4 (custom 4–5) | кожна команда тегає кожну базу раз |
| Home Area | zone | кут арени | перший рух із Dock — лише сюди; тут прапор і заручник |
| Dock | supply | — | роботи до входу; знищений робот повертається сюди й вибуває |
| Відкрита земля | terrain | — | стоячи швидко, присівши / навпочіпки повільно; укриття нема |
| Rough ground | terrain | — | повільно; навпочіпки не пройти; укриття нема |
| Кущі | terrain | — | повільно; навпочіпки не пройти; чудове укриття тому, хто на / за ними |
| Низька стіна | terrain | — | як кущі: повільно, навпочіпки стоп, чудове укриття |
| Паркан | static | — | непрохідний; ховає з очей, але кулі, ракети й гранати пробивають |
| Ущелина (crevice) | static | — | непрохідна; укриття нема |
| Стіна | static | — | непрохідна; повне укриття |

## Правила (КОЛИ → ЯКЩО → ТО)
Структура ходу:
- КОЛИ `phase_start(edit)` → ТО `custom: «кожна команда програмує кожного робота на Turn Length секунд»`; мізки ШІ пишуть програми самі.
- КОЛИ `input(command)` → ЯКЩО `timer(<=, turn_length)` → ТО `custom: «команда в програму, годинник робота +ціна в тіках»`; інакше `custom: «команда сіра й переноситься на наступний хід»`.
- КОЛИ `input(select, robot)` → ТО `custom: «щойно запрограмований робот виконує свою програму на екрані, поки програмуєш наступного»`.
- КОЛИ `input(end_edit)` → ЯКЩО `custom: «усі команди закінчили»` → ТО `phase_start(movie)`: `custom: «усі програми виконуються одночасно, результат записано у фільм»`.
- КОЛИ `phase_start(movie)` → ТО `window(movie-window)` з точки зору обраної команди; ЯКЩО `not mode(beginner)` → ТО `custom: «показано лише ворогів у скані своїх роботів»`.
- КОЛИ `phase_start(edit)` → ТО `mark(last_enemy_positions, X)`.
- Beat the Clock: КОЛИ `timer(==, 0)` на програмування (3 / 5 / 7 / 9 хв за довжиною гри) → ТО `end_turn`.

Рух і постава:
- КОЛИ `exec(enter_arena)` → ЯКЩО `cell(target, home_area)` → ТО `move(robot, target)` за 120 тіків; інакше `block` і повідомлення.
- КОЛИ `exec(move, cell)` → ЯКЩО `path_exists(robot, cell)` → ТО `move(robot, 1|2)` — 30 тіків за 1 клітину, 40 за 2; швидкість за `cell(terrain)` і `state(robot, posture)`; ЯКЩО таблиця дає «Stop» → `block`.
- КОЛИ `exec(posture)` → ТО `set_state(robot, upright|duck|crouch)` — 10 тіків за крок, upright ↔ crouch 20; що нижче, то важче влучити.
- КОЛИ `exec(scan, dir)` → ТО `face(robot, dir)` — 5 тіків за 45°; робот бачить 180°, точний приціл — центральні 90°.
- Зміна зброї — 20 тіків; поставу, скан і зброю можна виставити ще в Dock.

Стрільба і шкода:
- КОЛИ `exec(aim_fire, x, y)` → ЯКЩО `line_of_sight(robot, xy)` і `in_range(robot, xy, 18)` і `custom: «ціль у секторі скану»` → ТО `custom: «постріл»` (гвинтівка 30 тіків, burst 15, auto 10, ракета й граната 30); інакше повідомлення «angle blocked / blocked / out of range».
- КОЛИ `exec(scan_fire, max_dist, seconds)` → ТО `custom: «протягом seconds стріляти в кожного ворога, що зайшов у сектор ближче за max_dist»`; ≤12 клітин — точно, далі — марнування набоїв.
- КОЛИ `custom: «влучання»` → ТО `damage(target, n)`: n залежить від зброї, відстані, кута (центр 90° / краї), постави цілі й стрільця, укриття і `rng`.
- КОЛИ `custom: «куля (Rifle / Burst / Auto) летить у свого»` → ТО `block` — кулі своїх не шкодять.
- КОЛИ `custom: «вибух гранати / ракети / бомби»` → ТО `explode(radius 2 | 2 | 4)`, `damage(all_in_area, за таблицею відстаней)` — і своїм теж.
- КОЛИ `exec(zap)` → ЯКЩО `in_range(robot, enemy, 1)` (?) і `mode(zap_on)` → ТО `damage(enemy, 60–123)`.
- КОЛИ `exec(place_bomb, fuse)` → ТО `place(robot, bomb)` за 60 тіків; КОЛИ `timer(fuse)` → ТО `explode(radius 4)`.
- КОЛИ `exec(self_destruct)` → ЯКЩО `count(own_robots, ==, 1)` → ТО `explode(radius 4)`, `disappear` — камікадзе останнього робота.
- КОЛИ `hp_zero(robot)` → ТО `custom: «робот у Dock і вибуває»`; пошкодження не погіршують роботу.
- Stealth: КОЛИ `custom: «рухається, стріляє або сканований з ≤1 клітини»` → ТО `reveal(stealth)`; КОЛИ `custom: «зник з усіх ворожих сканерів»` → ТО `hide(stealth)`; зміна постави й скану не видає.

Спорти:
- Survival: КОЛИ `count(sides_alive, ==, 1)` або `timer(game, >=, limit)` → ТО `game_over`; з лімітом часу перемагає більше очок.
- Treasure Hunt: КОЛИ `turn_start` → ТО `spawn_at(coin × N, random not home_area)`; КОЛИ `exec(grab_coin)` → ЯКЩО `custom: «монета під роботом або поруч»` → ТО `pickup`, `score(50)`.
- Capture the Flag: КОЛИ `game_start` → ТО `place(team, flag)` у своїй Home Area; КОЛИ `reach(carrier, own_home_area)` → ТО `score(400)`, `custom: «усі роботи команди, чий прапор принесли, знищені»`.
- КОЛИ `died(carrier)` → ТО `custom: «прапор падає; підбирає будь-хто; свій — зникає і ставиться наново наступного ходу; упав у ворожій Home Area — лежить»`.
- Hostage: КОЛИ `exec(rescue)` → ЯКЩО `custom: «заручник під роботом або поруч»` → ТО `teleport(hostage, dock)`, `score(400)` — з наступного ходу це звичайний робот.
- КОЛИ `custom: «вибух поруч із заручником (граната ≤1, ракета / бомба ≤2)»` → ТО `disappear(hostage)`; знищив свого — `score(-75)`.
- Baseball: КОЛИ `exec(tag_base)` → ЯКЩО `custom: «база поруч і ця команда її ще не тегала»` → ТО `counter(bases, +1)`; КОЛИ `counter(bases, ==, all)` → ТО `custom: «усі суперники гинуть»`, `game_over`.
- Рахунок: ворогу 50 % шкоди (OW) `score(50)`, 100 % (ARGH) `score(100)`; своєму — `score(-25)` / `score(-50)`; команда дожила `score(400)`, кожен живий робот `score(150)`; очки союзників на одній Side сумуються.
- Custom: КОЛИ `counter(score, >=, limit)` (50–1000) → ТО `game_over`.
- Перемога: остання жива Side або більше очок на ліміті часу / очок · Поразка: команду знищено, або прапор принесли до ворога, або суперник тегнув усі бази.

## Керування і ввід
- Лише миша, «без мови й синтаксису»: клік по клітині — рух (шлях шукає гра, інколи робот застрягає — тоді кроками); Shift + клік — напрям скану; Option / права кнопка / Alt — режим прицілу з показом дистанції.
- Кнопки панелі: постава (Height), сектор (Scan), зброя (Weapons), Aim & Fire, Scan & Fire (діалог Max Distance і Seconds); команди спорту — з меню Commands (Grab Coin, Capture / Place Flag, Rescue Hostage, Tag Base).
- Програма видна в Program Bar символами; клік по символу виділяє його й усі наступні, Delete стирає.
- Space — центрувати на роботі / на його секторі; Command / Alt + клік — довідка про місцевість.
- Гравці: одна машина по черзі, два компʼютери через serial або модем, до 4 машин у мережі на деяких платформах.

## Вікна, меню, HUD
- `splash-screen` — титри й заставка.
- `match-setup` «Quick Start Window»: команди (імʼя, Home, колір, Side, Brain), Sport, Formation, Game Length, Arena, Team Roster, кнопки Start Game / Custom Game.
- `custom-window` «Custom Game Window» → «Team Design Window» (роботи по одному, тип, рейтинг команди), «Game Options Window» (видимість предметів, зброя, ліміти часу й очок, Turn Clock), «View Arena Window».
- `custom-window` «Turn Length» — тривалість ходу 1–40 с.
- `game-screen` «Edit Window»: арена; Program Bar; Robot Turn Clock (MM:SS.ТІКИ); Message Bar; Location Indicator (X, Y, дистанція, «angle blocked», «out of range»); Programming Control Panel — Title (імʼя, зброя, рейтинг), Height, Scan, Weapons, Fire, лічильник Beat the Clock.
- `custom-window` «Team Data» — HP і позиція кожного робота.
- `replay-window` «Movie View» (вибір команди-точки зору) → «Movie Window»: play / stop / rewind, повзунок часу, рух арени під час фільму.
- `end-screen` «Final Ceremony» — нагородження очками й бонусами, можна переграти.
- Меню: File (Save, Print Arena, Quit) · Edit (Clear) · Turn · Robots (Next Robot) · Arena (вигляд, показ предметів) · Movie.
- Переходи: Quick Start / Custom → Turn Length → Edit (команда 1 … N) → Movie View → Movie → Edit наступного ходу … → Final Ceremony.

## Фічі поза полем
- Понад 2100 готових боїв через комбінації Sport × Formation × Game Length × Arena; 24 арени трьох типів (Rubble, Suburbs, Computer), 12 доступні з Quick Start.
- Формації як `difficulty-presets`: Beginner (усе видно, без Zap, бомб і гранат, ШІ Stupid) · Standard · Fire Fight (без ракет і гранат) · Missile Fest (по 5) · Beat the Clock (ліміт часу на програмування).
- `custom-rules`: склад команд, кількість ракет і гранат 0–9, монет 1–12, баз 4–5, заручники, ліміт часу до 59:59 гри, ліміт очок 50–1000.
- `ai-opponent-levels`: мізки Stupid · Crafty · Home Only · Ferocious; Side дозволяє 2×1, 3×1, 2×2, 2×1×1 і людей разом з ШІ.
- `hotseat`, `local-multiplayer` (serial), `online-multiplayer` (модем, мережа до 4).
- `save-slots` (Save з меню File), друк арени, перегляд фільму з точки зору будь-якої команди.

## Варіації й родичі
- [Frozen Synapse](frozen-synapse.md) — пряма спадкоємиця wego: план на ~5 с, одночасне виконання, повтор; [Laser Squad](laser-squad.md) — тактика того ж часу, по черзі з очками дій.
- [RoboRally](../program-robots/roborally.md) — програма на 5 регістрів замість таймлайна в тіках; [Carnage Heart](../program-robots/carnage-heart.md) — робот повністю на програмі без втручання.
- [Atlas Reactor](atlas-reactor.md) — одночасні ходи з фазами; [Diplomacy](diplomacy.md) — одночасні накази без бою.
- **Осі варіацій**: план «один наказ / черга дій з ціною в тіках (RoboSport) / вейпоінти на N с (Frozen Synapse) / програма з умовами (Carnage Heart)» · реакція «нема / Scan & Fire на час / повна умовна логіка» · правила перемоги «знищити / зібрати / принести / врятувати / обійти бази» на одному рушії.

## Цікавинки для курсу
- Програма з бюджетом часу: кожна дія коштує тіки, решта — «сіра» й переходить далі — 🥉.
- Одночасне виконання програм усіх роботів у спільному симуляторі тіків і запис фільму — 🥈.
- Модель влучання: відстань, кут у секторі 180° / 90°, постави обох, укриття і випадковий фактор — 🥈.
- Scan & Fire: умовна команда «стріляй у першого, хто зайде в сектор ближче за N» — 🥉 (перша «реакція» в програмі).
- Stealth: видимість як стан, що вмикається рухом, пострілом або сусідством сканера — 🌳.
- Пʼять спортів як змінні модулі правил (спавн монет, прапор, заручник, бази) над тим самим рушієм — 🥉.
- Фільм з точки зору команди: та сама симуляція, рендер лише видимого її сканерам — 🥈.

## Мапа на каталог
- Є: `hp-damage` · `melee-vs-ranged` ↔ Zap проти стрільби · `explode-area` + `blast-wave` ↔ гранати, ракети, бомба · `bomb-fuse` ↔ Time Bomb · `line-of-sight-attack` ↔ стріляти лише без стін · `impassable-cells` ↔ стіни, паркани, ущелини · `floor-types` ↔ 7 типів місцевості · `command-program` ↔ програма робота · `sensor-predicates` ↔ Scan & Fire · `replay` + `replay-window` ↔ фільм · `fog-of-war` ↔ лише видимі скану · `ai-opponent` · `hot-seat` · `online-multiplayer` · `event-points` ↔ OW / ARGH / монети · `time-out` ↔ ліміт часу гри · `move-timer` ↔ Beat the Clock · `item-pickup` + `spawn-random-cell` ↔ монети · `rule-variants` ↔ Custom Game · `match-setup` ↔ Quick Start · `code-editor-window` ↔ Edit Window · `game-screen` · `end-screen` ↔ Final Ceremony · `save-game` · `destroy-all-enemies` ↔ Survival.
- **Нема** → пропозиції карток:
  - `+tick-budget-program` «Програма ходу з ціною дій у тіках і лімітом часу» · game-logic/opponent · 🥉.
  - `+scan-and-fire` «Стріляти в першого, хто зайде в сектор» · entities/combat · 🥉.
  - `+sport-rule-modules` «Режими перемоги як змінні модулі на одному рушії» · game-logic/win · 🥉.
  - `+kamikaze-last-unit` «Останній живий може себе підірвати» · entities/combat · ☘️.
  - `+program-carryover` «Дії поза лімітом переходять на наступний хід» · game-logic/opponent · ☘️.
  - `+ai-personalities` «ШІ з характерами: тупий, хитрий, домосід, лютий» · game-logic/opponent · 🌳.
  - Повтори з корпусу: `+wego-turns`, `+tick-cost-model`, `+vision-cone`, `+stance-system`, `+cover-system`, `+hit-chance`, `+damage-formula`, `+friendly-fire`, `+stealth-reveal`, `+last-seen-ghost`, `+capture-the-flag`, `+rescue-carry`.

## Пропозиції до словників
- `+trigger:scanned` — ворог зайшов у сектор скану робота (основа Scan & Fire і видимості).
- `+effect:execute_program` — виконати програми всіх сторін одночасно (є як `execute_queue` у Frozen Synapse).
- `+cond:in_scan_arc` — ціль у секторі 180° / точному 90° (точніше за `facing`).
- `+ui:program-bar` — програма робота рядком символів з редагуванням; `+ui:turn-clock` — годинник ходу робота в тіках; `+ui:location-indicator` — координати, дистанція й причина «не можна стріляти» під курсором.
- `+window:movie-window` — перегляд згенерованого ходу з точки зору команди; `+window:final-ceremony` — нагородження очками; `+window:team-design` — збирання команди робот за роботом з рейтингом.
- `+feature:preset-battles` — тисячі готових боїв як комбінації кількох параметрів; `+feature:pov-replay` — повтор з точки зору кожної сторони з її туманом.
- `+card:tick-budget-program` · `+card:scan-and-fire` · `+card:sport-rule-modules`.

## Джерела
- ⭐ [Wikipedia: RoboSport](https://en.wikipedia.org/wiki/RoboSport) — програмування ходу, одночасне виконання, режими, платформи, автор.
- [archive.org: Robosport for Windows (Maxis)](https://archive.org/details/robosport_202505) — мануал Michael Bremer / Tom Bentley (OCR `manual_djvu.txt`): режими Setup / Edit / Movie, таблиця тривалості дій, постави й місцевість, скан, зброя, таблиця шкоди, типи роботів, правила й очки п'яти спортів, формації, довжини гри, арени, мізки ШІ, вікна й меню.
- [archive.org: RoboSport (1992)](https://archive.org/details/robo-sport-1992) — образ дискет DOS / Windows 3.x.
- YouTube: пошук «RoboSport Maxis gameplay».

## Непевне
- (?) Дальність Zap («close range») у клітинах — мануал числа не дає.
- (?) Чи поле — справжня квадратна сітка з діагональним рухом, чи координати з кроком «клітина»: мануал каже «spaces», X / Y і 8 напрямків скану; вигляд арени (згори чи ізометрично) не перевірено.
- (?) Як саме розвʼязується «два роботи в одну клітину» під час одночасного виконання — у прочитаних розділах мануалу не знайдено.
- (?) Тексти OCR з помилками; числа в таблицях звірені лише з OCR, не зі сканом.
