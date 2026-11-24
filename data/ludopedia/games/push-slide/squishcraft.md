---
title: SquishCraft
slug: squishcraft
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2022
platforms: [Windows, Linux, web]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2081180/SquishCraft/", best: true, note: "повна гра: 60+ рівнів, 15 досягнень, редактор; трейлер і 8 скриншотів з лазерами, дзеркалами, порталами"}
  - {kind: itch, url: "https://bcat112a.itch.io/squishcraft", note: "безкоштовне демо в браузері; керування: WASD/стрілки, Z undo, R рестарт, Tab — вибір рівня, Space — увійти в рівень"}
  - {kind: other, url: "https://steamcommunity.com/app/2081180/reviews/?browsefilter=toprated&l=english", note: "відгуки гравців: «sokoban title with a neat squishing mechanic», тісні рівні"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=SquishCraft+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 30
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, reach-exit, beam-tracing, mirror-reflect, button-toggle, teleport, undo-redo, restart-level, level-select, level-unlock, in-game-editor, +squish-merge, +color-channels, +spike-block, +walkable-hub, +sprite-mods]
proposes: ["+effect:squish", "+cond:squishable", "+card:squish-merge", "+card:color-channels", "+card:walkable-hub", "+feature:sprite-mods"]
author: opus
date: 2026-11-23
---

# SquishCraft — сокобан, де блоки, яким нікуди їхати, сплющуються й діляться клітиною

## Суть
Покроковий сокобан bcat112a (Unity, 2022): гравець — блок з обличчям, мета рівня — дійти до клітчастого прапорця. Головний трюк — **сплющування**: «сквіш»-блоки (дівчинка-кішка), яким при поштовху нікуди рухатись, стискаються вдвоє й ділять одну клітину з сусідом; самого гравця сплющити не можна. Навколо цього — лазери з дзеркалами й кольоровими приймачами, кнопки, кольорові стрілки, шипи, портали. Рівні вибираються в хабі, по якому ходиш, як по рівню; у Steam-версії є редактор і заміна спрайтів.

## Поле і час
- Квадратна сітка; чорні клітини — стіни, сині — підлога (зі скриншотів). Хаб — теж клітинне поле з цифрами-входами в рівні.
- Шари (?): підлога · стрілки, кнопки, ями з шипами · блоки й гравець · промені лазерів.
- Хід = крок гравця; часу нема. Половинки блоків малюються в частині клітини — горизонтально або вертикально.

## Сутності
Список — з офіційної таблиці спрайтів для модів; поведінку більшості джерела не описують.

| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гравець (Player) | player | — | рух 4 напрямки; штовхає; не сплющується |
| Сквіш (Squishy) | object | ціла / половина | штовхається; затиснутий — стискається вдвоє й ділить клітину |
| SquishableX | object | вісь | сплющується лише вздовж однієї осі (?) |
| Стіна | static | — | непрохідна |
| Прапорець | static | — | мета рівня |
| Лазер | source | напрям | випускає промінь |
| Дзеркало | object | діагональ | повертає промінь на 90° |
| Скло | object | — | промінь проходить крізь нього (?) |
| Приймач лазера | switch | колір 0–6; on / off | світиться, коли в нього влучає промінь |
| Кнопка | switch | колір; on / off | вмикає пристрої свого кольору (?) |
| Стрілка / зворотна стрілка | gate | колір; on / off | пропускає в один бік, стан залежить від кольору (?) |
| Яма з шипами | hazard | колір; on / off | вмикається й вимикається (?) |
| Шипастий блок | object | — | знищує позначені «spikable» обʼєкти (?) |
| Портал / складений портал | terrain | поведінка в редакторі | телепорт; що робить складений — (?) |
| «?»-блок | static | — | зникає після проходження рівня й відкриває шлях у хабі |
| Цифра-вхід | zone | номер | у хабі: Space — увійти в рівень |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `contact(player, block)` → ЯКЩО `free(cell_behind_row)` → ТО `push`.
- КОЛИ `contact(player, squishy)` → ЯКЩО `not free(cell_behind)` і `custom: «попереду ще один сквіш чи сплющуваний блок»` → ТО `custom: «обидва стискаються до половини й займають одну клітину»` (?).
- КОЛИ `contact(squishy, player)` → ТО `block` — гравця не сплющити (devlog).
- КОЛИ `line_of_sight(laser, receiver)` → ТО `set_state(receiver, on)`, `custom: «пристрої того самого кольору перемикаються»` (?).
- КОЛИ `contact(beam, mirror)` → ТО `custom: «промінь повертає на 90°»`.
- КОЛИ `enter(object, button)` → ТО `set_state(devices_of_color, on)` (?).
- КОЛИ `enter(player, portal)` → ТО `teleport(player, pair)` (?).
- КОЛИ `contact(player, flag)` → ТО `win`, `unlock(hub_path)` — «?»-блоки в хабі зникають.
- КОЛИ `input(undo)` → ТО `undo(1)`; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: гравець на прапорці. · Поразка: (?) — чи вбивають шипи. · Рахунку нема.

