---
title: Treasure 'n Trio
slug: treasure-n-trio
aka: [Treasure n Trio, TnT]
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
  - {kind: itch, url: "https://tntstudio.itch.io/treasure-n-trio-demo", best: true, note: "демо на 30 рівнів (Windows) і девлог із правилами елементів кожного світу"}
  - {kind: steam, url: "https://store.steampowered.com/app/3214530/Treasure_n_Trio/", note: "реліз 9.10.2025; опис трьох героїв, сайд-квести, скарби"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3214530&count=30&maxlength=0", note: "патчноути: назви світів, монстри, підказки, перемикання 1/2/3, перемотування"}
  - {kind: other, url: "https://tntstudio.itch.io/treasure-n-trio-demo/devlog/837954/thinking-with-portals", note: "дзеркала-телепорти й маріонетка"}
  - {kind: other, url: "https://tntstudio.itch.io/treasure-n-trio-demo/devlog/861173/ka-boom", note: "факел, порох, динаміт"}
  - {kind: other, url: "https://tntstudio.itch.io/treasure-n-trio-demo/devlog/866114/goblin-miners", note: "гоблін-шахтар, кайло, високий факел"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Treasure+n+Trio+gameplay", note: "пошук; геймплей і трейлер"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, push-object, party-switch, teleport, explode-area, destructible-blocks, chase-player, touch-death, level-select, sequential-levels, rewind, restart-level, skip-level, threat-range, telegraph-marker, controls-remap, language-picker, sound-effects, background-music, +variable-player-powers, +heroes-as-objects, +mirror-portal-push, +mimic-copy, +delayed-mimic, +linked-death, +fuse-trail, +tool-durability, +optional-challenges, +treasure-collection, +hint-reveal, +observation-mode, +level-name-hint]
proposes: ["+effect:ignite", "+effect:mimic", "+trigger:on_fire", "+card:mirror-portal-push", "+card:delayed-mimic", "+card:linked-death", "+card:observation-mode", "+window:treasure-showcase", "+feature:side-quests"]
author: opus
date: 2026-11-23
---

# Treasure 'n Trio — Sokoban утрьох: воїн трощить, злодій не боїться пасток, боягуз-маг телепортується, а кожен світ додає свою іграшку — дзеркала, порох, гоблінів, скелетів

## Суть
Покрокова Sokoban-гра соло-розробника TNT (Корея): по клітинах ходять по черзі три герої з різними здібностями — **воїн** «вирішує все грубою силою», **злодій** «ігнорує більшість небезпек», **маг-боягуз** телепортується. Розробник прямо каже: одним героєм рівень не пройти. Девʼять тематичних світів (ліс, пляж, лава, сніг, катакомби, дзеркальний палац, шахта, замок…) приносять власні елементи й монстрів, яких можна обходити, вбивати або використовувати. За рівні — скарби з описами, а для охочих — сайд-квести з обмеженнями.

## Поле і час
- Квадратна сітка, вид згори, рівень — одна кімната з мінімапою на екрані вибору.
- Хід = крок активного героя; монстри реагують покроково (переслідують у радіусі, телеграфують удари).
- Демо — 30 рівнів; у релізі світи по ~20 рівнів (план автора — 180) плюс «Extra»-рівні (номери до Extra 34).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Воїн | player | сила | груба сила: трощить (високий факел) і бʼється (?) |
| Злодій | player | маска | ігнорує більшість небезпек; штовхає високий факел; маску знімає ліхтар скелета-вартового |
| Маг | player | — | телепортується (?); штовхає високий факел |
| Ящик, камінь, крижаний куб | object | — | штовхаються на 1 |
| Шипи | hazard | активні / неактивні | шкодять героям (злодію — ні (?)) |
| Натискна плита, пристрої | switch | лінії зʼєднань | керують пристроями; звʼязки видно в режимі спостереження |
| Дзеркало-телепорт | gate | пара | герой виходить з іншого дзеркала в тому ж напрямку; перешкоду на виході виштовхує |
| Маріонетка | enemy | привʼязана до дзеркала | повторює рухи героя, що стоїть на дзеркалі; її смерть убиває героя |
| Двійник (Doppelgänger) | enemy | затримка | коли герой на дзеркальній підлозі — повторює його рухи із затримкою; невразливий |
| Факел | object | лічильник поштовхів | підпалює порох; не береться в руки; зникає після N поштовхів |
| Високий факел | object | — | штовхають злодій і маг; воїн розбиває → звичайний факел з обмеженим життям |
| Порох | terrain | горить / ні | вогонь біжить смугою; гасне від кроку чи накритого обʼєкта |
| Динаміт | object | — | від вогню вибухає, прибирає всі обʼєкти навколо |
| Гоблін-шахтар | enemy | радіус, інструмент | переслідує героя в радіусі, обходить шипи; гинучи, лишає інструмент |
| Кайло | pickup | 3 удари | руйнує будь-який обʼєкт, крім стін; зникає після трьох |
| Скелети-вартовий / дуелянт / ліч | enemy | ціль, оглушення | «злі версії» трійці; ліч телеграфує атаку |
| GunCrab | enemy | лінія прицілу | стріляє по лінії; зону ураження показано |
| Привид | enemy | невразливість | перемикає стан невразливості (?) |
| Валуни-пастки, вартові | hazard | — | елементи замку (?) |
| Квіти | mark | — | сайд-квест «наступи на кожну квітку» |
| Скарб | pickup | опис | збирається за рівень (?), видно у скарбниці |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(active_hero, dir)`.
- КОЛИ `contact(active_hero, box)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(switch_hero)` → ТО `custom: «активним стає інший герой»`; неактивні стоять на полі як перешкоди (?).
- КОЛИ `contact(thief | wizard, tall_torch)` → ЯКЩО `free(cell_behind)` → ТО `push`.
- КОЛИ `contact(warrior, tall_torch)` → ТО `transform(tall_torch, torch)` — розбитий факел стає звичайним з обмеженим життям.
- КОЛИ `contact(hero, torch)` → ТО `push`, `counter(torch_pushes, +1)`; КОЛИ `counter(torch_pushes, >=, n)` → ТО `disappear`.
- КОЛИ `contact(torch, black_powder)` → ТО `custom: «підпалити»`; КОЛИ `tick` вогню → ТО `custom: «вогонь переходить на сусідній порох»`.
- КОЛИ `enter(hero | object, burning_powder)` → ТО `custom: «вогонь гасне»`.
- КОЛИ `contact(fire, dynamite)` → ТО `explode(area_3x3)`, `disappear` усіх обʼєктів навколо.
- КОЛИ `enter(hero, mirror)` → ТО `teleport(hero, mirror_pair)` з тим самим напрямком; ЯКЩО `occupied(exit, object)` → ТО `push` перешкоди; ЯКЩО перешкоду не зсунути → `custom: «перешкода ламається або героя розчавлено»`, `lose`.
- КОЛИ `input(dir)` → ЯКЩО `state(hero, on_mirror)` → ТО `move(puppet, dir)` (маріонетка копіює); КОЛИ `died(puppet)` → ТО `lose`.
- КОЛИ `state_on(hero, on_mirror_floor)` → ТО `custom: «двійник повторює рухи героя із затримкою»`; КОЛИ `died(doppelganger)` → ТО `lose`.
- КОЛИ `turn_end` → ЯКЩО `in_range(goblin, hero, r)` → ТО `move(goblin, toward hero)` в обхід шипів; КОЛИ `died(goblin)` → ЯКЩО `free(cell)` → ТО `spawn(tool)`.
- КОЛИ `contact(hero_with_pickaxe, object)` → ЯКЩО `not cell(target, wall)` → ТО `disappear_b`, `counter(pickaxe, -1)`; після трьох — `disappear(pickaxe)`.
- КОЛИ `in_range(skeleton_watcher, thief, lantern)` → ТО `clear_state(thief, mask)`.
- КОЛИ `contact(enemy | hazard, hero)` → ТО `lose` (злодій ігнорує більшість пасток (?)).
- Перемога: рівень пройдено (умова — до скарбу / виходу, (?)) · Поразка: загибель героя, маріонетки чи двійника → перемотати назад. · Сайд-квести: ліміт ходів, поштовхів, телепортів, без убивств, обмеження руху, «усі квіти».

## Керування і ввід
- Стрілки / WASD — крок; утримання — безперервний рух; C — наступний герой; 1 / 2 / 3 — конкретний герой.
- Перемотування назад (з ефектом «маг повертає час»), рестарт; часткова підтримка геймпада, перепризначення клавіш.

## Вікна, меню, HUD
- `level-select` — мінімапа кожного рівня, статус проходження, цілі сайд-квестів, зібрані скарби (у демо — лінійний порядок).
- `game-screen`: поле, назва рівня на старті (часто з підказкою), портрети героїв (?).
- `custom-window` — режим спостереження: зони атак монстрів, лінії прицілу, зʼєднання пристроїв.
- `pause-menu`: Hint (для частини рівнів, з v1.2.0), керування, пропуск рівня, налаштування.
- `custom-window` — скарбниця (Trove): зібрані скарби з описами.
- Катсцени: інтро, зустріч героїв, фінал.
- `settings-window`: мова (11 мов), гучність, клавіші; скидання збереження.

## Фічі поза полем
- Сайд-квести — ті самі рівні з обмеженнями (ходи, поштовхи, телепорти, без убивств, заборонені клітини, «наступи на всі квіти»).
- Скарби за рівні + скарбниця з описами; Extra-рівні з вирізаних і бонусних задумів.
- Підказки (Menu → Hint), пропуск рівня, перемотування з прискоренням, режим спостереження.
- 14 досягнень Steam, Steam Cloud; демо на itch і Steam.

## Варіації й родичі
- Родичі: `thinky/heroes-of-sokoban` (воїн / злодій / маг на одному полі — найближчий предок за задумом), `push-slide/adventures-of-lolo` (монстри як інструмент), The Lost Vikings (гравці порівнюють), `push-slide/soko-spectacle` і `push-slide/the-flames` (вогонь у Sokoban).
- Осі варіацій:
  - **герої**: один / троє з різними дозволами на штовхання, руйнування й небезпеки;
  - **світ = набір елементів**: дзеркала й копії, вогонь і вибухи, лід, лава, скелети;
  - **челендж поверх рівня**: лише пройти / сайд-квест з обмеженням.

## Цікавинки для курсу
- Матриця «герой × обʼєкт → що можна» (штовхнути, розбити, пройти пастку) як таблиця дозволів — 🌳.
- Дзеркало-телепорт зі збереженням напрямку й виштовхуванням перешкоди на виході — 🌳.
- Двійник із затримкою (черга ходів героя) і «його смерть — твоя смерть» — 🥉.
- Порох: поширення вогню смугою по тіках, гасіння кроком чи обʼєктом, динаміт — 🥉.
- Гоблін, що переслідує в радіусі й обходить шипи (BFS з забороненими клітинами) — 🥉.
- Кайло з 3 зарядами — ☘️; сайд-квести як перевірка обмежень поверх того самого рівня — 🌳.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`; `push-object`; `party-switch` ↔ три герої; `teleport` ↔ дзеркала й маг; `explode-area` ↔ динаміт; `destructible-blocks` ↔ кайло, високий факел; `chase-player` ↔ гоблін; `touch-death`; `level-select` + `sequential-levels`; `rewind`, `restart-level`, `skip-level`; `threat-range` + `telegraph-marker` ↔ GunCrab і ліч; `controls-remap`, `language-picker`; `sound-effects`, `background-music`.
- **Нема** → пропозиції карток:
  - `+variable-player-powers`, `+heroes-as-objects`, `+mimic-copy`, `+fuse-trail`, `+optional-challenges`, `+hint-reveal` — уже пропоновані.
  - `+mirror-portal-push` «Портал зберігає напрямок і виштовхує перешкоду з виходу» · entities/interact · 🌳.
  - `+delayed-mimic` «Копія повторює рухи із затримкою N» · entities/move · 🥉.
  - `+linked-death` «Смерть копії = смерть оригіналу» · game-logic/lose · ☘️.
  - `+tool-durability` «Інструмент на N використань» · entities/state · ☘️.
  - `+observation-mode` «Режим перегляду зон атак і зʼєднань» · interface/hud · 🌳.
  - `+treasure-collection`, `+level-name-hint` — скарб за рівень і назва рівня як підказка.

## Пропозиції до словників
- `+effect:ignite` — підпалити (факел → порох); уже кандидат корпусу.
- `+effect:mimic` — повторити рух іншої сутності (маріонетка, двійник).
- `+trigger:on_fire` — клітина чи обʼєкт загорілись (динаміт).
- `+card:mirror-portal-push`, `+card:delayed-mimic`, `+card:linked-death`, `+card:observation-mode` — див. «Мапа на каталог».
- `+window:treasure-showcase` — скарбниця зібраних предметів з описами.
- `+feature:side-quests` — той самий рівень з додатковими обмеженнями.

## Джерела
- ⭐ [itch.io: Treasure 'n Trio — Demo](https://tntstudio.itch.io/treasure-n-trio-demo) — опис трійці, 30 рівнів демо, список девлогів.
- [Steam](https://store.steampowered.com/app/3214530/Treasure_n_Trio/) — реліз 9.10.2025, «You can't solve the puzzles using just one character», сайд-квести, скарби.
- [Steam News (патчноути)](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3214530&count=30&maxlength=0) — назви світів, скелети, GunCrab, привид, маска злодія, підказки, 1/2/3 і C, утримання руху, перемотування.
- Девлоги: [дзеркала й маріонетка](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/837954/thinking-with-portals), [двійник](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/841768/welcome-to-the-mirror-palace), [факел, порох, динаміт](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/861173/ka-boom), [гоблін, кайло, високий факел](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/866114/goblin-miners), [замок і скелети](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/918629/the-skeleton-trio-miscellaneous), [сайд-квести й екран вибору](https://tntstudio.itch.io/treasure-n-trio-demo/devlog/960958/treasure-n-trio-level-balancing-and-other-stuff).
- YouTube: пошук «Treasure n Trio gameplay».

## Непевне
- (?) Точні здібності героїв (що саме трощить воїн, які пастки ігнорує злодій, куди телепортується маг) — лише слогани Steam і окремі патчноути; демо не запускав.
- (?) Умова проходження рівня (вихід, скарб чи інше) і чи неактивні герої — перешкоди.
- (?) Відповідність девлог-назв світів (Catacombs, Mirror Palace, Mine, Castle) релізним (Creepy Crypt, Hollow Hall, Gritty Grounds, Rattly Regal) — за змістом, не перевірено.
- (?) Радіус вибуху динаміту («all surrounding objects») — 3×3 — припущення.
