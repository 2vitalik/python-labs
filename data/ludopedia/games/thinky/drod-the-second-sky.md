---
title: "DROD: The Second Sky"
slug: drod-the-second-sky
aka: [DROD 5, DROD 5.0, TSS, "Deadly Rooms of Death: The Second Sky"]
family: thinky
also: [roguelike]
klass: avatar
axes:
  field: square
  time: turn
  opponent: ai
  info: full
  random: none
  goal: state
year: 2014
platforms: [PC (Windows/Linux/Mac), Steam]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/351320/", best: true, note: "трейлер і перелік: 30 рівнів, 500+ кімнат, понад дюжину нових елементів, мапи-континенти, редактор"}
  - {kind: official, url: "http://caravelgames.com/Articles/Games_2/TSS.html", note: "сторінка гри Caravel; знімки з підписами нових елементів"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/TheSecondSky/HackYourWay.html", note: "нова зброя: спис, кайло — у кожної своя тактика й особлива здатність"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/TheSecondSky/LetsSplitUp.html", note: "жетон темпорального розщеплення: перемотати час і діяти разом із минулим собою"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/TheSecondSky/DireConstruct.html", note: "конструкт, що періодично оживає"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/TheSecondSky/WhatsInAName.html", note: "гентрій (gentryii)"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/TheSecondSky/SeeTheWorld.html", note: "World Map — швидкі переходи між локаціями на кількох континентах"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death", note: "5.0 вийшла 21 червня 2014: нова зброя, мапи світу, скрипти, озвучення"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/elements.html", note: "довідка рушія 5.x (відкритий код): зброя, пастки, бочки, маяки, тонкий лід, розщеплення"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/monster.html", note: "бестіарій рушія: конструкти, гентрії, флаф"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/movement.html", note: "механіка руху: конструкти, порядок ходу, порядок елементів у ході"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/DRODLib/TileConstants.h", note: "код: блоки «4.0 tiles» і «5.0 tiles» — що саме додала кожна версія"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=DROD+The+Second+Sky+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [move-8dir, keyboard-controls, chase-greedy, chase-bfs, impassable-cells, destroy-all-enemies, touch-death, environment-death, explode-area, chain-reaction, push-object, button-toggle, one-way-cell, spawn-schedule, spawner-entity, respawn, party-switch, world-map, sequential-levels, in-game-editor, level-exchange, replay, undo-redo, checkpoint, minimap-radar, help-window, +sword-cell, +rotate-as-move, +movement-order, +room-memory, +crumble-floor, +toggle-spikes, +pressure-plate, +time-clone-replay, +overworld-travel, +weapon-swap-token, +stun-hit, +crush-against-wall, +dagger-step, +revive-on-clock, +invulnerable-chained, +cloud-coalesce, +puff-to-ice, +pushable-bomb, +room-reseed-beacon, +toggle-arrows]
proposes: ["+role:weapon", "+ui:threat-clock", "+ui:weapon-indicator", "+window:world-map", "+feature:temporal-split", "+feature:room-help-link", "+card:weapon-swap-token", "+card:stun-hit", "+card:crush-against-wall", "+card:dagger-step", "+card:revive-on-clock", "+card:invulnerable-chained", "+card:cloud-coalesce", "+card:puff-to-ice", "+card:pushable-bomb", "+card:room-reseed-beacon", "+card:toggle-arrows", "+axis:actors"]
author: opus
date: 2026-11-23
---

# DROD: The Second Sky — фінал серії: меч можна поміняти на кайло, спис, посох, кинджал чи колоду, а час кімнати — розщепити й діяти разом із минулим собою

## Суть
Ядро — як у [DROD](drod.md): покроковий детермінований данжен, меч у сусідній клітині, поворот — хід, зачистка кімнат. TSS (2014, рушій 5.0) завершує історію Беетро й додає «понад дюжину нових елементів»: **змінну зброю** (жетони зброї), конструктів, що оживають за годинником, невразливих гентріїв на ланцюгах, непрохідні хмари флаф і рухомих пафів, тонкий лід, вогняні пастки, шипи, порохові бочки, маяки, що знову заселяють кімнату, і **жетон темпорального розщеплення**. Між рівнями — мапи світу кількох континентів. TSS містить і все, що додали DROD 2–4; [JtRH](drod-journey-to-rooted-hold.md) описано окремо, а The City Beneath і Gunthro and the Epic Blunder у корпусі файлів не мають — їхні елементи коротко зведено другою таблицею нижче.

## Поле і час
- Кімната, хід і порядок ходу — як у [DROD](drod.md); порядок груп за довідкою: гравець → двійники (мімік, приманка, клон) → фегундо → союзні солдати → Slayer → вартові → монстри й Halph → городяни → скриптові персонажі.
- Наприкінці ходу елементи діють у фіксованому порядку: падіння з платформ → зрізана мечем смола → падіння мостів без опори → горіння запалів → ріст тернини → ріст смоли → підйом плит без ваги → загибель сіпа поза стінами → перемикання зелених дверей.
- Цикли за годинником загрози: шипи — кожні 10 ходів, конструкти оживають на 30, флаф-вентиль — 30 ходів, клуб пафа — 1 клітина за 5 ходів.
- Над рівнями — World Map: мапи кількох континентів для швидких переходів між локаціями; 30 рівнів, 500+ кімнат, кожен рівень — навколо свого елемента.

## Сутності
Нове в 5.0 (за кодом `TileConstants.h` / `MonsterType.h`, довідкою рушія й знімками Caravel):

| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Жетон зброї ×6 | switch | меч / кайло / спис / посох / кинджал / колода (caber) | наступ — поміняти поточну зброю; нова лишається до виходу з кімнати або наступного жетона |
| Посох (staff) | weapon | без вістря, не металевий | не вбиває; штовхає більшість монстрів, удар — оглушення на 1 хід; штовхає дзеркала й бочки; проходить крізь бомби, не підриваючи; оремітам байдужий |
| Колода (caber) | weapon | важка | як посох, але чавить монстра, притиснутого до стіни; удар по бомбі чи бочці підриває, але колода захищає гравця від вибуху; ранить і нерухома, як меч |
| Спис (spear) | weapon | вістря + держак | вістрям убиває випадом уперед; держаком штовхає й оглушує |
| Кайло (pickaxe) | weapon | плаский край + вістря | пласким краєм штовхає й оглушує, вістря смертельні; розбиває купи каміння големів і тернину (з коду) |
| Кинджал (dagger) | weapon | легкий | убиває й бʼє дзеркала як меч, але бʼє кроком у монстра; не захищає від більшої зброї; з ним можна ходити по люках, не обвалюючи їх |
| Конструкт | enemy | годинник до 30 | рух як аумтліх (обходить перешкоду діагоналлю), поворот без витрати ходу; «убитий» лишає непрохідні уламки й оживає на 30, доки кімнату не підкорено; остаточно — вибух, яма, глибока вода; на мілині, вимкнений, уже не оживе; на ореміти не стає |
| Гентрій (gentryii) | enemy | ланцюг за ним | невразливий до будь-якої зброї й вибухів; з ями не вилазить; іде й по діагоналі крізь вузькі місця; розуму як у таргана; його блокує будь-яка перешкода, і власний ланцюг теж; прикутий до стіни не дістає далі ланцюга |
| Флаф (хмара) | hazard | маса | інертна й непрохідна; меч проходить крізь неї; іншою зброєю штовх перетворює клітину хмари на паф і штовхає його |
| Паф (puff) | enemy | 1 клітина / 5 ходів, літає | іде прямо до найближчого живого, перешкод не обходить; дотик — гинуть обидва; загинув над водою — тонкий лід; 2×2 пафів зливаються в хмару; живі пафи не перешкоджають зарахуванню зачистки кімнати |
| Флаф-вентиль | spawner | 30 ходів | відкритий — випускає паф; накритий хмарою — хмара росте на 1 клітину в усі боки |
| Тонкий лід | terrain | на мілині чи глибокій воді | тане, щойно гравець з нього зійшов |
| Вогняна пастка | hazard | вкл / викл | вмикається сферами чи плитами; увімкнена вбиває кожного, хто на неї став, крім гентрія; голову змії вбиває, як бомба |
| Шипи (floor spikes) | hazard | кожні 10 ходів | висуваються за циклом; смертельні для всіх, хто не літає, і для гравця |
| Порохова бочка (powder keg) | object | радіус 1 | штовхається гравцем і деякими монстрами; підривається ударом зброї або запалом; ланцюг з іншими бомбами |
| Маяк заселення (seeding beacon) | switch | вкл / викл | вмикається й вимикається штовханням зброєю; якщо увімкнений, коли гравець виходить із зачищеної кімнати, — кімната знову заповнюється монстрами |
| Вимкнена силова стрілка | terrain | напрям | сфери й плити вмикають / вимикають стрілки; вимкнена пропускає в усі боки |
| Жетон темпорального розщеплення | switch | одноразовий | після наступу Tab перемотує кімнату до ходу, коли гравець на нього став; «темпоральна проєкція» повторює записані відтоді ходи, а гравець діє паралельно інакше |
| Інженер (architect) | neutral | — | будує на позначених точках, не ходячи по матеріали (будівельник ходить до станції постачання) |
| Стіни Hold Complete / Master | static | — | зникають після проходження всього hold-а (Master — ще й усіх секретних кімнат); для монстрів — завжди стіни |

З DROD 3–4 (The City Beneath, Gunthro and the Epic Blunder) — є в TSS, у корпусі окремо не описані:

| Сутність | Роль | Поведінка одним рядком |
|---|---|---|
| Глибока й мілка вода, кладки, плоти, мости, платформи над ямою | terrain | глибока — як яма; мілину переходять лише деякі істоти (голем, павук, немовля гелю); пліт і платформа рухаються, коли йти в їхній край; міст падає без опори |
| Гаряча плитка · ореміти | hazard / terrain | на гарячій гине кожен, хто простояв хід (крім літаючих і немовлят смоли); по оремітах — лише з вкладеним мечем |
| Тернина (briar) | hazard | непрохідна; від кореня росте на 1 клітину, коли вся латка дозріла; стояти на шляху росту — небезпечно |
| Дзеркало | object | штовхається; блокує й відбиває погляд ока й аумтліха; гасить запал; у мілині — кладка |
| Натискні плити ×3 · сестринські двері | switch / gate | одноразова / багаторазова / вкл-викл під вагою; сестринські двері зачиняються там, де звичайні відчиняються |
| Зілля клона · швидкості | pickup | клон — тіло, між якими перемикаєшся Tab; швидкість — два кроки за хід |
| Жетони: поворот стрілок, перемикач смола/грязь/гель, зір, сила, роззброєння, завоювання | switch | повернути всі стрілки на 45° · обміняти види маси · бачити невидиме · керувати фегундо · зняти зброю · кімната підкорюється наступом на жетон |
| Гель · адер · аумтліх · водомірки й гнізда · фегундо · камʼяний велетень | enemy | гель ріжеться лише на внутрішніх кутах; адер їсть монстрів і росте; аумтліх замороджує поглядом; гнізда кожні 10 ходів пускають водомірок; фегундо після жетона сили летить у напрямку погляду гравця, об перешкоду вибухає 3×3 і за 5 ходів відроджується з попелу; велетень 2×2 від удару мечем розпадається на големів |
| Вартові · солдати й ріжки · городяни зі станціями | enemy / ally / neutral | вартові — мечники з повним пошуком шляху; ріжок кличе союзного солдата чи бійця загону (Tab); городяни ходять між станціями |

## Правила (КОЛИ → ЯКЩО → ТО)
- Базові рух, поворот, удар, смерть від дотику, зачистка кімнати — як у [DROD](drod.md); елементи JtRH — як у [JtRH](drod-journey-to-rooted-hold.md).
- КОЛИ `enter(player, weapon_token)` → ТО `custom: «поміняти зброю на тип жетона»`; КОЛИ `leave(player, room)` → ТО зброя повертається до початкової (?).
- КОЛИ `contact(staff, monster)` → ЯКЩО `free(cell_behind)` → ТО `push(monster)`, `stun(monster, 1)`; інакше `stun(monster, 1)`.
- КОЛИ `contact(caber, monster)` → ЯКЩО `not free(cell_behind)` → ТО `disappear(monster)` — розчавлено об стіну; інакше `push(monster)`.
- КОЛИ `contact(caber, bomb|keg)` → ТО `explode(square, r)`; `custom: «гравець із колодою не гине від цього вибуху»`.
- КОЛИ `contact(staff, bomb)` → ТО `custom: «посох проходить крізь бомбу, вибуху нема»`.
- КОЛИ `input(step, dir)` → ЯКЩО `has(player, dagger)` and `occupied(cell_ahead, monster)` → ТО `disappear(monster)`, `move(player, dir)`.
- КОЛИ `contact(pickaxe, rock_pile|briar)` → ТО `disappear`.
- КОЛИ `contact(sword, construct)` → ТО `transform(construct, wreck)`; КОЛИ `counter(threat_clock, ==, 30)` → ЯКЩО `not custom: «кімнату підкорено»` and `not custom: «уламки на мілині»` → ТО `respawn(construct, wreck)`.
- КОЛИ `custom: «вибух, яма або глибока вода під конструктом»` → ТО `disappear(construct)` назавжди.
- КОЛИ `contact(any_weapon, gentryii)` → ТО `block`; вибух гентрію не шкодить.
- КОЛИ `turn_end(player)` → ТО гентрій `custom: «крок до цілі як тарган, але й по діагоналі між стінами; ланцюг тягнеться слідом і сам є перешкодою»`.
- КОЛИ `timer(5)` для пафа → ТО `move(puff, toward_nearest_living)`; ЯКЩО `blocked(puff)` → ТО стоїть.
- КОЛИ `contact(puff, living)` → ТО `disappear_both` (гравець теж гине → `lose`).
- КОЛИ `died(puff)` → ЯКЩО `occupied(cell, water)` → ТО `set_cell(thin_ice)`.
- КОЛИ `custom: «пафи утворили стійку групу з квадратом 2×2»` → ТО `merge(puffs → fluff)`.
- КОЛИ `custom: «паф прилягає до наявної хмари та утворює з нею стійку форму»` → ТО `merge(puff → fluff)`.
- КОЛИ `contact(weapon, fluff)` → ЯКЩО `custom: «зброя не меч»` → ТО `transform(fluff_cell, puff)`, `push(puff)`; ЯКЩО меч → ТО `custom: «лезо проходить крізь хмару без ефекту»`.
- КОЛИ `timer(30)` для флаф-вентиля → ЯКЩО `occupied(vent, fluff)` → ТО `grow(fluff, 1)` у всі боки; інакше `spawn_at(puff, vent)`.
- КОЛИ `leave(player, thin_ice)` → ТО `set_cell(water)`.
- КОЛИ `enter(a, fire_trap)` → ЯКЩО `state(fire_trap, on)` and `not custom: «a — гентрій»` → ТО `disappear(a)` (гравець → `lose`).
- КОЛИ `timer(10)` → ТО `set_state(spikes, up)`; КОЛИ `state_on(spikes, up)` → ЯКЩО `occupied(cell, walker)` → ТО `disappear` (гравець → `lose`).
- КОЛИ `contact(player, keg)` → ЯКЩО `free(cell_behind)` → ТО `push(keg)`; КОЛИ `contact(weapon|fire, keg)` → ТО `explode(square, 1)`, ланцюгом інші бомби й бочки.
- КОЛИ `contact(weapon, beacon)` → ТО `set_state(beacon, on|off)` (штовх перемикає); КОЛИ `leave(player, room)` → ЯКЩО `custom: «кімнату зачищено»` and `state(beacon, on)` → ТО `custom: «кімната знову заповнюється монстрами»`.
- КОЛИ `contact(weapon, orb)` або `enter(x, plate)` → ТО `set_state(linked_fire_traps|linked_arrows, on|off|toggle)`; вимкнена стрілка → обмеження напрямку знято.
- КОЛИ `enter(player, tsplit_token)` → ТО `custom: «запамʼятати момент»`; КОЛИ `input(switch_player)` → ЯКЩО `custom: «гравець закінчив хід на жетоні»` → ТО `custom: «кімната вертається до запамʼятаного ходу»`, `clone(player)` як темпоральна проєкція, що повторює записані ходи.
- КОЛИ `contact(monster, temporal_clone)` → ТО `custom: «проєкція гине, як гравець»` (?).
- Перемога і поразка — як у [DROD](drod.md); нове: зачищену кімнату з увімкненим маяком при виході знову заселено; стіни Hold Complete відкриваються лише після проходження hold-а.

## Керування і ввід
- Нумпад 1–9 (5 — чекати), Q / W — поворот зброї проти / за годинниковою стрілкою.
- Tab — перемкнутися на наступного клона чи бійця загону; також запускає темпоральне розщеплення, коли гравець стоїть на жетоні.
- Backspace — undo ходу; R — рестарт з чекпойнта, Ctrl+R — з попереднього іншого чекпойнта, Alt+R — без чекпойнтів.
- «+» на нумпаді — повторити дзеркально останній хід («battle key»); Ctrl+рух — макрос «рух і назад»; Ctrl+5 — чекати до наступного циклу годинника.
- Shift — замок виходу з кімнати (щоб не вийти випадково); F3 — Puzzle Mode (сітка), Ctrl+F3 — номери порядку ходу монстрів, F7 — лічильник ходів.
- Миша: ПКМ на клітині — координати, елементи, порядок ходу монстра; клік на сфері, плиті чи дверях — підсвітка звʼязків; подвійний клік на мінімапі — карта рівня, на портреті — історія діалогу кімнати.

## Вікна, меню, HUD
- `main-menu` → Play (Tutorial, New Game, Continue, Restore, Change Location → `hold-select`, CaravelNet Chat) · Change Player · Settings · Watch Demo · Build Levels (`editor-window`) · Help · Quit.
- `game-screen`: кімната + бічна панель: `minimap`, портрет, `threat-clock`, `weapon-indicator` (поточна зброя видна на полі (?)), лічильник ходів (F7), кнопка «?» — допомога для цієї кімнати з форуму, кнопка сповіщень про оновлення hold-ів.
- `map-window` рівня і `world-map` — мапи континентів для переходів між локаціями.
- `dialogue-window`: озвучені діалоги, історія реплік кімнати з повторним прослуховуванням.
- Enter — `stats-window` поверх гри: hold, ходи, вбиті монстри, кімнати підкорені й відвідані, підсумки рівня; чат CaravelNet.
- `save-slots` (Restore), `replay-window` (демо F4–F6), `settings-window` (керування, вимкнути чекпойнти, Puzzle Mode), `help-window` (F1).

## Фічі поза полем
- `undo`, `restart-level` у трьох варіантах, `checkpoint` з можливістю вимкнути в налаштуваннях («хардкор»).
- `temporal-split` — перемотування кімнати як елемент поля, а не меню.
- `world-map`: вибір локації на мапі континенту.
- `level-editor` + скрипти й модифікації, `level-sharing` через CaravelNet; 25 000+ кімнат спільноти; рекорди CaravelNet — найменша кількість ходів; з жетоном завоювання рахуються ходи до жетона.
- `room-help-link` — кнопка «?» відкриває обговорення саме цієї кімнати.
- `tutorial`, `codex` (довідка й бестіарій у F1), `remap-controls`, озвучення сюжету.

## Варіації й родичі
- Серія: [DROD](drod.md) (KDD) → [Journey to Rooted Hold](drod-journey-to-rooted-hold.md) (2005) → The City Beneath (2007) → Gunthro and the Epic Blunder (2012) → TSS (2014).
- Родичі: [Entwined Time](entwined-time.md) і [Causality](causality.md) (діяти разом із минулим собою), [Void Stranger](void-stranger.md), Hoplite (детерміновані вороги), Into the Breach (поштовх ворога об стіну).
- Осі варіацій:
  - **що робить зброя при ударі**: убиває (меч) / штовхає й оглушує (посох) / штовхає, а об стіну чавить (колода) / убиває лише вістрям (спис, кайло) / убиває кроком (кинджал);
  - **як ворог переживає смерть**: гине / лишає перешкоду (голем) / оживає за годинником (конструкт) / невразливий (гентрій, вубба);
  - **маса як ворог**: росте й ріжеться на краях (смола) / кутах (грязь, гель) / не ріжеться мечем, лише розбивається на пафів (флаф).

## Цікавинки для курсу
- Шість видів зброї як набір правил удару (вбити / штовхнути / оглушити / розчавити / вбити кроком) і жетон заміни — 🥈.
- Темпоральне розщеплення: перемотати кімнату й програти записані ходи як окрему сутність, поки гравець діє паралельно — 🥇.
- Конструкт: смерть як стан із таймером відродження, скасованим зачисткою кімнати — 🌳.
- Флаф: інертна хмара, рухомі пафи, злиття 2×2 у хмару, вентиль, що або пускає паф, або росте хмарою — 🥉.
- Паф над водою стає тонким льодом, лід тане за гравцем — ☘️ (ланцюг перетворень клітин).
- Маяк заселення: правило «кімнати без памʼяті» навпаки — зачищена кімната знову повна, якщо маяк не вимкнено — ☘️.
- Гентрій: невразливий ворог, якого блокує власний ланцюг — 🥈 (хвіст як перешкода без смерті).

## Мапа на каталог
- Є: `move-8dir` · `keyboard-controls` · `chase-greedy` · `chase-bfs` · `impassable-cells` · `destroy-all-enemies` · `touch-death` · `environment-death` (пастки, шипи, вибух) · `explode-area` + `chain-reaction` (бочки, бомби) · `push-object` (бочки, дзеркала, монстри посохом) · `button-toggle` (пастки, стрілки, маяк) · `one-way-cell` · `spawn-schedule` + `spawner-entity` (вентиль) · `respawn` (конструкт) · `party-switch` (клони, загін) · `world-map` · `sequential-levels` · `in-game-editor` · `level-exchange` · `replay` · `undo-redo` · `checkpoint` · `minimap-radar` · `help-window`.
- **Нема** → пропозиції карток:
  - `+weapon-swap-token` «Жетон міняє зброю на іншу з власними правилами удару» · entities/combat · 🥈.
  - `+stun-hit` «Удар оглушує на хід замість убивства» · entities/combat · 🌳.
  - `+crush-against-wall` «Ворога, притиснутого до стіни, чавить» · entities/combat · 🌳.
  - `+dagger-step` «Зброя бʼє кроком у ворога» · entities/combat · ☘️.
  - `+revive-on-clock` «Ворог оживає за таймером, доки кімнату не зачищено» · entities/death · 🌳.
  - `+invulnerable-chained` «Невразливий ворог на ланцюгу; ланцюг — перешкода» · entities/move · 🥈.
  - `+cloud-coalesce` «Рухомі клітини газу зливаються 2×2 у нерухому хмару» · entities/state · 🥉.
  - `+puff-to-ice` «Загибель над водою лишає тонкий лід» · entities/interact · ☘️ (дитина `cell-transform`).
  - `+pushable-bomb` «Бочка, яку можна штовхати, вибух радіусом 1» · entities/combat · 🌳.
  - `+room-reseed-beacon` «Маяк знову заселяє зачищену кімнату» · levels/progression · 🌳.
  - `+toggle-arrows` «Силові стрілки вмикаються й вимикаються перемикачем» · entities/legality · ☘️.
  - Повтори корпусу: `+sword-cell`, `+rotate-as-move`, `+movement-order`, `+room-memory`, `+crumble-floor` (тонкий лід), `+toggle-spikes`, `+pressure-plate`, `+time-clone-replay`, `+overworld-travel`.

## Пропозиції до словників
- `+role:weapon` — повтор з drod; тут шість видів.
- `+ui:threat-clock` — годинник до подій за лічильником (повтор з JtRH); `+ui:weapon-indicator` — яка зброя зараз у руках.
- `+window:world-map` — мапа континенту з переходами між локаціями (ширше за `map-window` рівня).
- `+feature:temporal-split` — перемотування як елемент поля з повтором минулих ходів; `+feature:room-help-link` — кнопка обговорення конкретної кімнати.
- `+axis:actors` — `party`: клони, бійці загону й темпоральна проєкція по черзі під Tab.
- `+card:…` — 11 карток вище.
- Код-слова й ⏳, вжиті тут: `input`, `turn_end`, `enter`, `leave`, `timer`, `counter`, `blocked`, `died`, `state_on`, `pattern`, `free`, `has`, `occupied`, `state`, `push`, `stun`, `explode`, `move`, `transform`, `respawn`, `grow`, `merge`, `spawn_at`, `set_cell`, `set_state`, `clone`, `disappear`, `disappear_both`; ролі `hazard`, `switch`, `spawner`, `terrain`, `gate`, `neutral`.

## Джерела
- ⭐ [Steam: DROD: The Second Sky](https://store.steampowered.com/app/351320/) — трейлер; 30 рівнів, 500+ кімнат, понад дюжину нових елементів (нова зброя й монстри), мапи світу, редактор, 25 000+ кімнат спільноти.
- [Сторінка гри Caravel](http://caravelgames.com/Articles/Games_2/TSS.html) і знімки: [зброя](http://caravelgames.com/Screenshots/TheSecondSky/HackYourWay.html), [розщеплення](http://caravelgames.com/Screenshots/TheSecondSky/LetsSplitUp.html), [конструкт](http://caravelgames.com/Screenshots/TheSecondSky/DireConstruct.html), [гентрій](http://caravelgames.com/Screenshots/TheSecondSky/WhatsInAName.html), [World Map](http://caravelgames.com/Screenshots/TheSecondSky/SeeTheWorld.html).
- [Wikipedia](https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death) — дата 21 червня 2014, нова зброя, мапи світу, скрипти, озвучення.
- Відкритий код (MPL): [TileConstants.h](https://raw.githubusercontent.com/CaravelGames/drod/master/DRODLib/TileConstants.h) — блоки «4.0 tiles» (мілина, ріжки, кладки) і «5.0 tiles» (маяк, бочка, шипи, вимкнені стрілки, флаф, вентиль, тонкий лід, пастка); `MonsterType.h` — «5.0 monsters» (інженер, конструкт, гентрій, темпоральний клон, паф); `Weapons.h` — шість видів зброї; `CurrentGame.cpp` — кайло розбиває купи й тернину, кинджал бʼє кроком, штовх перемикає маяк і розбиває флаф на пафи.
- Довідка рушія: [елементи](https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/elements.html), [бестіарій](https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/monster.html), [рух і порядок елементів](https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/movement.html).

## Непевне
- (?) Чи всі шість видів зброї й темпоральне розщеплення були вже у 5.0 (2014), чи частина (кинджал, колода) прийшла з оновленнями 5.x; знімки Caravel називають спис, кайло й розщеплення.
- (?) Правила записано за довідкою й кодом поточного рушія 5.2; у 5.0 деталі могли відрізнятися.
- (?) Що буває зі зброєю при виході з кімнати: довідка каже «зазвичай лишається до виходу з кімнати або іншого жетона».
- (?) Точна поведінка темпоральної проєкції при загибелі й що вона рахується ціллю для монстрів (з коду: прапор `bIsTarget`).
- (?) Радіус бомби 3 і бочки 1 — з довідки; форма зони не перевірена.
- (?) Розподіл елементів другої таблиці між The City Beneath і Gunthro: точно відомо лише блок «4.0 tiles» (мілина, ріжки солдата й загону, кладки) і солдати; решта — 3.0 або вже JtRH.
- (?) Як саме вимикається маяк: за кодом — штовханням зброєю (як сфера); у довідці — лише «переконайтеся, що вимкнено».
