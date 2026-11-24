---
title: Puzzle Depot
slug: puzzle-depot
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: state
year: 2025
platforms: [Windows]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3108190/Puzzle_Depot/", best: true, note: "опис, трейлер, особливості; вихід 6.11.2025; новини з патчами (Workshop, таблиці рекордів, сейви)"}
  - {kind: itch, url: "https://laughing-manatee.itch.io/puzzledepot", note: "сторінка й девлоги з 2017 (демо, навчання копанню ногою й предметам)"}
  - {kind: steam, url: "https://store.steampowered.com/app/3152910", note: "безкоштовне демо"}
  - {kind: other, url: "https://www.kickstarter.com/projects/1781334061/puzzle-depot", note: "Kickstarter 2015; тексти оновлень читано з архіву (Wayback, posts.atom)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Puzzle+Depot+Laughing+Manatee+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 30
mechanics: [move-4dir, keyboard-controls, push-object, multi-cell-size, impassable-cells, floor-types, item-pickup, inventory-items, hp-damage, explode-area, party-switch, undo-unlimited, restart-level, level-select, save-multi-slot, in-game-editor, leaderboard, event-points, achievements-window, +push-chain, +kick-slide, +bridge-cell, +eat-object, +optional-goals, +workshop-sharing, +lore-terminals]
proposes: ["+effect:eat", "+feature:optional-goals", "+ui:info-cursor", "+card:kick-slide", "+card:eat-object"]
author: opus
date: 2026-11-23
---

# Puzzle Depot — Sokoban-пригода в постапокаліптичному складі: ящики, таргани, їдка рідина, роботи й кілька героїв

## Суть
Комерційна GameMaker-гра Laughing Manatee Games (сімейна студія; Kickstarter 2015, вихід у Steam 6 листопада 2025): усе починається зі штовхання ящиків на складі Union Freight Operations, а потім виростає в пригоду руїнами Depot-13. Кімнати-головоломки поєднують класичне штовхання з «живою» фауною (таргани, кліщі, мурахи, мокриці), їдкою рідиною, вибуховими бочками й роботами; небезпечних тварин треба використовувати для розвʼязку. Є кілька персонажів з різними вміннями, предмети, необовʼязкові цілі на рівень і повноцінний редактор зі Steam Workshop.

## Поле і час
- Рівні — великі локації з багатьох кімнат-пазлів (склад Storage Bay Alpha, Great Alkali Basin, City Ruins, Depot Power Station…); мапа з основними й меншими челендж-рівнями (макет 2015) (?).
- Сітка — клітинна, як у Sokoban (ящики 1×1 і 1×2) (?).
- Час: на Kickstarter розробник відповідав на питання «чому вільно рухомі елементи, а не покрокові» — істоти й роботи рухаються самі, не чекаючи ходу гравця; точна модель тіку — (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Героїня / герой (Stella, Todd та інші) | player | HP (?) | штовхає ящики; б'є ногою; використовує предмети; у кожного свої вміння (?) |
| Ящик | object | 1×1 / 1×2; дерево / метал | штовхається; від удару ногою котиться до зіткнення (?) |
| Ящик із предметом | container | етикетка | усередині предмет (?) |
| Бочка | object | дерев'яна | штовхається; разом із дерев'яними ящиками — міст через їдку рідину |
| Токсична бочка | hazard | — | вибухає |
| Їдка рідина / токсичні відходи | terrain | — | небезпечна; предмет на ній лишається видимим; міст із дерева (?) |
| Таргани (звичайні, Toxroach, Megaroach) | enemy | — | небезпечні; їх можна розчавити (?) |
| Іржаві кліщі (Rust Mites) | enemy | — | з'їдають металеві обʼєкти |
| Терміти | enemy | — | їдять дерево |
| Гігантські мурахи | enemy | — | дуже рухливі, небезпечні, часом корисні |
| Isopede, Ironpede | enemy | — | нові істоти Basin; поведінку треба вивчити (?) |
| Роботи | enemy | різновиди | частина корисні, частина смертельні |
| Камінь, що падає | hazard | шкода | завдає шкоди (патч 1.0.3) |
| Команда в хімзахисті | enemy | енергокупол | вмикає захисний купол (патч 1.0.1) (?) |
| Двері в один бік | gate | — | не пускають назад |
| Нотатки, датологи | static | — | лор і жарти |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `contact(player, crate)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(kick)` → ТО `slide(crate, dir)` — ящик котиться до зіткнення (?).
- КОЛИ `enter(wooden_crate|barrel, goop)` → ТО `custom: «стає мостом через рідину»` (?).
- КОЛИ `contact(rust_mite, metal_object)` → ТО `custom: «кліщ з'їдає метал»`; КОЛИ `contact(termite, wooden_object)` → ТО `custom: «терміт з'їдає дерево»`.
- КОЛИ `custom: «токсичну бочку підірвано»` → ТО `explode` (?).
- КОЛИ `contact(falling_rock, player)` → ТО `damage(n)`.
- КОЛИ `contact(player, item)` → ТО `pickup`; КОЛИ `input(use)` → ТО `use(player, item)` (витратні предмети, напр. Spicy Nutripod — вогняний подих у доповненні 2026).
- КОЛИ `custom: «рух / дія»` → ТО `counter(moves, +1)`; рахунок пов'язаний із кількістю ходів (?).
- КОЛИ `reach(player, exit)` → ТО `custom: «рівень пройдено»`, перевірка необов'язкових цілей (напр. Efficient).
- Перемога: пройти рівень до виходу (?). · Поразка: загибель від істот і небезпек (?). · Рахунок: очки рівня; таблиці «найбільше очок», «найменше ходів», «найменше очок», «першим пройшов».

## Керування і ввід
- Клавіатура (є режим «лише клавіатура») або контролер (повна підтримка, DualShock / DualSense); миша — у меню й для «info cursor» (огляд обʼєктів) (?).
- Окремі дії: удар ногою, використання предмета, перемикання персонажа (?).
- F5 — швидке збереження, F8 — завантаження; утримання клавіші пропускає катсцени.

## Вікна, меню, HUD
- `main-menu`: нова гра, продовження, `level-select` (зокрема рівні з Workshop), редактор, налаштування.
- `save-slots` — екран збережень із видаленням.
- `custom-window` — превʼю рівня: список челенджів, найменше ходів, рекорди (старі рекорди темнішим).
- `game-screen`: кімната; HUD — `move-counter`, `score`, `inventory-bar` (?).
- `dialogue-window` — діалоги й катсцени; датологи й нотатки — текстові вікна.
- `map-window` — мапа рівнів (макет 2015) (?).
- `editor-window` — редактор рівнів із завантаженням у Workshop.
- `leaderboard` — для рівнів із Workshop (прокручується, понад 10 записів).
- `settings-window`: гучність, клавіші (зокрема пропуск катсцен).
- `pause-menu` — з курсором миші.

## Фічі поза полем
- `undo`, `restart-level` (кімнати), повтор рівнів, збереження будь-де + `save-slots` + хмара Steam.
- Необовʼязкові цілі й секрети в кожному рівні; 39 досягнень.
- `level-editor`, `level-sharing` через Steam Workshop (з 1.0.1), `leaderboard-online` для Workshop-рівнів.
- Кілька героїв з різними вміннями; безкоштовні оновлення з героями від бекерів (Flames & Fangs, 2026: ящір-криптид, вогняний подих).
- Демо 2017 і демо зі Steam (рівень Great Alkali Basin на Box-Pushing Fest 2025).

## Варіації й родичі
- Попередник — Depot Dungeons (рівень Storage Bay Alpha відтворено у Workshop).
- Родичі в корпусі: `sokoban`, `adventures-of-lolo` (вороги + блоки), `chew-man-fu`, `rodents-revenge`, `lab-rat`.
- Осі варіацій:
  - **рух ящика**: лише штовхання / ще й удар ногою, після якого ящик котиться;
  - **матеріал ящика**: однаковий / дерево й метал, які по-різному їдять істоти й по-різному тримаються на рідині;
  - **вороги**: нема (Sokoban) / рухливі істоти, яких використовують як інструмент;
  - **рахунок**: лише ходи / очки з окремими таблицями «найбільше» й «найменше».

## Цікавинки для курсу
- Матеріал обʼєкта (дерево / метал) і істоти, що з'їдають лише свій матеріал, — 🌳.
- Дерев'яні ящики й бочки як міст через небезпечну рідину — ☘️.
- Удар ногою: ящик ковзає до першої перешкоди — ☘️.
- Рахунок із кількома таблицями (найбільше очок / найменше ходів / найменше очок / перший) — 🌳.
- Редактор з публікацією рівнів і таблицями рекордів на кожен рівень — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `multi-cell-size` ↔ ящики 1×2; `impassable-cells`; `floor-types` ↔ їдка рідина; `item-pickup`, `inventory-items` ↔ витратні предмети; `hp-damage` ↔ падіння каменів; `explode-area` ↔ токсичні бочки; `party-switch` ↔ кілька героїв (?); `undo-unlimited` (?), `restart-level`, `level-select`, `save-multi-slot`; `in-game-editor`; `leaderboard`; `event-points` ↔ очки рівня; `achievements-window`.
- **Нема** → пропозиції карток:
  - `+push-chain` — уже пропонована (чи штовхається ряд ящиків — (?)).
  - `+kick-slide` «Удар ногою: обʼєкт ковзає до зіткнення» · entities/interact · ☘️ (родич `inertia-slide`).
  - `+bridge-cell` — уже пропонована (обʼєкт у рідині стає мостом).
  - `+eat-object` «Істота знищує обʼєкти певного матеріалу» · entities/ai · 🌳 · слот {матеріал}.
  - `+optional-goals` «Необовʼязкові цілі рівня (ефективно, секрети)» · progress · ☘️.
  - `+workshop-sharing` «Публікація рівнів у спільний каталог з рекордами» · levels/editor · 🥈.
  - `+lore-terminals` — нотатки й датологи з лором.

## Пропозиції до словників
- `+effect:eat` — істота знищує сусідній обʼєкт свого матеріалу (Rust Mites, терміти).
- `+feature:optional-goals` — список челенджів рівня, видимий у превʼю.
- `+ui:info-cursor` — курсор огляду: навести на обʼєкт і прочитати, що це.
- `+card:kick-slide`, `+card:eat-object` — див. «Мапа на каталог».

## Джерела
- ⭐ [Steam: Puzzle Depot](https://store.steampowered.com/app/3108190/Puzzle_Depot/) — опис (Union Freight Operations, Depot-13, таргани, їдка рідина, роботи, кілька героїв, undo / рестарт кімнат / сейви будь-де, редактор), дата 6.11.2025, категорії (Workshop, рекорди, контролер); Steam News: 1.0.1 (Workshop, таблиці), Update #2 (F5/F8, пропуск катсцен, превʼю рівня), 1.0.3 (падіння каменів), Box-Pushing Fest (ironpedes, мости з дерева через рідину, терміти), Flames & Fangs.
- [itch.io: Puzzle Depot](https://laughing-manatee.itch.io/puzzledepot) — GameMaker, $19.99 зі Steam-ключем; девлог «Small update to Demo» (2017: навчання удару ногою й предметам, Hazcap для цілі Efficient, двері в один бік).
- [Kickstarter (архів, posts.atom 2016)](https://www.kickstarter.com/projects/1781334061/puzzle-depot) — ящики з етикеткою-предметом, ящик 1×2, токсичні відходи, Megaroach, Isopede, Rust Mites і металеві ящики, вибухові токсичні бочки, Toxroaches, рахунок і ходи, макет мапи.
- Пошуковий сніпет Destructoid (прев'ю 2018, сторінка 403) — ящик після удару ногою котиться до зіткнення.
- YouTube: пошук «Puzzle Depot Laughing Manatee gameplay».

## Непевне
- (?) Правил гри з першоджерела не бачив: сторінки, огляди й вікі з описом механік недоступні (Destructoid, Giant Bomb — 403; Kickstarter — лише архівні тексти оновлень). Усі механіки — зі слів розробників у новинах і з сніпета пошуку.
- (?) Покроковість: відповідь розробника про «вільно рухомі елементи» відома лише заголовком питання; чи гравець рухається по клітинах дискретно — не перевірено.
- (?) Чи є в героя HP і як саме гинуть від тарганів; як «давлять жуків» (ящиком чи ногою).
- (?) Вміння окремих героїв (Stella, Todd, Alma, Biff) і що робить Hazcap — невідомо.
- (?) Чи undo без ліміту — опис каже лише «Undo moves».
