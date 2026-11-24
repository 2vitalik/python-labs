---
title: Pit People
slug: pit-people
aka: []
family: tactics
also: []
klass: figure
axes:
  field: hex
  time: turn
  opponent: coop
  info: full
  random: runtime
  goal: state
year: 2018
platforms: [Windows, Xbox One]
links:
  - {kind: other, url: "https://worthplaying.com/article/2018/4/11/reviews/108196-pc-review-pit-people/", best: true, note: "огляд-розбір: керуєш лише рухом, ціль і удар обирає ШІ; сітка + клітка ловлять останнього ворога; місто, кооп, Pit, permadeath, рівень посеред бою"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Pit_People", note: "гекс-арени, обмежений рух, лідер з баффами, спорядження змінює дальність і рух, вербування полонених; дати й платформи"}
  - {kind: steam, url: "https://store.steampowered.com/app/291860/Pit_People/", note: "трейлер; режими: сюжет 1P, кооп 2P локально й онлайн, локальна арена 2v2, онлайн 2v2 у Pit; permadeath; 1500+ розблокувань"}
  - {kind: other, url: "https://blog.thebehemoth.com/?p=15722", note: "блог розробників: класи зброї людей, шоломи й молоти, вага спорядження, два удари легкого меча, лучники й 2 гекси, позначки AoE, сітка-вербувальник Софії"}
  - {kind: other, url: "https://news.xbox.com/en-us/2016/03/01/pit-people-hands-on-preview/", note: "превʼю: гексова сітка, до 6 активних бійців, армія до 100, кооп і PvP-арена"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Pit+People+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 55
mechanics: [hp-damage, melee-vs-ranged, explode-area, status-effects, unit-xp-skills, inventory-items, shop-between-levels, shop-window, world-map, map-window, fog-of-war, permadeath, difficulty-levels, online-multiplayer, hover-highlight, telegraph-marker, destroy-all-enemies, ai-opponent, game-screen, main-menu, end-screen, character-select, +hex-grid-render, +auto-attack-in-range, +random-target, +move-then-attack, +simultaneous-movement, +net-disable, +recruit-defeated, +capture-last-enemy, +leader-buff, +weight-speed, +armor-absorb, +armor-shred, +friendly-fire, +local-coop, +random-encounter, +town-hub, +party-presets, +weather-modifiers]
proposes: ["+axis:control", "+effect:auto_attack", "+cond:last_enemy", "+effect:capture", "+ui:attack-preview", "+ui:aoe-warning", "+window:town-screen", "+feature:party-presets", "+card:auto-attack-random-target", "+card:capture-last-enemy", "+card:leader-buff"]
author: opus
date: 2026-11-23
---

# Pit People — гекс-тактика, де ти лише ставиш бійців на клітини, а бʼються вони самі

## Суть
Покрокова тактика The Behemoth на гексових аренах із загоном до шести бійців. Гравець **керує лише рухом**: обирає кожному бійцю гекс, а після руху боєць сам атакує ворога в зоні досяжності — ціль обирає ШІ, а з кількох — випадково. Тому вся тактика — у позиціюванні: кого поставити поруч із ким, щоб удари полетіли туди, куди треба. Армія росте **полоненими**: сітка знерухомлює ворога, і останнього живого на полі можна забрати в клітку, а в місті він стає твоїм бійцем.

## Поле і час
- Бій — арена з гексів; перешкоди на арені обмежують, куди можна стати (Wikipedia).
- Хід сторони: гравець розставляє всіх своїх бійців, підтверджує — і вони діють разом; потім так само ходить ворог (Worthplaying).
- Рух обмежений дальністю бійця; лучник проходить щонайменше 2 гекси, якщо не оглушений, не сповільнений і не зловлений (блог Behemoth).
- Поза боєм — світова мапа з гексів і туманом війни, яким їде віз загону: випадкові зустрічі, квести, арени Pit, місто-хаб.
- Видно все поле бою; випадковість — у виборі цілі з кількох, у шансі оглушення й у погодних подіях.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Боєць загону (люди, циклопи, тролі, кекси, роботи, вампіри…) | piece | серця HP, зброя, шолом, вага спорядження, рівень | іде на обраний гекс у межах руху; після руху сам бʼє ворога в зоні |
| Лідер | piece | баффи | один боєць загону, якого гравець призначив лідером; отримує баффи |
| Мечник (легкий меч) | piece | легкий, + до ухилу | два удари за хід: двічі по одному або по разу двом сусідам |
| Молотобоєць (молот) | piece | — | бʼє по броні, «ламає» шолом |
| Метальник сокир | piece | більший шанс оглушити | бʼє здалеку, але може й впритул |
| Лучник (легкий / середній лук, мортира) | piece | дальність, кількість стріл | стріляє з-поза ближнього бою; що більше рухався, то менше пострілів; вразливий упритул |
| Кекс (Cupcake) | piece | — | кидає глазур у союзників — лікує |
| Софія з сіткою-вербувальником | piece | сітка в другій руці | ловить сіткою здалеку: ціль знерухомлена щонайменше на хід |
| Клітка | supply | купується в місті | потрібна, щоб забрати полоненого з поля |
| Шолом | supply | вага | броня проти ударів; важкий шолом зменшує стати носія |
| Ворог (роботи, вампіри, кекс-люди…) | enemy | серця HP | ходить і бʼє за тими самими правилами у свою фазу |
| Еліта світової мапи | enemy | — | сильніший бій на мапі; вразлива до нітро (Update 6b) |
| Шипи | hazard | — | шкода тому, хто стоїть на гексі, після кожного ходу (?) |
| Павутина спайдаура | hazard | — | ловить бійця (?) |
| Буря ведмежої крові | hazard | випадково | подія у випадкових боях (Update 7) |
| Віз загону | player | позиція на світовій мапі | їде мапою; вороги можуть за ним гнатися |

## Правила (КОЛИ → ЯКЩО → ТО)
Хід гравця:
- КОЛИ `input(select, unit)` → ТО `custom: «підсвітити гекси руху»`; КОЛИ `input(hover, hex)` → ТО `custom: «показати, кого боєць зможе атакувати з цього гекса»`.
- КОЛИ `input(hex)` → ЯКЩО `path_exists(unit, hex)` і `in_range(unit, hex, move)` → ТО `custom: «призначити бійцю гекс-ціль»`; інакше `block`.
- КОЛИ `input(confirm)` → ТО `move(all_units, targets)` — усі бійці гравця рушають разом.
- КОЛИ `after(move)` → ЯКЩО `in_range(unit, enemy, range)` → ТО `custom: «боєць сам атакує одного ворога в зоні»`, `damage(enemy, n)`; ЯКЩО ворогів у зоні кілька → `custom: «ціль обирається випадково»`.
- КОЛИ `turn_end(player)` → ТО `custom: «ворожа сторона: рух, потім автоатаки за тими самими правилами»`, далі `turn_start(player)`.

Зброя і спорядження:
- Легкий меч: КОЛИ `custom: «атака легким мечем»` → ТО `damage(target, n)` двічі — обидва удари в одного ворога або по одному двом сусідам.
- КОЛИ `custom: «удар по ворогу»` → ЯКЩО `has(target, helmet)` → ТО `custom: «шолом поглинає частину шкоди»`; молот — `custom: «ламає броню»`.
- Метальні сокири: КОЛИ `custom: «удар сокирою»` → ЯКЩО `prob(p)` → ТО `stun(target, 1)`.
- Лучник: КОЛИ `custom: «лучник рухався цього ходу»` → ТО `custom: «менше стріл за хід»`.
- Вага: КОЛИ `custom: «на бійця надягли важке спорядження»` → ТО `speed(unit, -n)` або `custom: «менше шкоди / нижчі стати»`.
- AoE: КОЛИ `phase_start(plan)` → ТО `mark(hexes, aoe_warning)`; КОЛИ `custom: «вибух»` → ТО `explode(area)`, `damage(all_in_area, n)` — і своїх теж.
- Кекс: КОЛИ `custom: «хід кекса»` → ЯКЩО `in_range(cupcake, ally, range)` → ТО `heal(ally, n)`.
- Шипи: КОЛИ `turn_end(side)` → ЯКЩО `occupied(spikes, unit)` → ТО `damage(unit, n)` (?).

Полон і прогрес:
- КОЛИ `custom: «сітка влучила»` → ТО `stun(target, ≥1)` — ціль не ходить щонайменше хід.
- КОЛИ `count(enemy, ==, 1)` → ЯКЩО `has(party, cage)` і `custom: «боєць із сіткою має останнього ворога в зоні»` → ТО `custom: «полон: ворог зникає з поля в клітці»`.
- КОЛИ `custom: «загін привіз полоненого в місто»` → ТО `set_side(captive, player)` — новий боєць у пулі; обмеження за рівнем полоненого нема.
- КОЛИ `custom: «боєць діє в бою»` → ТО `counter(xp, +n)`; КОЛИ `counter(xp, >=, threshold)` → ТО `custom: «level-up просто посеред бою»`.
- КОЛИ `hp_zero(unit)` → ТО `disappear`; ЯКЩО `mode(permadeath)` → ТО `custom: «боєць мертвий назавжди»`.
- Перемога: `all_gone(enemy)` → `win` (арену очищено) або ціль квесту · Поразка: загін знищено (?) · Рахунку нема; нагорода — лут, золото, полонені.

## Керування і ввід
- Геймпад або миша: обрати бійця → курсором гекс-ціль (підсвічено досяжні гекси й кого звідти можна вдарити) → наступний боєць → підтвердити хід.
- Обирати ціль атаки чи «не атакувати» не можна — лише місце, де стоїть боєць.
- Кооп: кожен гравець веде свою частину загону (до трьох бійців у Worthplaying; «12 між напарниками» у превʼю — (?)).
- Між боями: віз на світовій мапі — рух вузлами; у місті — крамниці, найм, склад загону.

## Вікна, меню, HUD
- `main-menu`: сюжет (1P / кооп 2P), Pit (PvP), налаштування.
- `map-window` — світова гексова мапа з туманом, віз, квести, арени Pit, місто.
- `custom-window` «місто» (town-screen): `shop-window` (клітки, спорядження, найманці), керування загоном і пресети складу.
- `character-select` — склад загону перед боєм, вибір лідера.
- `game-screen` — гексова арена; HUD: серця HP над бійцями, підсвітка руху, превʼю атаки при наведенні, попередження AoE на гексах, кнопка кінця ходу.
- `end-screen` — підсумок бою: лут, досвід, полонені.
- `difficulty-select` (?) — звичайна / insane; перемикач permadeath (некролог у режимі Permadeath, Update 7).
- `lobby-window` — онлайн-кооп і PvP Pit.
- Переходи: `main-menu` → `map-window` ↔ місто / бій (`game-screen` → `end-screen`) → `map-window`.

## Фічі поза полем
- Сюжетна кампанія з побічними квестами, випадковими зустрічами й аренами Pit (швидкий досвід і полонені).
- `mode-coop` — 2 гравці, локально й онлайн; `mode-versus` — локальна арена 2v2 і онлайн 2v2 у Pit (до 4 гравців); турніри спільноти.
- `meta-progression`: 1500+ розблокувань спорядження й косметики, рівні бійців, армія з полонених.
- `mode-hardcore`: permadeath — мертвий боєць зникає назавжди; складність insane.
- `party-presets` — збережені склади загону для швидкої зміни (Worthplaying).

## Варіації й родичі
- [Into the Breach](into-the-breach.md) — повна протилежність: усе видно й детерміновано; [Hoplite](hoplite.md) — атаки теж «самі» від положення героя.
- [Dota Auto Chess](../tower-lanes/dota-auto-chess.md) і [Teamfight Tactics](../tower-lanes/teamfight-tactics.md) — автобій: гравець лише розставляє, але там увесь бій без участі гравця.
- [Hero Academy](hero-academy.md) — дрібна PvP-арена з класами зброї; Castle Crashers — попередня гра студії, звідси гумор і кооп.
- **Осі варіацій**: контроль атаки «обираєш ціль (XCOM) / лише рух, ціль сама (Pit People) / лише розстановка (автошахи)» · вибір цілі ШІ «найближча / найслабша / випадкова з кількох» · вербування «за гроші / розмова / полон останнього ворога».

## Цікавинки для курсу
- Автоатака після руху: зібрати ворогів у зоні дальності й обрати одного випадково — 🌳 (`in_range` + `random.choice`).
- Превʼю «кого вдарю з цього гекса» при наведенні: та сама функція зони, викликана для гіпотетичної позиції — 🥉 (перевикористання логіки для UI).
- Одночасний рух загону: конфлікти, коли двоє хочуть на один гекс — 🥉.
- Полон: умова «останній ворог + сітка влучила + є клітка» → зміна сторони після бою — 🌳.
- Вага спорядження як штраф до руху й шкоди — ☘️.
- Позначки AoE на гексах у фазі планування з дружнім вогнем — 🌳.

## Мапа на каталог
- Є: `hp-damage` · `melee-vs-ranged` ↔ мечі / луки · `explode-area` ↔ мортира, вибухи · `status-effects` ↔ оглушення, сповільнення, сітка · `unit-xp-skills` ↔ рівні бійців · `inventory-items` ↔ зброя й шоломи · `shop-between-levels` + `shop-window` ↔ місто · `world-map` + `map-window` ↔ світова мапа · `fog-of-war` ↔ туман на мапі · `permadeath` · `difficulty-levels` · `online-multiplayer` · `hover-highlight` ↔ превʼю атаки · `telegraph-marker` ↔ позначки AoE · `destroy-all-enemies` · `ai-opponent` · `game-screen` · `main-menu` · `end-screen` · `character-select`.
- **Нема** → пропозиції карток:
  - `+auto-attack-random-target` «Після руху атака сама; з кількох цілей — випадкова» · entities/combat · 🌳.
  - `+capture-last-enemy` «Останнього ворога на полі можна забрати в полон» · game-logic/win · 🌳.
  - `+leader-buff` «Обраний лідер загону отримує баффи» · entities/combat · ☘️.
  - `+party-presets` «Збережені склади загону» · interface/menus · ☘️.
  - Повтори з корпусу: `+hex-grid-render`, `+auto-attack-in-range`, `+random-target`, `+move-then-attack`, `+simultaneous-movement`, `+net-disable`, `+recruit-defeated`, `+weight-speed`, `+armor-absorb`, `+armor-shred`, `+friendly-fire`, `+local-coop`, `+random-encounter`, `+town-hub`, `+weather-modifiers`.

## Пропозиції до словників
- `+axis:control` — значення `move-only`: гравець задає лише позицію, дія виконується сама (між `direct` і `indirect`).
- `+effect:auto_attack` — сутність сама атакує ціль у зоні після руху.
- `+cond:last_enemy` — на полі лишився один ворог (умова полону).
- `+effect:capture` — ворог іде з поля в полон і пізніше стає своїм (не те саме, що `set_side` одразу).
- `+ui:attack-preview` — при наведенні на гекс видно, кого звідти вдариш; `+ui:aoe-warning` — позначка майбутнього вибуху на гексі.
- `+window:town-screen` — місто-хаб із крамницями й загоном (є й у Sunderfolk).
- `+feature:party-presets` — пресети складу загону.
- `+card:auto-attack-random-target` · `+card:capture-last-enemy` · `+card:leader-buff`.

## Джерела
- ⭐ [Worthplaying: PC Review — Pit People](https://worthplaying.com/article/2018/4/11/reviews/108196-pc-review-pit-people/) — лише рух, автоатака, помилки ШІ з двома цілями, сітка + клітка ловлять останнього ворога, конверсія в місті, кооп по 3 бійці, Pit до 4 гравців, permadeath і insane, туман на мапі.
- [Wikipedia: Pit People](https://en.wikipedia.org/wiki/Pit_People) — гекс-арени, обмежений рух, лідер з баффами, спорядження змінює дальність і рух, вербування полонених як основна петля, дати.
- [Steam: Pit People](https://store.steampowered.com/app/291860/Pit_People/) — режими (сюжет, кооп, 2v2), permadeath, розблокування.
- [Блог The Behemoth: Humans and Weapon Classes](https://blog.thebehemoth.com/?p=15722) — мечі, молоти, сокири, луки, шоломи, вага, позначки AoE, сітка Софії.
- [Xbox Wire: hands-on preview](https://news.xbox.com/en-us/2016/03/01/pit-people-hands-on-preview/) — гекси, до 6 бійців, армія до 100, кооп і PvP.
- Steam News (API, appid 291860) — Update 6b (еліти й нітро), Update 7 (буря ведмежої крові, некролог permadeath, павутина спайдаура, вороги женуться за возом).
- YouTube: пошук «Pit People gameplay».

## Непевне
- (?) Шипи шкодять після кожного ходу, «серце = 10 HP» — лише зі сніпетів фан-вікі (сторінки fandom віддають 402).
- (?) Як саме працює сітка: окремий удар Софії чи будь-який боєць із сіткою; чи ловить вона кого завгодно чи лише ослабленого.
- (?) Розмір загону: «до 6 активних, 12 між напарниками» (превʼю 2016) проти «до трьох бійців на гравця в коопі» (огляд 2018).
- (?) Поразка — коли загинули всі бійці, чи є відступ; що робить павутина спайдаура.
- (?) Гарпун і мортира: блог каже, що ворог «підтягується ближче», і стрілець мусить відступати — механіку не перевірено.
- (?) Пріоритет цілі ШІ, коли в зоні кілька ворогів: огляди кажуть «випадково», офіційного правила не знайдено.
