---
title: Drop Duchy
slug: drop-duchy
aka: []
family: falling-match
also: [roguelike, build-sim]
klass: hybrid
axes:
  field: square
  time: realtime
  opponent: ai
  info: partial
  random: both
  goal: survive
year: 2025
platforms: [PC]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2525310/", best: true, note: "Sleepy Mill Studio / The Arcade Crew, Dotemu, 05.05.2025; опис: фігури-ландшафт, бонуси за місцевість, 110+ карток, 100+ місій, три фракції, трейлер"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2525310&count=40&maxlength=3000", note: "Steam News: DEVLOG #1–#6, патчі 1.0.x–1.2 — розвідка рядків, ресурси місцевостей, боси, режими, undo"}
  - {kind: other, url: "https://www.thesixthaxis.com/2025/05/06/drop-duchy-review/", note: "огляд: поле 8×13, три наступні фігури, резерв, ряди не зникають, бій і трикутник військ ×1.5"}
  - {kind: other, url: "https://rogueliker.com/drop-duchy-review/", note: "огляд: ворожі будівлі ставить сам гравець, три типи військ, мапа з розгалуженням"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Drop+Duchy+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 50
mechanics: [gravity-fall, polyomino-placement, next-queue, move-by-input, keyboard-controls, cell-transform, round-currency, shop-between-levels, shop-buyback, difficulty-levels, world-map, map-window, character-select, game-screen, save-progress, +hold-piece, +lock-delay, +row-explore-yield, +terrain-bonus, +adjacency-buff, +deck-builder, +deck-draw, +card-upgrade, +card-reroll, +run-meta-carry, +meta-unlocks, +mission-goals, +boss-fight, +branching-campaign, +weapon-triangle, +group-merge-combat, +enemy-pieces-player-placed, +damage-preview, +ascension-levels, +peaceful-node-tradeoff, +fall-speed-setting, +undo-step]
proposes: ["+trigger:row_complete", "+effect:explore_row", "+effect:recruit", "+cond:type_advantage", "+ui:battle-preview", "+window:deck-window", "+card:row-explore-yield", "+card:group-merge-combat", "+card:enemy-pieces-player-placed", "+card:peaceful-node-tradeoff"]
author: opus
date: 2026-11-23
---

# Drop Duchy — Tetris-фігури з ландшафту будують герцогство: повні ряди дають ресурси, будівлі вербують військо

## Суть
Роглайт від Sleepy Mill: у вузьку шахту 8×13 падають тетроміно-подібні фігури з плиток місцевості (поле, ліс, річка, гори) і одноклітинні будівлі з колоди. Повний ряд не зникає — він «розвідується», і кожна плитка ряду дає ресурс свого типу. Будівлі дають бонуси від сусідньої місцевості й вербують загони; наприкінці раунду, де є вороги, гравець сам зводить свої загони з ворожими в бій.

Поза полем — розгалужена мапа забігу (ворожі, мирні й бонусні локації), вибір нової картки після кожного раунду, апгрейд і продаж карток за ресурси, три боси на забіг і мета-прогрес місіями. Класи змішані: падаюча фігура — `avatar` як у Tetris, а рішення про колоду, мапу й порядок бою — стратегія роглайта.

## Поле і час
- Поле — 8 стовпців × 13 рядів (огляд TheSixthAxis); вищі складності й модифікатори можуть зменшувати сітку, перший бос обмежує частину поля.
- Фігури падають повільно, тиску часу мало; є затримка перед фіксацією (патч 1.0.4) і налаштування швидкості падіння (1.1.0).
- Раунд: колода фігур на цю локацію → розкладка → (якщо є вороги) бій → підсумок. Раунд закінчується, коли фігури скінчились або стос пробив верх поля.
- Видно три наступні фігури; є слот резерву (hold).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Фігура місцевості | tile | форма (тетроміно), склад плиток | падає, обертається, фіксується; плитки лишаються на полі |
| Поле (plains) | terrain | — | розвідане дає 3 їжі (DEVLOG #1) |
| Нива (fields) | terrain | — | з поля робить Farm; розвідана дає 10 їжі |
| Ліс | terrain | — | дає дерево; Wood Clearer перетворює на поле |
| Річка | terrain | довжина звʼязної ріки | дає золото; річкові будівлі просять «Minimum Flow» |
| Гори | terrain | — | дають камінь (з акту 2) |
| Квартал (Республіка) | terrain | — | дає громадян |
| Виробнича будівля (Farm, Wood Clearer, …) | static | рівень, радіус | бере ресурс із сусідства, може міняти місцевість |
| Військова будівля (Watchtower, Siege Camp, Alarm Tower, Fortress…) | spawner | рівень, умова вербування | вербує загін за місцевістю довкола чи вирівнюванням з ворогами |
| Ворожа будівля | enemy | загін, тип | приходить фігурою, її теж ставить гравець; дає ворожий загін |
| Загін | ally | кількість, тип: легкий (меч) / важкий (сокира) / стрілки | бʼється з ворожим загоном; злиття бере тип більшої групи |
| Ворожий загін | enemy | кількість, тип | недобитий шкодить герцогству |
| Герцогство (оборона) | static | Defence | шкода від недобитих ворогів; золото ремонтує (крім Ордену) |
| Картка | supply | тип будівлі/технології, рівень | додає будівлю чи пасив у колоду |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `timer(fall_step)` → ЯКЩО `free(cells_below_piece)` → ТО `fall(piece)` на 1; інакше після затримки `custom: «фігура фіксується»`.
- КОЛИ `input(left|right|rotate)` → ЯКЩО `free(target_cells)` → ТО `move(piece, dir)` / `rotate(piece, 90)`; інакше `block`.
- КОЛИ `input(hold)` → ТО `custom: «фігура йде в резерв, з резерву — повертається на верх поля»`; фігура, протримана в резерві до кінця раунду, на поле не потрапляє (так «викидають» ворожу будівлю).
- КОЛИ `locked(piece)` → ЯКЩО `pattern(row_full)` → ТО `custom: «ряд розвідано: кожна плитка місцевості дає свій ресурс»`, `counter(food|wood|gold|stone, +n)`; ряд лишається на полі.
- КОЛИ `pattern(row_full)` для кількох рядів одним ходом → ТО `custom: «великий бонус»` (DEVLOG #1; розмір — (?)).
- Будівлі не дають ресурсів при розвідці — лише свої ефекти.
- КОЛИ `locked(farm)` → ТО `set_cell(adjacent plains, fields)`; Wood Clearer — `set_cell(forest, plains)`.
- КОЛИ `locked(military_building)` → ЯКЩО `custom: «умова картки»` → ТО `spawn(troop)`: Watchtower — стрілки з полів і нив довкола (з нив утричі більше); Alarm Tower — коли в одному ряду чи стовпці з ворожими будівлями; Siege Camp — `custom: «зменшує загони сусідніх ворожих будівель»`.
- КОЛИ `phase_start(battle)` → ТО `input(connect, my_group, enemy_group)` по черзі; порядок обирає гравець.
- КОЛИ `contact(my_group, enemy_group)` → ТО `custom: «менша сила віднімається від більшої»`; ЯКЩО `custom: «тип має перевагу за трикутником»` → ТО `multiplier(×1.5)` (12 стрілків перемагають 18 сокир).
- КОЛИ `custom: «свої загони зливаються»` → ТО `merge(a, b → c)` з типом більшої групи.
- КОЛИ `level_end` → ЯКЩО `count(enemy_troops, >, 0)` → ТО `damage(duchy, leftover)`; КОЛИ `hp_zero(duchy)` → ТО `lose` (кінець забігу, мета-прогрес лишається).
- КОЛИ `level_end` → ТО `choose(1 of 3 cards)`; картку можна підняти рівнем за ресурси (ефект і радіус) або продати з поверненням витраченого.
- КОЛИ `input(choose_location)` → ЯКЩО `custom: «мирна локація»` → ТО `custom: «додатковий спокійний раунд, але бос акту сильніший»`.
- КОЛИ `custom: «бос акту переможений»` → ТО `next_level` (наступний акт); фінальний бос — Dungeon.
- Перемога: пройти три акти й перемогти фінального боса (у Endless — далі нескінченний четвертий акт). · Поразка: оборона герцогства вичерпана. · Рахунок: ресурси й загони в раунді; прогрес — місії й розблоковані картки.

## Керування і ввід
- Як у Tetris: вліво/вправо, поворот, прискорення падіння (?), резерв; повна підтримка геймпада (DualShock/DualSense), мишка.
- У бою: вибір свого загону й цілі — зʼєднати групи в потрібному порядку.
- Між раундами: вибір локації на мапі, вибір картки з трьох, керування колодою (апгрейд, продаж).
- Undo з 1.2 (грудень 2025) — глибина й обмеження (?).

## Вікна, меню, HUD
- `main-menu` (?) → `character-select`: фракція — Duchy, Republic, Order (+ DLC Tribe, North) → `difficulty-select`: п'ять складностей до Nightmare; режими Classic, Trials, Endless, Ascension (`mode-select`).
- `map-window` — розгалужена мапа акту: ворожі, мирні й бонусні локації (Guild, Depot, Trading Fair, University, Expedition Port, Fortune Teller…), бос у кінці.
- `game-screen` — шахта 8×13, `next-tile-preview` на три фігури, `hold-slot`, лічильники ресурсів (їжа, дерево, золото, камінь), оборона герцогства, загони на будівлях.
- Бій: зʼєднання груп, `+ui:battle-preview` — превʼю результату (опція з 1.1.0).
- `choose`-вікно (`upgrade-window`): одна з трьох карток після раунду; `+window:deck-window` — огляд колоди з апгрейдом і продажем; `shop-window` — ринок і гільдії.
- `end-screen` забігу, дерево прогресу й місії фракцій (`custom-window`), `achievements-window` (181 досягнення Steam).

## Фічі поза полем
- `meta-progression`: понад 100 місій відкривають картки, ресурси, здоровʼя; квести кожної фракції; дерево прогресу з Banish (прибрати картки з пулу).
- Режими: `mode-classic` з `difficulty-presets` (5 рівнів), Trials, `mode-endless` (з 08.2025: четвертий акт, недобиті вороги шкодять напряму), Ascension — 10 щаблів модифікаторів (1.2).
- Колода: 110+ карток будівель і технологій; рероли (безплатні за кожні 10 відкритих карток, далі — за золото); найманці (до 8); Constellations — сім сил, що заряджаються розкладанням фігур (08.2025).
- Боси (по одному на акт, з 1.2 — випадковий з пари): The Wall, The Keep, The Dungeon; нові — The Gate (ділить поле), The Fortification (бойові колісниці), The Basilica (краде загони).
- `cloud-save`, `gamepad-support`, 12 мов, `undo` (1.2), налаштування швидкості падіння.

## Варіації й родичі
- Родичі в сімʼї: [Tetris](tetris.md) — те саме падіння, але ряди зникають; [Land Maker](land-maker.md) — кольорові фігури складаються в будівлі; [Hatris](hatris.md) — падіння з іншими предметами замість тетроміно; [Dungeon Raid](dungeon-raid.md) — інша сітково-роглайкова гібридизація.
- Поза сімʼєю: Dorfromantik і Kingdomino — бонуси за сусідство місцевостей; Slay the Spire — колода й мапа забігу.
- **Осі варіацій**: що робить повний ряд — зникає (Tetris) / лишається й дає ресурс (Drop Duchy) / підраховується в кінці; хто ставить ворогів — гра / сам гравець; бій — автоматичний / порядок обирає гравець; час — справжнє падіння / вільне розкладання (+ undo).

## Цікавинки для курсу
- Падіння тетроміно з резервом, трьома наступними й затримкою фіксації — 🥉 (класика, але повна).
- Повний ряд як «розвідка»: підрахунок ресурсів за типом плиток без очищення — ☘️.
- Ефекти будівель за сусідством і радіусом (Farm міняє поля на ниви, Watchtower рахує поля/ниви, Alarm Tower — вирівнювання з ворогами) — 🌳 кожен; рушій ефектів-плагінів — 🥈.
- Бій загонів: віднімання сил, трикутник типів ×1.5, злиття з типом більшої групи, порядок ходів — 🌳; розвʼязувач «найкращий порядок бою» — 🥇.
- Колода з апгрейдом/продажем і вибором 1 з 3 — 🥉.
- Розгалужена процедурна мапа з вузлами й компромісом «мирно, але бос сильніший» — 🥈.

## Мапа на каталог
- Є: `gravity-fall`, `polyomino-placement`, `next-queue` ↔ три наступні; `move-by-input`, `keyboard-controls`; `cell-transform` ↔ Farm, Wood Clearer; `round-currency` ↔ ресурси раунду; `shop-between-levels` ↔ ринки й гільдії; `shop-buyback` ↔ продаж карток; `difficulty-levels`; `world-map` + `map-window`; `character-select` ↔ фракції; `game-screen`; `save-progress`.
- Повтори з корпусу: `+hold-piece`, `+lock-delay`, `+terrain-bonus`, `+adjacency-buff`, `+deck-builder`, `+deck-draw`, `+run-meta-carry`, `+meta-unlocks`, `+mission-goals`, `+boss-fight`, `+branching-campaign`, `+weapon-triangle`, `+damage-preview`, `+ascension-levels`.
- **Нема** → пропозиції карток:
  - `+row-explore-yield` «Повний ряд не зникає, а дає ресурс за кожну плитку» · entities/interact · ☘️.
  - `+group-merge-combat` «Бій груп: віднімання сил, перевага типу ×k, злиття бере тип більшої» · entities/combat · 🌳.
  - `+enemy-pieces-player-placed` «Ворожі будівлі приходять фігурами, і ставить їх сам гравець» · entities/spawn · 🌳.
  - `+peaceful-node-tradeoff` «Мирний вузол мапи: спокійний раунд за сильнішого боса» · levels/progression · ☘️.
  - `+card-upgrade`, `+card-reroll`, `+fall-speed-setting`, `+undo-step` (undo у падаючій грі).

## Пропозиції до словників
- `+trigger:row_complete` — повний ряд без очищення (окремо від `pattern(row_full)`, що в Tetris означає зникнення).
- `+effect:explore_row` — ряд розвідано: зібрати ресурс з кожної плитки.
- `+effect:recruit(building, troop, n)` — будівля додає загін за умовою.
- `+cond:type_advantage(a, b)` — тип A має перевагу над B (трикутник).
- `+ui:battle-preview` — превʼю результату бою до підтвердження.
- `+window:deck-window` — огляд колоди з апгрейдом і продажем карток.
- `+card:row-explore-yield`, `+card:group-merge-combat`, `+card:enemy-pieces-player-placed`, `+card:peaceful-node-tradeoff`.

## Джерела
- ⭐ [Steam: Drop Duchy](https://store.steampowered.com/app/2525310/) — опис, жанрові теги, дата, видавці, 12 мов, 181 досягнення, трейлер і знімки.
- [Steam News](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2525310&count=40&maxlength=3000) — DEVLOG #1 (розвідка рядів, 3 і 10 їжі), #2 (мапа, картки, апгрейд/продаж), #4 (гори, Minimum Flow), #5 (оборона, ремонт золотом), #6 (боси, складності), патчі 1.0.1–1.2 (затримка фіксації, швидкість падіння, undo, Endless, Ascension, DLC).
- [TheSixthAxis: огляд](https://www.thesixthaxis.com/2025/05/06/drop-duchy-review/) — 8×13, три наступні фігури, резерв, ряди не зникають, Watchtower/Siege Camp/Alarm Tower, трикутник військ ×1.5, злиття, боси.
- [Rogueliker: огляд](https://rogueliker.com/drop-duchy-review/) — ворожі будівлі ставить гравець, три типи військ, мапа.
- YouTube: пошук «Drop Duchy gameplay».

## Непевне
- (?) Повний трикутник: огляди кажуть «легкі бʼють стрілків» і «стрілки бʼють важких»; що важкі бʼють легких — висновок, не цитата.
- (?) Розмір бонусу за кілька рядів одним ходом, кількість фігур на раунд (у мирних — «20-с-чимось»), стартова оборона — чисел не бачив.
- (?) Чи є жорстке скидання (hard drop) і окрема кнопка прискорення.
- (?) Що лишається на полі між раундами — у джерелах прямо не сказано (схоже, кожна локація — нове поле).
- (?) Undo в 1.2: глибина й чи працює після фіксації фігури.
