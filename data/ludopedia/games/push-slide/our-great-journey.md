---
title: Our Great Journey
slug: our-great-journey
aka: [Our Great Journey with u and r]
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
platforms: [web]
links:
  - {kind: itch, url: "https://mikanhako.itch.io/our-great-journey", best: true, note: "грати в браузері; Confounding Calendar 2025, «Inspired by Stephen's Sausage Roll», PuzzleScript, рейтинг 4,7 з 14"}
  - {kind: other, url: "https://html-classic.itch.zone/html/16082408/index.html", note: "HTML-експорт (PuzzleScript Next): повний сирець — теги напрямків, підпрограми руху/повороту/дверей, одна мапа 23×20"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Our+Great+Journey+puzzlescript+mikanhako", note: "пошук; геймплей"}
stage: v1
coverage: 65
mechanics: [move-4dir, keyboard-controls, push-object, pull-object, impassable-cells, orientation-state, button-toggle, checkpoint, undo-unlimited, restart-level, +tank-controls, +rotating-tool-sweep, +cup-capture, +size-class-pass, +line-door-parity, +trapped-in-door, +fake-hole, +multiple-endings, +open-world-puzzles]
proposes: ["+card:cup-capture", "+card:size-class-pass", "+card:line-door-parity", "+card:trapped-in-door", "+card:fake-hole"]
author: opus
date: 2026-11-23
---

# Our Great Journey — «u» тримає перед собою гак «r»: уперед-назад їдуть разом, убік гак обертається навколо «u», зачіпаючи ящики

## Суть
Невелика PuzzleScript-гра (MikanHako, адвент-джем Confounding Calendar 2025) «у дусі Stephen's Sausage Roll». Герой — літера «u», відкрита в бік погляду; перед ним — гак «r». Крок уперед чи назад рухає обох, крок убік не рухає «u», а повертає його на 90° — і гак замітає діагональну клітину, штовхаючи все на шляху. Малі обʼєкти (ящики, кілки-стінки) входять у «чашку» «u» чи в загин гака, великі — лише штовхаються. Уся гра — одна мапа з чекпойнтами: ящики на кнопках перемикають двері, що стоять з ними на одній лінії, а нагорі — дві кінцівки.

## Поле і час
- Одна мапа 23×20 зі світом довкола: підлога, ями (два види), пустота за краєм, 11 дверей, 11 кнопок, 4 чекпойнти, 7 малих ящиків, 5 малих стінок.
- Шари: підлога · яма · кнопка / цілі · стіна · двері · ящик · герой · гак — окремими шарами, тож малий ящик чи мала стінка можуть ділити клітину з «u» або гаком.
- Покроково (`norepeat_action`, кнопки дії нема); фінальні повідомлення — кадрами `again` (0,1 с).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| «u» | player | напрям погляду (відкритий бік) | уперед/назад — крок; убік із гаком — поворот на місці; без гака — крок без повороту |
| Гак «r» | object | напрям; загин ліворуч / праворуч / з обох боків | приєднаний — їде й обертається з «u»; відʼєднаний над ямою — падає |
| Малий ящик | object | малий | штовхається; входить у чашку «u» (з відкритого боку) чи в загин гака й їде з ними; у ямі «вся» падає |
| Великий ящик | object | великий | лише штовхається; у ямі стає підлогою з кнопкою (на мапі не вжито) |
| Мала стінка (кілок) | static | мала | нерухома; «u» може накрити її чашкою й лише обертатись чи відступити назад |
| Стіна · пустота | static | велика | непрохідні для всього |
| Яма «вся» | hazard | — | «u» не входить; малий ящик падає |
| Яма «зовнішня» | hazard | — | «u» не входить; ящики не падають |
| Кнопка | switch | — | натиснута, лише коли на ній ящик |
| Двері | gate | базовий стан: закриті / відчинені | перемикаються кожною натиснутою кнопкою на тій самій лінії; закрившись, затискають героя чи гак |
| Чекпойнт | zone | — | зберігає стан, рядок статусу «Saved» |
| Фінал 1 · фінал 2 | zone | другий укритий фальшивою ямою | «u» на клітині — кінцівка 1/2 чи 2/2 |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `facing(u, dir)` або `facing(u, opposite)` і гак приєднаний → ТО `move(u, dir)`, `move(hook, dir)`, `push` того, що попереду; будь-яка перешкода — `block`.
- КОЛИ `input(dir)` → ЯКЩО `custom: «dir перпендикулярний до погляду»` і гак приєднаний → ТО `face(u, dir)`, `rotate(hook, 90)` навколо «u»: гак проходить діагональну клітину, `push` її вмісту в бік кроку, потім клітину перед «u» — у бік обертання.
- КОЛИ `input(dir)` → ЯКЩО гака перед «u» нема → ТО `move(u, dir)` без зміни погляду.
- КОЛИ `contact(u, big_object)` → ТО `push`; КОЛИ `contact(u, small_crate)` → ЯКЩО `facing(u, dir)` → ТО `custom: «ящик входить у чашку й далі їде з «u»»`; інакше `push`.
- КОЛИ `contact(u, small_wall)` → ЯКЩО `facing(u, dir)` → ТО `move(u, dir)` — чашка накриває кілок; інакше `block`. З кілком у чашці рух дозволено лише назад.
- КОЛИ `input(back)` → ЯКЩО `occupied(u_cell, small_crate)` → ТО `custom: «ящик лишається — чашка відпускає»`.
- КОЛИ гак рухається в бік свого загину → ЯКЩО `occupied(hook_cell, small_crate)` → ТО `pull` — малий ящик їде в загині разом із гаком; у бік без загину — `push`.
- КОЛИ `custom: «після ходу «u» дивиться на гак, повернутий загином до нього»` → ТО `attach(u, hook)`, `rotate(hook)` уздовж погляду.
- КОЛИ `enter(u, hole)` → ТО `block` (хід скасовано).
- КОЛИ `enter(hook, hole)` → ЯКЩО гак не приєднаний → ТО `disappear_a`.
- КОЛИ `enter(small_crate, hole_all)` → ТО `disappear_a`; КОЛИ `enter(big_crate, hole_all)` → ТО `set_cell(hole, floor)`, `spawn(button)`.
- КОЛИ `settled` → ТО `set_state(door, base XOR (кількість натиснутих кнопок на тій самій лінії) mod 2)` — `custom: «кожна кнопка з ящиком перемикає всі двері свого рядка й стовпця»`.
- КОЛИ `state_on(door, closed)` → ЯКЩО `occupied(door, hook)` → ТО `custom: «гак затиснуто — «u» відходить без нього, гак з обома загинами стає однобоким»`; ЯКЩО `occupied(door, u)` → ТО `block` до відчинення.
- КОЛИ `enter(u, checkpoint)` → ТО `checkpoint`, `message("Saved")`.
- КОЛИ `settled` → ЯКЩО всі пʼять дверей ряду під фіналами відчинені → ТО `reveal(fake_hole)` — фальшива яма над фіналом 2 зникає.
- КОЛИ `enter(u, finale1)` → ТО `message(«This is Our Goal!»)`, `win`; КОЛИ `enter(u, finale2)` → ТО `message(«This is Our Great Journey!»)`, `win`.
- Перемога: дійти до однієї з двох фінальних клітин. · Поразки нема: ями й пустота лише блокують, глухий кут знімає undo/рестарт до чекпойнта. · Рахунку нема.

## Керування і ввід
- Стрілки/WASD: уздовж погляду — їхати з гаком уперед/назад; поперек — повернути «u» й гак на 90° («танкове» керування, як у Sausage Roll).
- Z — undo, R — рестарт до останнього чекпойнта (стандарт PuzzleScript Next; на сторінці не вказано). Кнопки дії нема (`noaction`).

## Вікна, меню, HUD
- `main-menu` (PuzzleScript Next): Start / Continue.
- `game-screen`: мапа з «тінями» обʼєктів (псевдо-обʼєм, спрайти 5×5); HUD — рядок статусу «Saved» після чекпойнта.
- `end-screen`: серія повідомлень «This is …», «Oh Good _ob (1/2)» або «u Win (2/2)», «Thank u for playing».
- Переходи: main-menu → game-screen → (фінальна клітина) повідомлення → end-screen.

## Фічі поза полем
- `checkpoint` ×4 на одній мапі замість рівнів (`open-world-puzzles`); рестарт — до чекпойнта.
- `undo` без ліміту.
- Дві кінцівки (`multiple-endings`): «Our Goal» і «Our Great Journey»; друга схована за фальшивою ямою.
- Нема вибору рівня, підказок, редактора.

## Варіації й родичі
- Родичі: `stephens-sausage-roll` (виделка-інструмент, поворот замітає діагональ), `a-monsters-expedition` (світ однією мапою), `yankais-peak` і `prickle` (поворот навколо кінця), `sokoban`.
- Осі варіацій «інструмент перед аватаром»:
  - **хто обертається**: інструмент навколо аватара (OGJ, SSR) / тіло навколо опори (`pivot-rotate`);
  - **форма інструмента**: пряма виделка (SSR) / гак із загином з одного чи двох боків (OGJ) — загин тягне малий ящик назад;
  - **чи можна відʼєднати**: ні (SSR) / лише коли двері затиснули гак (OGJ);
  - **розмір обʼєктів**: усе однакове / малі й великі (малі входять у чашку й загин, великі — лише штовхаються).

## Цікавинки для курсу
- «Танкове» керування: уздовж — їзда, поперек — поворот на місці — ☘️.
- Поворот приєднаного інструмента на 90° із замітанням діагоналі й двома поштовхами — 🥉.
- Класи розміру: малі обʼєкти ділять клітину з чашкою/загином і їдуть разом, великі блокують — 🌳 (кілька шарів на клітину).
- Двері як XOR рядка й стовпця натиснутих кнопок — 🌳 (перерахунок щоходу).
- Чекпойнти на одній мапі як знімки стану для рестарту — ☘️.
- Розвʼязувач BFS по стану (позиція, погляд, гак, ящики, двері) — 🥇: простір станів великий через поворот і перемикання дверей по всій мапі.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `pull-object` ↔ загин гака тягне малий ящик; `impassable-cells`; `orientation-state` ↔ погляд «u» і напрям/загин гака; `button-toggle` ↔ кнопки з ящиками; `checkpoint`; `undo-unlimited`, `restart-level`.
- **Нема** → пропозиції карток:
  - `+tank-controls`, `+rotating-tool-sweep` (уже пропоновані, SSR) — поворот на місці й замітання.
  - `+cup-capture` «Відкритий бік сутності вміщає малий обʼєкт, і той їде разом» · entities/interact · 🌳.
  - `+size-class-pass` «Малі обʼєкти ділять клітину з чашкою/гаком, великі — ні» · entities/legality · 🌳.
  - `+line-door-parity` «Кожна натиснута кнопка перемикає всі двері свого рядка й стовпця» · entities/interact · 🌳.
  - `+trapped-in-door` «Двері, закриваючись, затискають того, хто в них» · entities/interact · ☘️.
  - `+fake-hole` «Клітина виглядає ямою, а є підлогою; ілюзія зникає за умовою» · entities/legality · ☘️.
  - `+multiple-endings`, `+open-world-puzzles` (уже пропоновані).

## Пропозиції до словників
- Нових слів у реченнях не знадобилось: правила записано `face`, `rotate`, `attach`, `pull`, `checkpoint`, `reveal`, `settled` і `custom`.
- `+card:cup-capture`, `+card:size-class-pass`, `+card:line-door-parity`, `+card:trapped-in-door`, `+card:fake-hole` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Our Great Journey](https://mikanhako.itch.io/our-great-journey) — «Our Great Journey with u and r», «Made for Confounding Calendar 2025», «Inspired by Stephen's Sausage Roll»; девлог 31.12.2025 і «tiny fix» 09.01.2026.
- [HTML-експорт гри](https://html-classic.itch.zone/html/16082408/index.html) — сирець PuzzleScript Next: теги напрямків і розмірів, підпрограми MoveWithHook / DoRotate / HookPush / RefreshDoor / CheckFall, повідомлення кінцівок, мапа.
- YouTube: пошук «Our Great Journey puzzlescript mikanhako».

## Непевне
- (?) Геометрію загину гака (з якого боку L/R, що саме він тягне при повороті) прочитано з сирця, у грі не перевіряв.
- (?) Чи можна стати на фальшиву яму фіналу 2 ще до відчинення дверей — у сирці вона лише картинка (перевірка падіння її не бачить), але дорога туди йде через ті самі двері.
- (?) Великі ящики й цілі «стати / поставити гак» є в рушії гри, але на мапі не вжиті — правило «великий ящик у ямі стає кнопкою» з сирця, у грі не трапляється.
- (?) Керування Z/R — стандарт рушія; на сторінці itch не вказано.
