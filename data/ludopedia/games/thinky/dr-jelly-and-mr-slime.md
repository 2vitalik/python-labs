---
title: Dr Jelly and Mr Slime
slug: dr-jelly-and-mr-slime
aka: [Reflectoplasm, Slippery Memory]
family: thinky
also: [push-slide]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2020
platforms: [web (PuzzleScript)]
links:
  - {kind: itch, url: "https://thinkycollective.itch.io/dr-jelly-and-mr-slime", best: true, note: "грати в браузері; колективна гра сервера Thinky Puzzle Games (37 учасників, 31 березня – 31 липня), формат «exquisite corpse»"}
  - {kind: play, url: "https://html-classic.itch.zone/html/2558886/index.html", note: "PuzzleScript-експорт; повний сирець правил і 37 рівнів у полі sourceCode, журнал внесків учасників у коментарях"}
  - {kind: other, url: "https://github.com/pancelor/PuzzleScript/tree/level-select", note: "форк PuzzleScript із вибором рівня, на якому зібрана гра"}
  - {kind: other, url: "https://what-gophers-go-for.github.io/", note: "попередня колективна гра того самого сервера"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Dr+Jelly+and+Mr+Slime+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, keyboard-controls, impassable-cells, push-object, item-pickup, collect-all, reach-exit, visited-trail, inertia-slide, line-sum-clue, conflict-highlight, undo-unlimited, restart-level, sequential-levels, level-select, movement-animation, event-effects, facing-icon, game-screen, +form-switch-potion, +trail-toggle-walls, +toggle-preview, +no-trail-cell, +form-locked-exit, +slide-on-trail]
proposes: ["+ui:toggle-preview", "+card:form-switch-potion", "+card:trail-toggle-walls", "+card:toggle-preview", "+card:no-trail-cell", "+card:form-locked-exit", "+card:slide-on-trail"]
author: opus
date: 2026-11-23
---

# Dr Jelly and Mr Slime — зілля робить з ученого слиз, що проходить крізь стіни й лишає слід; друге зілля інвертує все, що обслизнене

## Суть
Учений Dr Jelly ходить кімнатою, яку перегороджують стіни з ектоплазми. Ступивши на зілля, він стає Mr Slime: слиз проходить крізь ці стіни й лишає за собою слід на кожній клітині. Наступне зілля (або ящик, заштовхнутий на зілля) **інвертує всі обслизнені клітини**: стіна → підлога, підлога → стіна, і слиз знову стає людиною. Далі додаються монети (зібрати всі, лише людиною), ящики (штовхає лише слиз, по сліду вони ковзають) і числа-сканери (рахують стіни в чотирьох напрямках). Гра на PuzzleScript, зібрана 37 учасниками по черзі: кожен додавав рівень, механіку чи графіку.

