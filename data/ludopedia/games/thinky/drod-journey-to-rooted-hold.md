---
title: "DROD: Journey to Rooted Hold"
slug: drod-journey-to-rooted-hold
aka: [DROD 2, DROD 2.0, JtRH, "Deadly Rooms of Death 2"]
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
year: 2005
platforms: [PC (Windows/Linux/Mac), Steam (2016, DLC до DROD: Gunthro and the Epic Blunder)]
links:
  - {kind: other, url: "https://forum.caravelgames.com/site/jtrh_showcase", best: true, note: "вітрина JtRH від Caravel: що нового проти Architects' Edition — монстри, бомби, двері, Halph, секретні кімнати, скрипти"}
  - {kind: official, url: "http://caravelgames.com/Articles/Games_2/JtRH.html", note: "сторінка гри: 25 рівнів, 350+ кімнат, 17 типів монстрів, 15 елементів"}
  - {kind: steam, url: "https://store.steampowered.com/app/422181/", note: "перевидання 2016 на новому рушії; DLC до Gunthro and the Epic Blunder"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death", note: "розділ про сиквели: 2.0 вийшла 1 квітня 2005, сюжет, скрипти, CaravelNet"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/elements.html", note: "довідка рушія (відкритий код): бомби, тунелі, ортогональні клітини, чорні двері, приманка"}
  - {kind: other, url: "https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/movement.html", note: "механіка руху монстрів: голем, вубба, сіп, гримучі змії, порядок ходу"}
  - {kind: other, url: "https://forum.caravelgames.com/site/mud", note: "бестіарій: Пробуджена грязь — ріже лише на кутах"}
  - {kind: other, url: "https://forum.caravelgames.com/site/golems", note: "бестіарій: камʼяні големи й купи каміння"}
  - {kind: other, url: "https://forum.caravelgames.com/site/wubbas", note: "бестіарій: вубби — невразливі, не вбивають"}
  - {kind: other, url: "https://forum.caravelgames.com/site/seep", note: "бестіарій: сіп живе в стінах"}
  - {kind: other, url: "http://caravelgames.com/Screenshots/JourneyToRootedHold/Explosions.html", note: "знімок: ланцюг вибухів від запалу"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=DROD+Journey+to+Rooted+Hold+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [move-8dir, keyboard-controls, chase-greedy, chase-bfs, impassable-cells, destroy-all-enemies, touch-death, environment-death, explode-area, chain-reaction, body-queue, key-and-door, button-toggle, one-way-cell, spawn-schedule, sequential-levels, in-game-editor, level-exchange, replay, minimap-radar, help-window, checkpoint, +sword-cell, +rotate-as-move, +room-memory, +movement-order, +decoy-bait, +secret-area, +wall-dweller, +rock-pile-remains, +invulnerable-blocker, +tail-weak-point, +corner-cut-blob, +clear-unlocks, +diagonal-block-cell, +fuse-line, +tunnel-jump, +wisp-pathfinder, +npc-door-errand, +scripted-npc, +threat-clock]
proposes: ["+role:weapon", "+ui:threat-clock", "+window:hold-select", "+feature:secret-rooms", "+feature:scripting", "+card:wall-dweller", "+card:rock-pile-remains", "+card:invulnerable-blocker", "+card:tail-weak-point", "+card:corner-cut-blob", "+card:diagonal-block-cell", "+card:fuse-line", "+card:tunnel-jump", "+card:wisp-pathfinder", "+card:npc-door-errand", "+card:scripted-npc", "+card:threat-clock"]
author: opus
date: 2026-11-23
---

# DROD: Journey to Rooted Hold — друга гра серії: до меча й детермінованих монстрів додано бомби із запалом, тунелі, приманку, монстрів у стінах і переслідувача Slayer

## Суть
Ядро — як у [DROD](drod.md): Беетро ходить у 8 напрямках, меч займає сусідню клітину, поворот меча — повний хід, кімната підкорена, коли в ній не лишилось монстрів. Тут описано **лише те, що JtRH додає** до набору King Dugan's Dungeon: за сторінкою гри — 17 типів монстрів і 15 інших елементів, серед них зілля, вибухівка й тунелі. Нове за вітриною Caravel: монстри вубба, камʼяний голем, гримуча змія, сіп і переслідувач Slayer; помічник Halph; бомби з запалом, зілля-приманка, ортогональні клітини, чорні двері, приховані стіни, секретні кімнати. Також зʼявились сюжет із діалогами й система скриптів, якою цей сюжет зроблено.

## Поле і час
- Поле, кімнати 38×32, хід і порядок ходу — як у [DROD](drod.md). Рівень має один вхід і один вихід (Wikipedia).
- Новий шар часу — «spawn clock» (кишеньковий годинник Беетро): показує, коли спрацюють події за лічильником — королева кладе яйця, змія міняє вісь, ростуть смола й грязь.
- Деякі сутності переходять між кімнатами слідом за Беетро: Halph і Slayer заходять у кімнату після нього (з коду рушія).
- Секретні кімнати — необовʼязкові для проходження рівня; на мінімапі інший колір.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Беетро, меч, тарган, королева, око, гоблін, wraithwing, смола, змія, мозок, сфери, двері, люки, стрілки | — | — | як у [DROD](drod.md) |
| Halph (небіж Беетро) | ally | слідує / чекає | заходить у кімнату слідом; удар Беетро в нього перемикає «йди за мною / чекай»; удар Беетро в жовті двері — Halph іде до найближчої сфери чи плити, що їх відчиняє, бʼє її й вертається; не стає на гравця й мечі |
| Slayer | enemy | гак (зброя в сусідній клітині), «wisp» | пускає «wisp» — нитку шляху, що щоходу подовжується на 1 до цілі; іде вздовж неї, зрізаючи кути; береже себе від меча гравця; не бʼє бомби й інших Slayer-ів; закриті двері на шляху відчиняє сферою |
| Вубба (wubba) | enemy | невразлива до меча | крок у сусідню з 8 клітину, найближчу до Беетро; заблоковано — стоїть (не ковзає вздовж стін); сама не вбиває, лише перекриває прохід |
| Камʼяний голем | enemy | — | рух як у вубби; мечем «убивається» в купу каміння; бомба знищує повністю |
| Купа каміння | static | — | непрохідна перешкода на місці «вбитого» голема |
| Гримуча змія (rattleserpent, синя) | enemy | довжина N | рух як у червоної змії; проходить по сувоях і стрілках (якщо стрілка не забороняє напрям); у пастці стоїть, не коротшає; вразлива лише в хвіст: удар у хвіст −1 сегмент |
| Сіп (seep) | enemy | живе в стінах і закритих дверях | рух як у таргана, але лише по стінах/дверях; виходить зі стіни лише щоб убити Беетро — і гине сам; гине від меча й коли двері під ним відчиняються |
| Грязь (mud) | object | маса ≥ 2×2 | непрохідна; ріжеться мечем **лише на зовнішніх кутах** (смола — на рівних краях) |
| Грязьова мати (mud mother) | enemy + spawner | кожні 30 ходів | уся грязь кімнати росте на 1 клітину; де не виходить 2×2 — грязьові немовлята |
| Грязьове немовля | enemy | — | ходить як тарган |
| Бомба | object | радіус 3 | нерухома; удар зброєю або вогонь запалу → вибух; ланцюгом підриває інші бомби |
| Запал (fuse) | terrain | лінія клітин | наступ на кінець запалу або вибух поруч підпалює; вогонь іде запалом до бомби |
| Зілля-приманка (decoy potion) | pickup | — | після випивання гра стоїть, гравець ставить приманку |
| Приманка (decoy) | ally | меч | не рухається; монстри в радіусі 5 ідуть до неї замість Беетро, якщо він далеко |
| Ортогональна клітина | terrain | — | на неї й з неї не можна ходити по діагоналі — нікому |
| Тунель | terrain | напрям | крок у напрямку тунелю переносить Беетро на найближчий тунель у тому ряду/стовпці; монстри тунелями не ходять |
| Чорні двері (tarstuff gate) | gate | open / closed | відчиняються, коли в кімнаті не лишилось смоли (і грязі) |
| Прихована стіна | static | — | зливається з товщею стіни, видна лише по краях; ховає вхід у секретні кімнати |
| Character (скриптований персонаж) | neutral | скрипт | будь-яка істота, крім довгих і Беетро, або голос без тіла: ходить, говорить, бʼє сфери, розгалужується за умовами, може знову стати звичайним монстром |

## Правила (КОЛИ → ЯКЩО → ТО)
- Крок, поворот меча, удар мечем, смерть від дотику, підкорення кімнати, кімнати без памʼяті — як у [DROD](drod.md).
- КОЛИ `contact(sword, bomb)` → ТО `explode(square, 3)`: гинуть майже всі в зоні, Беетро теж; `custom: «інші бомби в зоні вибухають ланцюгом»`.
- КОЛИ `enter(beethro, fuse_end)` → ТО `set_state(fuse, burning)`; КОЛИ `contact(fire, bomb)` → ТО `explode(square, 3)`.
- КОЛИ `custom: «вибух поширюється на клітину»` → ЯКЩО `custom: «стрілка забороняє цей напрям»` → ТО `block`; предмети й монстри на закритих дверях вибух не зачіпає; вибух бʼє сфери (як удар мечем).
- КОЛИ `enter(beethro, decoy_potion)` → ТО `custom: «гра зупиняється, гравець водить курсор і клавішею «чекати» ставить приманку»`, `place(decoy)`.
- КОЛИ `turn_end(beethro)` → ЯКЩО `in_range(monster, decoy, 5)` and `custom: «Беетро далеко»` → ТО `custom: «монстр іде до приманки»`.
- КОЛИ `input(step, diagonal)` → ЯКЩО `occupied(from_or_to, ortho_square)` → ТО `block` (для всіх, і для монстрів).
- КОЛИ `input(step, dir)` → ЯКЩО `occupied(cell_under_beethro, tunnel)` and `facing(tunnel, dir)` → ТО `teleport(beethro, nearest_tunnel_in_dir)`.
- КОЛИ `turn_end(beethro)` → ТО вубба / голем: `move(a, best8)` до Беетро; ЯКЩО `blocked(a)` → ТО стоїть (без ковзання вздовж стіни, на відміну від таргана).
- КОЛИ `contact(sword, wubba)` → ТО `block` — вубба невразлива.
- КОЛИ `contact(sword, golem)` → ТО `transform(golem, rock_pile)`; КОЛИ `custom: «вибух накриває голема чи купу каміння»` → ТО `disappear`.
- КОЛИ `contact(sword, rattleserpent_tail)` → ТО `grow(rattleserpent, -1)`; довжина 1 → `disappear` (змію з 6 клітин треба вдарити 5 разів).
- КОЛИ `blocked(rattleserpent)` на всі 4 боки → ТО стоїть (червона змія в цьому разі коротшає).
- КОЛИ `turn_end(beethro)` → ТО сіп `custom: «крок як тарган, лише по стінах і закритих дверях; при діагональному упорі — уздовж осі з більшою відстанню»`.
- КОЛИ `adjacent(seep, beethro)` → ЯКЩО `custom: «крок сіпа вбиває»` → ТО `lose`, сіп теж `disappear`.
- КОЛИ `state_on(door, open)` → ЯКЩО `occupied(door, seep)` → ТО `disappear(seep)`.
- КОЛИ `timer(30)` для грязьової матері → ТО `custom: «уся грязь кімнати росте на 1; де маса вужча за 2 — грязьові немовлята»`.
- КОЛИ `contact(sword, mud)` → ЯКЩО `custom: «зовнішній кут маси»` → ТО `set_cell(floor)`; інакше `block`.
- КОЛИ `all_gone(tarstuff)` → ТО `set_state(black_door, open)`; у 2.0 чорні двері більше не зачиняються (з 3.0 — зачиняються при виході з кімнати, коментар у коді).
- КОЛИ `turn_end(beethro)` → ТО Slayer: `custom: «можу вбити ціль цим ходом — бʼю; ціль може вбити мене — стаю в оборону; інакше подовжую wisp на 1 і крокую вздовж нього»`.
- КОЛИ `contact(beethro, halph)` → ТО `set_state(halph, follow|wait)`.
- КОЛИ `contact(beethro, yellow_door)` → ЯКЩО `count(halph, >=, 1)` and `path_exists(halph, orb)` → ТО `custom: «Halph іде до сфери/плити, що відчиняє ці двері, бʼє її й вертається на місце»`.
- Перемога і поразка — як у [DROD](drod.md); життів нема: будь-який дотик ворога чи вибух — повтор кімнати або з чекпойнта. Секретні кімнати для проходження не потрібні.

## Керування і ввід
- Як у [DROD](drod.md): нумпад 1–9 (5 — чекати), Q / W — поворот меча.
- Розміщення приманки: після зілля стрілками рухають «привид» приманки, клавіша «чекати» ставить.
- Halph керується непрямо: удар у Halph — слідувати/чекати; удар у жовті двері — доручення їх відчинити.
- Миша: клік на сфері — підсвітка привʼязаних дверей; на злому оці — його лінія зору; на мінімапі — карта всього рівня.

## Вікна, меню, HUD
- `game-screen`: кімната + бічна панель як у [DROD](drod.md); нове — `threat-clock` (кишеньковий годинник, що відлічує до подій за лічильником), повідомлення «Secret Room!».
- `dialogue-window`: сюжетні діалоги субтитрами, частина — з озвученням (знімок Caravel «Meet Your Unmaker»).
- `map-window`: карта рівня кліком на мінімапу; секретні кімнати іншим кольором, лічильник знайдених секретів на рівень і на hold.
- `hold-select` з CaravelNet: завантажені hold-и з рейтингами складності й «fun»; стрічка новин Caravel у головному меню.
- `editor-window`: нові монстри й система персонажів (скрипт-редактор) у безкоштовному редакторі.
- Решта (`main-menu`, `help-window`, `replay-window`, `settings-window`) — як у [DROD](drod.md).

## Фічі поза полем
- `scripting` — система персонажів зі скриптами: сюжет JtRH зібраний нею; доступна авторам hold-ів.
- `secret-rooms` — необовʼязкові кімнати з лічильником по рівню й по hold-у.
- CaravelNet: завантаження hold-ів із рейтингами, демо перемог із рейтингом за найменшою кількістю ходів у кімнаті, переглядати найкращі демо в грі.
- Перевидання 2016 у Steam — на новому рушії з досягненнями-челенджами; працює як DLC до Gunthro and the Epic Blunder.

## Варіації й родичі
- Основа: [DROD](drod.md) (King Dugan's Dungeon). Далі серія: The City Beneath (2007), Gunthro and the Epic Blunder (2012), [The Second Sky](drod-the-second-sky.md) (2014).
- За вітриною Caravel у JtRH **не** увійшли дзеркала, адери (зелені змії) й обертові стрілки — вони зʼявляються пізніше.
- Родичі: [Heroes of Sokoban II](heroes-of-sokoban-sequels.md) (двері зникають, коли нема монстрів), Bomberman (вибух ланцюгом), [Chip's Challenge](../maze-arcade/chips-challenge.md) (бомби, телепорти).
- Осі варіацій: **де вразлива маса** — рівні краї (смола) / зовнішні кути (грязь) / ніде (вубба); **де вразлива змія** — ніде, гине в пастці (червона) / хвіст (гримуча); **як ворог обходить стіну** — ковзає (тарган) / стоїть (голем, вубба) / живе в стіні (сіп).

## Цікавинки для курсу
- Бомба + запал: вогонь іде лінією клітин, вибух радіусом 3 підриває інші бомби ланцюгом, стрілки гасять вибух у забороненому напрямку — 🥉.
- Сіп: ворог, що ходить лише по стінах і дверях, а на підлогу виходить тільки для вбивства — 🌳.
- Slayer із «wisp»: шлях до цілі будується по клітині за хід, ворог іде по ньому і зрізає кути — 🥈.
- Грязь і смола: одна механіка маси, різна вразливість (краї / кути) — 🥉 за аналіз форми маси.
- Halph: непряма команда «відчини ці двері» → NPC шукає сферу, що їх відчиняє, іде, бʼє, вертається — 🥈.
- Тунель: телепорт до найближчого тунелю в напрямку кроку вздовж ряду — ☘️.
- Голем → купа каміння: смерть ворога лишає непрохідну клітину, і куди бити — частина задачі — 🌳.

## Мапа на каталог
- Є: `move-8dir` · `keyboard-controls` · `chase-greedy` (тарган, голем, вубба) · `chase-bfs` (мозок) · `impassable-cells` · `destroy-all-enemies` · `touch-death` · `environment-death` (вибух) · `explode-area` + `chain-reaction` (бомби) · `body-queue` (гримуча змія) · `key-and-door` + `button-toggle` (сфери, Halph) · `one-way-cell` (стрілки) · `spawn-schedule` (грязьова мати) · `sequential-levels` · `in-game-editor` · `level-exchange` (CaravelNet) · `replay` (демо) · `minimap-radar` · `help-window` · `checkpoint`.
- **Нема** → пропозиції карток:
  - `+wall-dweller` «Ворог, що ходить лише по стінах» · entities/move · 🌳 — сіп.
  - `+rock-pile-remains` «Убитий ворог лишає непрохідну клітину» · entities/death · 🌳 — голем.
  - `+invulnerable-blocker` «Невразливий ворог, що не вбиває, а перекриває прохід» · entities/move · ☘️ — вубба.
  - `+tail-weak-point` «Довгий ворог вразливий лише в хвіст» · entities/combat · 🌳 — гримуча змія.
  - `+corner-cut-blob` «Маса ріжеться лише на кутах» · entities/state · 🥉 — грязь (дитина `+blob-growth` з drod).
  - `+diagonal-block-cell` «Клітина без діагоналей» · entities/legality · ☘️.
  - `+fuse-line` «Запал: вогонь іде лінією клітин до бомби» · entities/combat · 🌳.
  - `+tunnel-jump` «Тунель переносить до наступного в напрямку» · entities/interact · ☘️ (дитина `teleport`).
  - `+wisp-pathfinder` «Шлях до цілі росте по клітині за хід» · entities/move · 🥈.
  - `+npc-door-errand` «Доручення NPC: відчинити двері через їхній перемикач» · entities/move · 🥈.
  - `+scripted-npc` «Персонаж зі скриптом дій і умов» · code/architecture · 🥈.
  - `+threat-clock` «Годинник до наступної події за лічильником» · interface/hud · ☘️.
  - Повтори корпусу: `+sword-cell`, `+rotate-as-move`, `+room-memory`, `+movement-order`, `+clear-unlocks` (з drod), `+decoy-bait`, `+secret-area`.

## Пропозиції до словників
- `+role:weapon` — повтор з drod (меч, гак Slayer-а, меч приманки).
- `+ui:threat-clock` — годинник до наступної події за лічильником.
- `+window:hold-select` — повтор з drod, тут з рейтингами CaravelNet.
- `+feature:secret-rooms` — необовʼязкові кімнати з лічильником знайдених (близько до ⏳ `collectibles`, але секрет — ціла кімната); `+feature:scripting` — скрипти персонажів у редакторі рівнів.
- `+card:…` — 12 карток вище.
- Код-слова й ⏳, вжиті тут: `input`, `turn_end`, `enter`, `adjacent`, `blocked`, `all_gone`, `state_on`, `timer`, `in_range`, `occupied`, `facing`, `count`, `path_exists`, `explode`, `place`, `teleport`, `transform`, `grow`, `set_state`, `set_cell`, `move`, `disappear`; вікно `dialogue-window` (⏳).

## Джерела
- ⭐ [JtRH Showcase (Caravel)](https://forum.caravelgames.com/site/jtrh_showcase) — порівняння з Architects' Edition: вубба, Slayer і wisp, голем, гримуча змія, сіп, Halph, ортогональні клітини, чорні двері, бомби й запали, приманка, приховані стіни, секретні кімнати, годинник, персонажі; чого в JtRH не буде.
- [Сторінка гри Caravel](http://caravelgames.com/Articles/Games_2/JtRH.html) і [Steam](https://store.steampowered.com/app/422181/) — 25 рівнів, 350+ кімнат, 17 типів монстрів, 11 персонажів, 15 елементів (зілля, вибухівка, тунелі); Steam — DLC до GatEB.
- [Wikipedia](https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death) — дата 1 квітня 2005, один вхід і вихід рівня, скрипти, онлайн-база.
- Відкритий код рушія (MPL) — [довідка елементів](https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/elements.html), [механіка руху](https://raw.githubusercontent.com/CaravelGames/drod/master/Data/Help/1/movement.html); у коді — `Halph.cpp` (доручення відчинити двері), `Slayer.cpp` (wisp), коментар про чорні двері 2.0 у `DbRooms.cpp`.
- Бестіарій Caravel: [грязь](https://forum.caravelgames.com/site/mud), [големи](https://forum.caravelgames.com/site/golems), [вубби](https://forum.caravelgames.com/site/wubbas), [сіп](https://forum.caravelgames.com/site/seep).
- [Знімок «Explosions»](http://caravelgames.com/Screenshots/JourneyToRootedHold/Explosions.html) — ланцюг вибухів від запалу.

## Непевне
- (?) Правила взято з довідки й коду поточного рушія (5.x); у 2.0 могли відрізнятися деталі. Відомо лише про чорні двері, що в 2.0 вони не зачинялись.
- (?) Які ще елементи пізнішого рушія вже були в JtRH: зілля швидкості, зілля клона, терен (briar), платформи над ямами, жетони (повертання стрілок, перемикач смола/грязь). «Зілля» в множині на сторінці гри — це щонайменше приманка + мімік + невидимість з KDD.
- (?) Радіус вибуху бомби 3 — за довідкою поточного рушія; форма зони (квадрат 7×7 чи поширення з упором у стіни) не перевірена.
- (?) Швидкість горіння запалу (1 клітина за хід).
- (?) Чи можна вбити Slayer-а мечем у JtRH; у коді він обережно ухиляється від меча, і вибухи його вбивають.
- (?) Чи смерть Halph-а означає поразку; монстри за кодом його ціллю не вважають.
- (?) Як відкривається прихована стіна (вибухом, як тріснута стіна, чи інакше).
- (?) Склад 17 «типів монстрів» за сторінкою гри: імовірно 11–12 з KDD + вубба, голем, гримуча змія, сіп, грязь, Slayer.
