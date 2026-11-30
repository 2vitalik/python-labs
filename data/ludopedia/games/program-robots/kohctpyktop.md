---
title: "KOHCTPYKTOP: Engineer of the People"
slug: kohctpyktop
aka: [КОНСТРУКТОР, Konstruktor, Engineer of the People]
family: program-robots
also: [connect-rotate]
klass: cursor
axes:
  field: layers
  time: programmed
  opponent: none
  info: full
  random: none
  goal: state
year: 2009
platforms: [web]
links:
  - {kind: official, url: "https://www.zachtronics.com/kohctpyktop-engineer-of-the-people/", best: true, note: "сторінка гри: інженер напівпровідникового заводу проєктує мікросхеми за специфікаціями; лінки на half adder, flip-flop, counter, multiplexer; туторіал на YouTube"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Zachtronics", note: "рік 2009 у списку ігор студії"}
  - {kind: play, url: "https://www.kongregate.com/en/games/krispykrem/kohctpyktop-engineer-of-the-people", note: "Браузерне видання автора на Kongregate"}
  - {kind: youtube, url: "https://www.youtube.com/watch?v=-7Wf7h5QlUA", note: "Відеоінструкція Zachtronics"}
stage: v1
coverage: 45
mechanics: [cell-click, drag-drop-piece, sequential-levels, level-unlock, level-select, game-screen, end-screen, tutorial-window, +layered-grid-drawing, +signal-propagation, +transistor-crossing, +layer-via, +edge-io-pins, +waveform-spec, +waveform-compare, +io-test-streams, +solution-metrics, +step-execution]
proposes: ["+trigger:signal(net)", "+cond:powered(net)", "+effect:power(net)", "+effect:draw(layer, cell)", "+role:wire", "+role:gate", "+role:pin", "+window:waveform-view", "+ui:layer-selector", "+ui:waveform-chart"]
author: opus
date: 2026-11-09
---

# KOHCTPYKTOP — малюєш на сітці шари кремнію й металу, а транзистори зʼявляються там, де кремній n і p перетинаються

## Суть
Браузерна гра Zachtronics у стилі радянського заводу: гравець — інженер, що проєктує інтегральні схеми за специфікаціями. На клітинному полі малюються доріжки двох типів кремнію (n і p) і металу поверх них; перехідні отвори (via) зʼєднують метал із кремнієм. Логіка виникає з геометрії: там, де смуга одного типу кремнію перетинає смугу іншого, утворюється затвор-транзистор. Схема має видавати на вихідних пінах сигнали, що збігаються з еталонними хвилями за часом (діаграма-«осцилограф»). Рівні базуються на справжніх схемах: суматор, тригер, лічильник, мультиплексор.

## Поле і час
- Поле — прямокутна сітка з **шарами** на кожній клітині: кремній (n або p, на одній клітині лише один тип), метал над ним і via між ними.
- По краях — 12 контактів живлення (+VCC), входів і виходів. До них підводять метал.
- Час `programmed`: схема статична, запускається симуляція тест-вектора; сигнали на входах змінюються в часі, виходи записуються й порівнюються з еталоном.
- Детермінізм повний; поширення сигналу по мережі — миттєве в межах кроку (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина n-кремнію | conduit | шар silicon | проводить сигнал до сусідніх клітин n-типу |
| Клітина p-кремнію | conduit | шар silicon | проводить сигнал до сусідніх клітин p-типу |
| Метал | conduit | шар metal | провідник над кремнієм; перетинається з кремнієм без контакту |
| Via (перехідний отвір) | conduit | клітина | зʼєднує метал і кремній у цій клітині |
| Транзистор (затвор) | switch | канал + затвор | виникає, коли смуга одного кремнію перетинає смугу іншого; затвор керує, чи проводить канал |
| Пін живлення | source | +VCC | завжди «1» |
| Вхідний пін | source | хвиля в часі | подає 0/1 за специфікацією |
| Вихідний пін | sink | еталонна хвиля | записує сигнал і порівнює |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(draw, layer)` → ЯКЩО `custom: «шар дозволено на цій клітині»` → ТО `set_cell(cell, layer)`; суміжні клітини того самого шару зʼєднуються.
- КОЛИ `input(draw, via)` → ЯКЩО `custom: «у клітині є і метал, і кремній»` → ТО `set_cell(cell, via)` (?).
- КОЛИ `custom: «смуга p-кремнію перетинає смугу n-кремнію»` → ТО `spawn(transistor)` — канал розділено, перетин стає затвором.
- КОЛИ `tick` → ТО `custom: «сигнал від живлення і входів поширюється провідними мережами»`.
- КОЛИ `custom: «на затворі є сигнал»` → ЯКЩО `custom: «канал n-типу»` → ТО `custom: «канал проводить»`; ЯКЩО `custom: «канал p-типу»` → ТО `custom: «канал розірвано»`.
- КОЛИ `custom: «на затворі нема сигналу»` → ТО протилежний стан каналу.
- КОЛИ `timer(every)` → ТО `custom: «вхідні піни переходять на наступне значення хвилі»`.
- КОЛИ `custom: «вихідний пін записав значення»` → ЯКЩО `custom: «не збігається з еталоном у цей момент»` → ТО `custom: «позначити розбіжність на діаграмі»`.
- КОЛИ `custom: «гра прийняла результат перевірки вихідних сигналів»` → ТО `win`, `next_level` відкривається.
- Перемога: перевірка прийняла вихідні хвилі · Поразка: нема — розбіжність показано, правиш схему · Рахунок: Design Score у вікні перевірки.

## Керування і ввід
- Миша: вибір шару (n, p, метал, via) і малювання протягуванням по клітинах; гумка стирає кремній, із Shift — метал.
- Цифри обирають інструмент, Shift перемикає тип кремнію.
- Кнопка запуску симуляції; перегляд хвиль внизу.

## Вікна, меню, HUD
- `level-select`: список схем-завдань (з радянськими «службовими» назвами), відкриваються послідовно.
- `game-screen`: сітка-кристал з пінами по краях; `layer-selector` (custom); `waveform-chart` (custom) — еталон і фактичні сигнали кожного піна в часі; текст специфікації.
- `tutorial-window`: відео-інструкція (тепер — на YouTube, вбудоване вже не працює).
- `end-screen`: схема прийнята (?).

## Фічі поза полем
- `levels-sequential` + `level-unlock`.
- Збереження прогресу в браузері (?).
- Рівні спираються на справжні цифрові схеми — гру радять людям зі знанням електроніки.

## Варіації й родичі
- Zachtronics: SHENZHEN I/O (плата з мікроконтролерами), [tis-100](tis-100.md), [spacechem](spacechem.md), [infinifactory](infinifactory.md).
- Родичі: [robot-odyssey](robot-odyssey.md) (логічні вентилі всередині роботів), Wireworld (клітинний автомат-електроніка), Turing Complete / NandGame / MHRD (від NAND до процесора) (?), Minecraft-редстоун.
- Осі варіацій: **елементи** (готові вентилі / транзистори з геометрії шарів); **поле** (один шар / кілька шарів з via); **перевірка** (таблиця істинності / хвилі в часі); **оцінка** (нема / площа / кількість елементів).

## Цікавинки для курсу
- Шари клітини (n, p, метал, via) і звʼязність кожного шару окремо — 🥉.
- Утворення транзистора з перетину двох смуг — розпізнавання патерну на сітці — 🥈.
- Поширення сигналу мережами з керованими ключами (флуд з перевіркою затворів до стабілізації) — 🥇.
- Діаграма хвиль: еталон проти факту з підсвіткою розбіжності — 🥉.
- Рівні-«справжні схеми»: суматор, тригер, мультиплексор як тести — 🌳 (дані).

## Мапа на каталог
- Є: `cell-click` · `drag-drop-piece` (протягування) · `sequential-levels` / `level-unlock` / `level-select` · `game-screen` · `end-screen` · `tutorial-window`.
- **Нема** → пропозиції карток:
  - `+layered-grid-drawing` «Малювання шарами на клітині» · interface/input · 🥉.
  - `+signal-propagation` «Сигнал іде провідною мережею» · entities/interact · 🥈.
  - `+transistor-crossing` «Ключ із перетину двох типів доріжок» · entities/interact · 🥈.
  - `+layer-via` «Зʼєднання шарів у клітині» · entities/legality · 🌳; `+edge-io-pins` · 🌳.
  - `+waveform-spec` / `+waveform-compare` «Еталонні хвилі в часі й порівняння» · game-logic/win · 🥉.
  - `+io-test-streams` (як у TIS-100), `+solution-metrics`, `+step-execution`.

## Пропозиції до словників
- `+trigger:signal(net)` — у мережі зʼявився/зник сигнал.
- `+cond:powered(net)` — мережа під сигналом.
- `+effect:power(net)` — подати сигнал у мережу; `+effect:draw(layer, cell)` — намалювати шар у клітині (≠ `set_cell`: шари накладаються).
- `+role:wire`, `+role:gate`, `+role:pin`.
- `+window:waveform-view`; `+ui:layer-selector`, `+ui:waveform-chart`.

## Джерела
- ⭐ [Zachtronics: KOHCTPYKTOP](https://www.zachtronics.com/kohctpyktop-engineer-of-the-people/) — суть (мікросхеми за специфікаціями), рівні за справжніми схемами, складність, туторіал на YouTube.
- [Wikipedia: Zachtronics](https://en.wikipedia.org/wiki/Zachtronics) — рік 2009.
- [Туторіал Zachtronics](https://www.youtube.com/watch?v=-7Wf7h5QlUA) — побудова й перевірка схем.

## Непевне
- (?) Формулу Design Score та умови реєстрації рекордів не встановлено.
- (?) Кількість рівнів і збереження прогресу не встановлені.
