---
title: You Are Key and You Want to Open All the Chests
slug: you-are-key
aka: [You are key, «Ти — ключ»]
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
year: 2026
platforms: [web]
links:
  - {kind: itch, url: "https://nebu-soku.itch.io/you-are-key-and-you-want-to-open-all-the-chests", best: true, note: "грати в браузері (PuzzleScript), 5 рівнів; коментар: скриню з ключем у шпарині можна зсувати вбік, поштовх не повертає ключ"}
  - {kind: other, url: "https://www.puzzlescript.net/editor.html?hack=0b1315e7e796f2847a3d3b95d7e8d2b5", note: "сирець PuzzleScript (gist 0b1315e7…, 2026-02-22): обʼєкти, правила, умови перемоги, рівні"}
  - {kind: other, url: "https://nebu-soku.itch.io/you-are-key-and-you-want-to-open-all-the-chests/devlog/1409152/fixed-an-unintended-solution-of-lv3", note: "devlog 23.02.2026: виправлено непередбачений розвʼязок рівня 3"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=You+are+key+and+you+want+to+open+all+the+chests", note: "пошук; проходження"}
stage: v1
coverage: 80
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, facing-icon, orientation-state, button-toggle, sequential-levels, checkpoint, undo-unlimited, restart-level, +keyhole-entry, +facing-by-free-step, +carry-in-lock, +open-needs-space, +opened-becomes-obstacle, +open-all-containers, +flip-screen-rooms]
proposes: ["+effect:open", "+cond:side_faces", "+card:keyhole-entry", "+card:facing-by-free-step", "+card:open-needs-space", "+card:opened-becomes-obstacle"]
author: opus
date: 2026-11-23
---

# You Are Key — ти ключ: увійди в шпарину кожної скрині й поверни, але скрині, що відкриваються, займають місце

## Суть
Мініатюрна PuzzleScript-головоломка nebu soku (5 рівнів): аватар — **ключ**, що дивиться туди, куди востаннє ступив. Кожна скриня має шпарину з одного боку; ключ входить у неї, лише рухаючись назустріч шпарині й дивлячись у тому ж напрямку, а «поворот» (ще один крок уперед) відкриває скриню, лише якщо за нею вільно для кришки. Відкрита скриня з кришкою стає нерухомою перешкодою на 2 клітини, тож порядок відкриття й розстановка скринь поштовхами — увесь пазл. Скриню з ключем у шпарині можна везти вбік, а поштовх не повертає ключ.