## Керування і ввід
- WASD / стрілки — крок; Z — undo; R — рестарт; утримати Tab — вибір рівня; Space — увійти в рівень з хабу; Esc — меню. Також миша й геймпади Xbox / PlayStation.

## Вікна, меню, HUD
- `main-menu` — титул з головами, що крутяться (спрайт «Stick»).
- `level-select` — хаб-поле з цифрами-входами й «?»-блоками; утримання Tab — швидкий вибір; лічильник на кшталт «12/8» у куті хабу (?).
- `game-screen` — поле, HUD нема (?).
- `pause-menu` (Esc) (?).
- `editor-window` (Steam): палітра елементів, «Add Child Level», налаштування порталу й «?»-блоків, перейменування й видалення рівнів.

## Фічі поза полем
- 60+ рівнів у світах (згадано «world 5 mechanic»), хаб з відкриттям шляхів.
- `undo`, `restart-level`.
- `level-editor` з дочірніми рівнями; власні рівні грають із механіками всіх світів.
- `custom-skins`: заміна спрайтів PNG-файлами в теці `Mods/Sprites` (гравець, сквіш, сітка, шипи, колір променя, фон).
- 15 досягнень Steam; демо на itch (браузер, macOS).

## Варіації й родичі
- Родичі: `sokoban`; «Inspired by baba is you» (itch); блоки, що міняють розмір, — `scalebox`, `shrink-rooms`; лазери й дзеркала — `laser-tank`.
- Осі варіацій:
  - **що буває з блоком, якому нікуди**: стоїть (Sokoban) / сплющується й ділить клітину (SquishCraft) / зникає;
  - **розмір блока**: цілий / половина клітини;
  - **хто сплющується**: усі блоки / лише сквіші / за віссю (SquishableX); гравець — ніколи.

## Цікавинки для курсу
- Дві половинки в одній клітині: модель клітини з місткістю 2 і перевірка поштовху — 🥉.
- Лазер з дзеркалами й кольоровими приймачами, що перемикають пристрої свого кольору — 🥉.
- Хаб як звичайне поле з цифрами-входами й блоками, що зникають після проходження — 🌳.
- Заміна спрайтів з теки модів за іменем файла — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `reach-exit` ↔ прапорець; `beam-tracing` + `mirror-reflect` ↔ лазери й дзеркала; `button-toggle` ↔ кнопки й приймачі; `teleport` ↔ портали; `undo-redo` + `restart-level`; `level-select` + `level-unlock` ↔ хаб і «?»-блоки; `in-game-editor` ↔ редактор у Steam.
- **Нема** → пропозиції карток:
  - `+squish-merge` «Затиснутий блок стискається й ділить клітину» · entities/legality · 🥉 · слот {axis: x|y|both}.
  - `+color-channels` «Перемикачі й пристрої звʼязані кольором» · entities/interact · 🌳 · слот {colors: 7}.
  - `+spike-block` «Блок знищує позначені обʼєкти» · entities/interact · 🌳.
  - `+walkable-hub` «Вибір рівня — поле, по якому ходиш» · levels/progression · 🌳.
  - `+sprite-mods` «Заміна спрайтів файлами» · interface/render · ☘️.

## Пропозиції до словників
- `+effect:squish` — блок стискається до половини й ділить клітину з іншим.
- `+cond:squishable` — обʼєкт можна сплющити (гравець — ні).
- `+card:squish-merge` · `+card:color-channels` · `+card:walkable-hub` — див. «Мапа на каталог».
- `+feature:sprite-mods` — заміна графіки файлами користувача.

## Джерела
- ⭐ [Steam: SquishCraft](https://store.steampowered.com/app/2081180/SquishCraft/) — «push and squish blocks», 60+ рівнів, 15 досягнень, 8 скриншотів (прапорці, сквіші й половинки, лазери, дзеркала, скло, кольорові стрілки, хаб з цифрами); Steam News: редактор, «?»-блоки, поведінка зеленого порталу, «world 5 mechanic», заміна спрайтів з таблицею імен усіх обʼєктів.
- [itch.io: SquishCraft](https://bcat112a.itch.io/squishcraft) — демо, керування, «Inspired by baba is you»; devlog «made player not squishable».
- [Відгуки Steam](https://steamcommunity.com/app/2081180/reviews/?browsefilter=toprated&l=english) — «sokoban title with a neat squishing mechanic», тісні рівні, перші світи найкращі.
- YouTube: пошук «SquishCraft gameplay».

## Непевне
- (?) Точне правило сплющування (коли саме, чи будь-які два блоки, чи половинки зливаються назад) — з короткого пошукового опису («each part half as large») і скриншотів, не з гри.
- (?) Поведінка скла, стрілок, ям з шипами, шипастого блока, складеного порталу — лише з назв спрайтів і скриншотів.
- (?) Чи undo без ліміту; що означає «12/8» на хабі.
- (?) Сторінка itch називає платформи HTML5 і macOS для демо; Linux у Steam — бета-гілка.
