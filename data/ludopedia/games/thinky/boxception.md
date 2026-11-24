---
title: Boxception
slug: boxception
aka: []
family: thinky
also: [push-slide]
klass: avatar
axes:
  field: nested
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2025
platforms: [web (Unity WebGL)]
links:
  - {kind: itch, url: "https://joszs.itch.io/boxception", best: true, note: "грати в браузері; керування (стрілки/WASD, Z — undo), «inspired by Patrick's Parabox», ThinkyCon Jam 2025; коментарі про замки за глибиною"}
  - {kind: other, url: "https://www.bontegames.com/2025/11/boxception-browser.html", note: "Bart Bonte, 19.11.2025; коментарі-підказки про зелену коробку «2» і вихід на рівень вище"}
  - {kind: other, url: "https://itch.io/jam/thinkycon-jam-2025/rate/4033353", note: "сторінка гри на джемі"}
  - {kind: youtube, url: "https://www.youtube.com/watch?v=Z8vsn5uHdtE", note: "вбудоване на сторінці гри: доповідь «The Programming of Patrick's Parabox» (ThinkyCon 2025) — джерело натхнення, не геймплей Boxception"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Boxception+joszs", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, undo-unlimited, restart-level, player-camera, field-scaling, movement-animation, end-screen, splash-screen, +recursive-boxes, +enter-box, +depth-door, +depth-indicator]
proposes: ["+effect:enter", "+effect:exit", "+cond:depth", "+ui:depth-indicator", "+card:depth-indicator"]
author: opus
date: 2026-11-23
---

# Boxception — світ вкладених коробок, де двері з числом пропускають лише на потрібній глибині

## Суть
Невелика джемова гра за мотивами Patrick's Parabox: гравець ходить сіткою, штовхає коробки й заходить усередину них — кожна коробка містить власну сітку. Головна власна ідея — **двері з числом**: вони відчиняються лише тоді, коли глибина вкладення дорівнює числу, тож коробки треба переставляти одна в одну, щоб «підняти» чи «опустити» двері на потрібний рівень. Це один звʼязаний світ коробок, а не набір рівнів: гравці описують подорож «вгору-вниз» і кажуть, що зелені коробки «бувають одна в одній по черзі». Самовкладення, як у Parabox, нема.

## Поле і час
- Поле — дерево квадратних сіток (`field: nested`): зовнішній рівень і коробки-області всередині; у збірці 11 областей (зовнішня, навчальна, «brown», «green», «blue» тощо) зі сторонами 5, 7 або 9 клітин (?).
- Глибина рахується від зовнішнього рівня; набір спрайтів-чисел 1–12 обмежує її показ.
- Покроково: хід = один крок гравця; без часу й випадковості.
- Камера плавно масштабується до області, в якій стоїть гравець (поля `smoothSpeed`, `zoomScale`); вміст коробок видно мініатюрою (`ViewScript`) (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гравець | player | глибина (показує індикатор) | крок 4 напрямки; штовхає коробки; заходить у коробки й виходить через край |
| Коробка-область | container | колір (brown / green / blue), розмір сітки, батьківська область | штовхається як обʼєкт; має внутрішню сітку з точкою входу; може опинитися всередині іншої коробки |
| Стіна | static | — | непрохідна |
| Підлога | terrain | — | прохідна клітина сітки |
| Двері з числом N | gate | `targetDepth` = 2 або 4 у збірці; спрайт відчинених — пунктирний квадрат | прохідні лише на глибині N, інакше як стіна; рухати не можна |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` → ТО `move(player, dir)`.
- КОЛИ `contact(player, wall)` → ТО `block`.
- КОЛИ `contact(player, box)` → ЯКЩО `free(cell_behind)` → ТО `push` (коробка разом із усім вмістом).
- КОЛИ `contact(player, box)` → ЯКЩО `custom: «поштовх неможливий, а коробка має вхід із цього боку»` → ТО `custom: «увійти: гравець стає в точку входу внутрішньої сітки, глибина +1»` (?).
- КОЛИ `edge(player)` усередині коробки → ТО `custom: «вийти: гравець стає в клітину батьківської сітки поруч із коробкою, глибина −1»`.
- КОЛИ `push` коробки A на коробку B → ЯКЩО `custom: «A може увійти в B»` → ТО `custom: «A стає вкладеною в B»`; глибина A, її дверей і вмісту змінюється.
- КОЛИ `contact(player, door[N])` → ЯКЩО `custom: «глибина = N»` → ТО прохід, `set_state(door, open)`; інакше `block`.
- КОЛИ `input(Z)` → ТО `undo(1)`; кнопка Reset → ТО `restart` (усе до старту).
- КОЛИ `custom: «досягнуто фінальної мети світу»` → ТО `win`, `window(end-screen)` «YOU WIN» (?).
- Поразки нема: глухий кут — undo/reset. · Рахунку нема.

## Керування і ввід
- Стрілки / WASD — крок; Z — undo (коментатори відкочували «все до самого початку»).
- Кнопка Reset в інтерфейсі — скинути світ (`ResetAll`).

## Вікна, меню, HUD
- `splash-screen` / `main-menu` — титул «BOXCEPTION».
- `help-window` або панель на `game-screen` — картинки керування: стрілки «MOVE», Z «UNDO».
- `game-screen` — поточна область зі зумом; індикатор глибини біля гравця (`DepthIndicatorScript`, числа 1–12); кнопка Reset.
- `end-screen` — «YOU WIN».
- Переходи: титул → game-screen (спершу навчальна область) → … → end-screen.

## Фічі поза полем
- `undo` без ліміту (`UndoManagerScript`: історія ходів, `UndoOne` / `UndoMoves`), `restart-level` для всього світу.
- Чекпоінтів нема — гравець у коментарях просить їх для повного релізу.
- Збереження, вибору рівня, налаштувань у збірці не видно.

## Варіації й родичі
- Прямий предок — `thinky/patricks-parabox` (вхід у коробку, вихід за край, коробка в коробці); ще — `thinky/recursed` (скриня-кімната).
- Двері за глибиною — та сама ідея «замок відкриває рівень вкладення», що й `+depth-door` у `thinky/forever-wonder-colour`.
- **Осі варіацій:** вкладення — дерево (тут) / граф із самовкладенням (Parabox); ключ — предмет / глибина (тут); світ — набір рівнів / один звʼязаний світ (тут).

## Цікавинки для курсу
- Дерево сіток: «сусідня клітина» через вхід у коробку й вихід за край — 🥇.
- Глибина обʼєкта як обхід батьків і двері, що порівнюють її з числом, — 🥉.
- Перенесення коробки разом із вмістом між рівнями дерева (зміна батька) — 🥈.
- Undo всього світу як стек станів дерева — 🥉.
- Зум камери до поточної області й мініатюри вкладених коробок — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ крок; `push-object` ↔ коробки; `impassable-cells` ↔ стіни й зачинені двері; `undo-unlimited` + `restart-level` ↔ Z і Reset; `player-camera` + `field-scaling` ↔ зум на область; `movement-animation`; `splash-screen`, `end-screen`.
- **Нема** → пропозиції карток:
  - `+recursive-boxes`, `+enter-box` — уже пропоновані (Parabox, Recursed); тут без самовкладення.
  - `+depth-door` — уже пропонована (Forever Wonder Colour); тут число на дверях = потрібна глибина.
  - `+depth-indicator` «Показ поточної глибини вкладення» · interface/hud · ☘️.

## Пропозиції до словників
- `+effect:enter` / `+effect:exit` — зміна рівня вкладення (повтор пропозиції з Parabox).
- `+cond:depth` — глибина вкладення сутності дорівнює N.
- `+ui:depth-indicator` — число глибини біля гравця.
- `+card:depth-indicator` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Boxception](https://joszs.itch.io/boxception) — гра в браузері, керування, натхнення Parabox, джем; коментарі: «depth-based locks», «depth tracking as 'key'», «interconnected world of boxes», «navigating up and down», «whered my recursion go?».
- [bontegames: boxception](https://www.bontegames.com/2025/11/boxception-browser.html) — коментарі: зелена коробка «2», «Use the 2 green boxes together, they are both in the other at different times», вихід «up a level».
- Збірка Unity (`Build/Prototype 10.data`): імена скриптів і полів (`AreaScript`, `DoorScript.targetDepth`, `ObjectScript.GetDepth`, `DepthIndicatorScript`, `UndoManagerScript`, `CameraScript`), 11 областей і 12 дверей зі значеннями 2/4, спрайти чисел 1–12, «MOVE», «UNDO», «YOU WIN».
- [Доповідь про Parabox](https://www.youtube.com/watch?v=Z8vsn5uHdtE) — вбудована на сторінці гри як натхнення.

## Непевне
- (?) Чия глибина відчиняє двері — гравця (на це вказують індикатор на гравці й «enter it as 2») чи самих дверей; поки гравець у тій самій області, що двері, це одне й те саме.
- (?) Порядок спроб при контакті з коробкою (поштовх → вхід, як у Parabox) і де саме входи в коробках — правило не відіграно, лише зі структури коду й коментарів.
- (?) Розміри сіток 5/7/9 — тлумачення числового поля `AreaScript`; чи ціль світу — конкретна область чи позиція — не знайдено.
- (?) Мініатюри вмісту коробок — за назвами `ViewScript` / `ViewManagerScript`, не бачено.