## Поле і час
- Квадратна сітка кімнат-лабіринтів; екран — 23×18 клітин (`flickscreen 23x18`), фінальний рівень вищий за екран, камера перескакує з екрана на екран.
- Шари (з сирця): тло → декор (дерева, черепи, плитки — розкидаються випадково на старті, лише вигляд) → плити-цілі → обʼєкти (ключ, скрині, стіни, відкриті скрині, кришки, статуя) → верхній шар анімацій.
- Хід = натискання клавіші; анімації повороту ключа й відкриття кришки йдуть тіками `realtime_interval 0.03`, під час них ввід скасовується (`time: turn`).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Ключ | player | напрям U/R/D/L | крок у вільну клітину повертає його в бік кроку; штовхає скриню, не повертаючись; входить у шпарину |
| Скриня | object | бік шпарини U/D/L/R | зсувається на 1 від поштовху; ланцюгом не штовхається; ціль — відкрити |
| Ключ у шпарині | player | бік входу | назад — виходить; уперед — повертається (відкриття); убік — їде разом зі скринею |
| Відкрита скриня | static | бік відкриття | нерухома перешкода; ключ у ній ходить лише назад |
| Кришка | static | — | лягає в клітину за відкритою скринею; непрохідна |
| Стіна, зовнішня стіна, статуя | static | — | непрохідні |
| Плита-ціль | switch | темна / засвічена | фінальний рівень: скриня, відкрита на плиті, засвічує її |
| Велика скриня | static | 5×3, шпарина в центрі нижнього ряду | фінал: ключ входить знизу й повертає — зникають усі скрині |
| Невидима скриня | object | — | фінальний рівень: схована під декором, тримає рівень незавершеним до великої скрині |
| Чекпойнт | switch | — | ключ ступив — збереження стану |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(key, dir)`, `face(key, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next_cell, wall|open_chest|lid|statue)` → ТО `block` (напрям ключа не змінюється).
- КОЛИ `contact(key, chest)` → ЯКЩО `facing(key, dir)` і `custom: «шпарина скрині звернена до ключа»` → ТО `custom: «ключ входить у шпарину»` (займає клітину скрині), `set_state(key, in_keyhole)`.
- КОЛИ `contact(key, chest)` → ЯКЩО `custom: «ключ дивиться не туди або шпарина з іншого боку»` і `free(cell_behind)` → ТО `push`, `move(key, dir)` без повороту ключа; інакше `block` (дві скрині підряд не штовхаються).
- КОЛИ `input(back)` → ЯКЩО `state(key, in_keyhole)` і `free(cell_behind_key)` → ТО `custom: «ключ виходить зі шпарини»`, скриня лишається на місці.
- КОЛИ `input(side)` → ЯКЩО `state(key, in_keyhole)` і `free(next_cell)` → ТО `custom: «скриня з ключем зсувається вбік разом»`; скриня чи стіна збоку → `block` (ключ у шпарині не штовхає).
- КОЛИ `input(forward)` → ЯКЩО `state(key, in_keyhole)` і `free(cell_beyond_chest)` → ТО `custom: «поворот ключа»`, `transform(chest, open_chest)`, `spawn(lid)` у клітину за скринею; ключ лишається у відкритій скрині.
- КОЛИ `input(forward)` → ЯКЩО `state(key, in_keyhole)` і `occupied(cell_beyond_chest, chest|obstacle)` → ТО `custom: «кришка вдаряється й закривається»` (анімація), стан не змінюється.
- КОЛИ `input(side)` → ЯКЩО `state(key, in_open_chest)` → ТО `block`; назад — вихід, і відкрита скриня назавжди стає перешкодою.
- КОЛИ `all_gone(chest)` → ЯКЩО `not state(key, in_keyhole)` і анімацій нема → ТО `win`, `next_level`.
- Фінал: КОЛИ `custom: «скриню відкрито на плиті»` → ТО `set_state(pad, lit)`, `counter(lit, +1)`, `checkpoint`.
- Фінал: КОЛИ `counter(lit, =, 4)` → ТО `custom: «дорога засвічується клітина за клітиною»` (ввід заблоковано), `set_cell(wall, floor)` — прохід до великої скрині (?).
- Фінал: КОЛИ `enter(key, big_chest_keyhole)` → ЯКЩО `input(up)` → ТО `custom: «усі скрині рівня зникають, разом із невидимою»`, `win`, `message("Enough with opening?")`, `message("Thanks for playing!")`.
- КОЛИ `input(z)` → ТО `undo(1)`; КОЛИ `input(r)` → ТО `restart` (до останнього чекпойнта).
- Перемога: відкрито всі скрині, ключ не в шпарині. · Поразка: формально нема; кришці нема місця чи скриня заперта → undo. · Рахунку нема.

## Керування і ввід
- Стрілки / WASD — крок (з поштовхом, входом у шпарину, поворотом); Z — undo; R — рестарт; X / пробіл (action) — у фінальному епілозі теж «повертає» велику скриню (з сирця).
- Головне в керуванні: напрям ключа = напрям останнього **вільного** кроку, тож перед шпариною потрібен розбіг хоча б на 1 клітину.

## Вікна, меню, HUD
- `splash-screen` / `main-menu` (титул PuzzleScript): назва, автор, «start game» / «continue».
- `game-screen`: кімната на весь екран; HUD нема; ключ показує свій напрям спрайтом.
- `custom-window` — повідомлення PuzzleScript між фінальним рівнем і епілогом: «Enough with opening?», «Thanks for playing!».
- Переходи: титул → рівні 1–4 → фінальний рівень (кілька екранів) → повідомлення → епілог (ключ уже у великій скрині).

## Фічі поза полем
- `levels-sequential`: 4 малі рівні + фінальний багатоекранний з епілогом.
- `undo` без ліміту, `restart-level`, `checkpoint` (плитка й засвічування плити), `continue` з титулу.
- Нема вибору рівнів, налаштувань, рахунку.

## Варіації й родичі
- Родичі в корпусі: `sokoban` (база), `block-in-the-lock` (зліпити ключ під замок), `golden-arrow` (у кожного обʼєкта свій напрям), `kwirk` (обертання від поштовху), `hermits-new-home` (аватар заходить в обʼєкт), `thinky/stephens-sausage-roll` (сторони обʼєкта мають значення).
- Осі варіацій:
  - **вхід в обʼєкт**: нема (Sokoban) / з будь-якого боку / лише з боку шпарини й лише з правильним напрямом аватара (тут);
  - **напрям аватара**: лише спрайт / стан, що змінює лише вільний крок (тут);
  - **результат «використання» обʼєкта**: зникає / стає перешкодою більшого розміру (скриня + кришка) (тут);
  - **рух удвох**: аватар штовхає / аватар везе обʼєкт, у якому сидить (тут — лише вбік).

## Цікавинки для курсу
- Ключ із напрямом, який змінює лише вільний крок, і вхід у шпарину за двома умовами (напрям + бік шпарини) — 🌳.
- Скриня з ключем як одна сутність: вихід назад, рух убік без права штовхати — 🥉 (стан-автомат аватара: вільний / у шпарині / у відкритій скрині).
- Відкриття з перевіркою клітини для кришки й перетворення на 2-клітинну перешкоду — 🌳.
- Фінал: лічильник засвічених плит → анімація дороги з блокуванням вводу → прохід — 🥉.
- Розвʼязувач BFS по станах (позиція й напрям ключа, скрині, відкриті скрині) — 🥈: простір малий, але порядок відкриття змінює поле назавжди.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ скрині; `impassable-cells` ↔ стіни, відкриті скрині, кришки; `facing-icon` + `orientation-state` ↔ напрям ключа й бік шпарини; `button-toggle` ↔ плити фіналу; `sequential-levels`; `checkpoint`; `undo-unlimited`, `restart-level`.
- **Нема** → пропозиції карток:
  - `+keyhole-entry` «Вхід в обʼєкт лише з певного боку й з певним напрямом аватара» · entities/interact · 🌳 · слоти {sides, need_facing}.
  - `+facing-by-free-step` «Напрям змінює лише вільний крок, поштовх — ні» · entities/move · ☘️.
  - `+carry-in-lock` «Аватар усередині обʼєкта везе його вбік, але не штовхає інших» · entities/move · 🌳.
  - `+open-needs-space` «Відкриття потребує вільної клітини для кришки» · entities/interact · ☘️.
  - `+opened-becomes-obstacle` «Використаний обʼєкт стає нерухомою перешкодою більшого розміру» · entities/state · 🌳.
  - `+open-all-containers` «Перемога: відкрито всі контейнери» · game-logic/win · ☘️.
  - `+flip-screen-rooms` «Камера перескакує екранами-кімнатами» · interface/render · 🌳.

## Пропозиції до словників
- `+effect:open` — відкрити контейнер: скриня → відкрита + кришка за нею.
- `+cond:side_faces` — певний бік обʼєкта (шпарина) звернений до А.
- `+card:keyhole-entry` · `+card:facing-by-free-step` · `+card:open-needs-space` · `+card:opened-becomes-obstacle` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: You are key and you want to open all the chests](https://nebu-soku.itch.io/you-are-key-and-you-want-to-open-all-the-chests) — гра в браузері, «5 levels», Made with PuzzleScript, 4,9★ (30 оцінок); коментар про рух скрині вбік і поштовх без повороту ключа.
- [Сирець PuzzleScript](https://www.puzzlescript.net/editor.html?hack=0b1315e7e796f2847a3d3b95d7e8d2b5) — gist `0b1315e7e796f2847a3d3b95d7e8d2b5` (2026-02-22): правила входу, повороту, відкриття, кришки, плит, великої скрині, `WINCONDITIONS: no crate, no ins, no anim`, рівні.
- [Devlog: виправлено непередбачений розвʼязок рівня 3](https://nebu-soku.itch.io/you-are-key-and-you-want-to-open-all-the-chests/devlog/1409152/fixed-an-unintended-solution-of-lv3) — 23.02.2026.
- YouTube: пошук за назвою.

## Непевне
- (?) Яку саме стіну прибирає фінальне правило: у сирці — стіна за 2 клітини від ключа, коли засвічено 4 плити; як це виглядає в грі, не перевіряв.
- (?) Перемикання засвічених плит назад у темні після «дороги» (є в сирці) — схоже на скидання сцени перед виходом до великої скрині; сенс не перевірено в грі.
- (?) Призначення X/пробілу поза епілогом — у правилах action не вживається; Esc — стандартний вихід PuzzleScript на титул.
- (?) Рік 2026 — за датою gist і devlog; дату публікації на itch не бачив.