## Поле і час
- Квадратна сітка PuzzleScript; кожен рівень — окрема кімната, обведена незмінною темною рамкою (Border); розміри кімнат різні, переважно до 18 клітин завширшки.
- Шари (collision layers): підлога → ціль → стіна-ектоплазма → слід слизу → монета → «без сліду» → зілля → ящик/слиз → числа. Людина лежить в одному шарі з рамкою, тому стіни для неї непрохідні, а слиз і ящики — в іншому, тому накладаються на стіни.
- Хід = одне натискання; без вводу світ не змінюється. Ковзання ящика й анімації (дим, ріст стіни, вхід/вихід) програються через `again` (інтервал 0,08 с).
- 37 рівнів-екранів за `level_select_point`; у 3 рівнях на полі одночасно людина й слиз — PuzzleScript рухає обох одним вводом.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Dr Jelly (людина) | player | напрям погляду | крок 4 напрямки; непрохідні стіна, рамка, ящик; штовхає число на 1; збирає монети; виходить через відчинену ціль |
| Mr Slime (слиз) | player | напрям погляду | крок 4 напрямки крізь стіни-ектоплазму; непрохідні рамка, число, ціль; штовхає ящик; лишає слід під собою |
| Зілля (Switcher) | switch | одноразове | людина на ньому → слиз; слиз або ящик на ньому → інверсія обслизнених клітин і назад у людину; зникає |
| Стіна-ектоплазма (SlimeWall) | static | — | непрохідна для людини й чисел; слиз і ящики проходять; інвертується, якщо обслизнена |
| Рамка (Border) | static | — | непрохідна для всіх, не інвертується |
| Слід слизу (SlimeMarker) | mark | — | позначає клітини, де побував слиз; показує прев'ю: на підлозі — майбутня стіна, на стіні — майбутня підлога |
| Клітина без сліду (NoSlimeTile) | terrain | — | слиз проходить, але сліду не лишає — цю клітину не інвертувати |
| Ящик | object | — | штовхає лише слиз; людину блокує; проходить крізь стіни; по сліду ковзає далі |
| Монета (Collectable) | pickup | може лежати в стіні | бере лише людина; поки є хоч одна — ціль зачинена |
| Число-сканер 0–9 | object | N | правильне, коли бачить рівно N стін у 4 напрямках; людина штовхає на 1; фон зелений/червоний |
| Свинцевий блок (numberblock) | static | частина рамки | перериває «погляд» сканерів |
| Ціль (Goal) | gate | зачинена / відчинена | відчиняється, коли монет нема й усі числа правильні; поки на полі слиз — непрохідна (GoalWall) |
| Фінальний вихід (Omega) | static | лише в останньому рівні | людина на ньому → перемога (катсцена з «мега-слизом») |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` → ТО `move(player, dir)`, `face(player, dir)`.
- КОЛИ `contact(human, slime_wall|border|crate)` → ТО `block`, `animate(bump)`.
- КОЛИ `contact(human, number)` → ЯКЩО `free(cell_behind)` (нема стіни, рамки, ящика, іншого числа) і `not occupied(number_cell, slime_wall)` → ТО `push`; інакше `block` (ланцюгом числа не штовхаються).
- КОЛИ `contact(slime, border|number|goal)` → ТО `block`; стіна-ектоплазма слиз не зупиняє.
- КОЛИ `contact(slime, crate)` → ЯКЩО `free(cell_behind)` (нема рамки, ящика, числа; стіна не заважає) → ТО `push`; інакше `block`.
- КОЛИ `after(push)` → ЯКЩО `cell(crate_cell, slimed)` → ТО `move(crate, dir)` знову — ящик ковзає слідом, доки не стане на клітину без сліду або не впреться.
- КОЛИ `enter(human, potion)` → ТО `transform(human, slime)`, `disappear(potion)`, `animate(smoke)`.
- КОЛИ `enter(slime, cell)` → ЯКЩО `not cell(cell, no_slime)` → ТО `mark(cell, slime)` (і клітина старту на місці зілля теж).
- КОЛИ `enter(slime, potion)` → ТО для кожної обслизненої клітини: стіна → `set_cell(cell, floor)`, підлога → `set_cell(cell, slime_wall)` (крім клітини під слизом); `unmark(slimed)`, `disappear(potion)`, `transform(slime, human)`.
- КОЛИ `enter(crate, potion)` → ТО та сама інверсія; `disappear(crate)`, `disappear(potion)`; слиз стає людиною там, де стоїть, а стіна під ним зникає, щоб людина не опинилась у стіні.
- КОЛИ `enter(human, coin)` → ТО `pickup`; слиз над монетою лише позначає її слідом.
- КОЛИ `settled` → ТО для кожного числа `custom: «порахувати стіни в 4 напрямках до першого числа чи свинцевого блока; поки є слід — рахувати стіни після інверсії»` → ЯКЩО `counter(walls_seen, ==, N)` → ТО `set_state(number, correct)`; інакше `clear_state(number, correct)`.
- КОЛИ `state_on(player, slime)` → ТО `set_state(goal, locked)`; КОЛИ `state_off(player, slime)` → ТО `clear_state(goal, locked)` — захист від виходу «не тією» формою.
- КОЛИ `count(coin, ==, 0)` і `all_constraints_met` (усі числа правильні) → ТО `set_state(goal, open)`.
- КОЛИ `enter(human, open_goal)` → ТО `animate(exit)`, `win`, `next_level`.
- КОЛИ `input(Z)` → ТО `undo(1)` · КОЛИ `input(R)` → ТО `restart`.
- Перемога: людина на відчиненій цілі. · Поразки нема: глухий кут — undo/рестарт. · Рахунку нема.

## Керування і ввід
- Стрілки / WASD — крок активної форми; у рівнях з двома персонажами рухаються обидва одночасно.
- Z — undo без ліміту, R — рестарт рівня, Esc — меню (стандарт PuzzleScript).
- Удар у стіну програє анімацію «bump» і, за коментарем автора, теж потрапляє в історію undo.

## Вікна, меню, HUD
- `splash-screen` / `main-menu` — титул PuzzleScript: назва, автор «Thinky Collective», start / continue.
- `level-select` — список рівнів (форк pancelor, `enable_level_select`, точки `level_select_point`).
- `dialogue-window` — текстові повідомлення між рівнями: історія вченого, пояснення монет, ящиків і сканерів («Number blocks can only see straight, but in all four directions»).
- `game-screen` — кімната; HUD нема. Підказки на полі: прев'ю інверсії на кожній обслизненій клітині, зелений/червоний фон числа (`conflict-highlight`), інший вигляд ящика, коли його може штовхнути слиз, ціль змінює вигляд, коли відчинена.
- `end-screen` — фінальне повідомлення «Thanks for playing :)».
- Переходи: титул → (рівень 1 або вибір) → game-screen → (вихід) повідомлення → наступний рівень.

## Фічі поза полем
- `undo` без ліміту, `restart-level`; `levels-sequential` + `level-select`; прогрес PuzzleScript зберігає в браузері (?).
- Анімації: дим при перетворенні, ріст і зникнення стін, вхід/вихід персонажа, «bump»; звуки на поштовх, перетворення, інверсію.
- Редактора в грі нема; «hack»-посилання PuzzleScript відкриває сирець.

## Варіації й родичі
- Попередник — What Gophers Go For (та сама спільнота, той самий формат) — див. `push-slide/what-gophers-go-for`.
- Родичі за ядром: Snakebird/Woim (тіло-слід), `thinky/the-snake-that-eats-puzzle-game-mechanics` (ще одна гра Thinky Collective), `thinky/two-worlds` і `thinky/toodee-and-topdee` (дві форми/режими одного героя), сканери — паперова механіка «скільки видно в рядку» (`pencil-logic`).
- **Осі варіацій:** форма героя — одна / дві з перемиканням зіллям; слід — нема / стає стіною одразу (змійки) / відкладена інверсія за тригером (тут); що інвертується — лише стіни / стіни й підлога (тут); ковзання — лід / слід (тут).

## Цікавинки для курсу
- Дві форми аватара з різними таблицями прохідності (людина/слиз) — 🥉: одна сутність, дві колізійні маски.
- Слід + відкладена інверсія всіх позначених клітин за подією — 🥉: множина позначок і масова зміна поля.
- Прев'ю наслідку дії прямо на полі (що стане стіною, що підлогою) — 🌳.
- Ящик ковзає лише по сліду — 🌳: «лід», який гравець малює сам.
- Числа-сканери: промені в 4 напрямки до блокатора, рахунок стін, перевірка всіх чисел як умова виходу — 🥉.
- Ціль, зачинена для «не тієї» форми — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ крок; `impassable-cells` ↔ стіни для людини, рамка для всіх; `push-object` ↔ ящики (слиз) і числа (людина); `item-pickup` + `collect-all` ↔ монети; `reach-exit` ↔ ціль; `visited-trail` ↔ слід слизу; `inertia-slide` ↔ ковзання ящика по сліду; `line-sum-clue` ↔ сканери; `conflict-highlight` ↔ фон чисел; `undo-unlimited` + `restart-level` ↔ Z/R; `sequential-levels` + `level-select`; `movement-animation` + `event-effects` ↔ дим, ріст стін; `facing-icon` ↔ спрайти за напрямком; `game-screen`.
- **Нема** → пропозиції карток:
  - `+form-switch-potion` «Зілля перемикає форму аватара з іншою прохідністю» · entities/state · 🥉.
  - `+trail-toggle-walls` «Слід, що за подією інвертує стіни й підлогу» · entities/interact · 🥉 · слот {trigger: potion|crate}.
  - `+toggle-preview` «Прев'ю наслідку на клітинах» · interface/hud · 🌳.
  - `+no-trail-cell` «Клітина, де слід не лишається» · entities/legality · ☘️.
  - `+form-locked-exit` «Вихід відчинений лише для певної форми» · game-logic/win · ☘️.
  - `+slide-on-trail` «Обʼєкт ковзає по сліду гравця» · entities/move · 🌳 — дитина `inertia-slide`.

## Пропозиції до словників
- `+ui:toggle-preview` — значок майбутнього стану клітини.
- `+card:form-switch-potion`, `+card:trail-toggle-walls`, `+card:toggle-preview`, `+card:no-trail-cell`, `+card:form-locked-exit`, `+card:slide-on-trail` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Dr Jelly and Mr Slime](https://thinkycollective.itch.io/dr-jelly-and-mr-slime) — гра в браузері, опис формату (37 учасників, 31.03–31.07), PuzzleScript, перший коментар — серпень 2020.
- [PuzzleScript-експорт](https://html-classic.itch.zone/html/2558886/index.html) — сирець: OBJECTS, LEGEND, COLLISIONLAYERS, RULES (перетворення, інверсія, ковзання, сканери, умова цілі), 37 рівнів, повідомлення, журнал внесків #0–#36.
- [Форк pancelor/level-select](https://github.com/pancelor/PuzzleScript/tree/level-select) — рушій із вибором рівня.
- [What Gophers Go For](https://what-gophers-go-for.github.io/) — попередня колективна гра.
- YouTube: [пошук](https://www.youtube.com/results?search_query=Dr+Jelly+and+Mr+Slime+gameplay).

## Непевне
- (?) Рік 2020 — з дати першого коментаря (2020-08-07) і проміжку розробки «31 березня – 31 липня»; рік прямо не написаний.
- (?) Чи прогрес рівнів зберігається між сесіями і як саме відкривається вибір рівня у форку — не перевірено.
- (?) У рівнях з двома персонажами слиз і людина ходять одночасно — за семантикою PuzzleScript (`Player = Ghost or Human`), не відіграно.
- (?) Призначення клавіш — стандарт PuzzleScript, на сторінці гри не перелічено.
