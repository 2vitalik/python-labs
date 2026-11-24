---
title: Kiko's Apple Adventure
slug: kikos-apple-adventure
aka: [Kiko]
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
year: 2025
platforms: [Windows, macOS, Switch, PS4, PS5, Xbox]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2916300/Kikos_Apple_Adventure/", best: true, note: "опис: штовхати яблука, рухати плоти, перехитрити ворогів; 50+ пазлів, будь-який можна пропустити; теги Sokoban, Turn-Based, Grid-Based Movement, Level Editor"}
  - {kind: other, url: "https://www.thexboxhub.com/kikos-apple-adventure-review/", note: "рецензія Xbox (3,5/5): плоти ковзають до упору, акули, вири-портали, бабаки й нори, undo після смерті, мапа світу"}
  - {kind: itch, url: "https://lunardust.itch.io/kikos-apple-adventure", note: "ранні демо 2024–2025; керування: WASD, пробіл — взаємодія, Z — undo, R — рестарт"}
  - {kind: other, url: "https://medialabdemoday.aalto.fi/2024-winter/kikos-apple-adventure/", note: "студентський проєкт Aalto Media Lab, зима 2024"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Kiko%27s+Apple+Adventure+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, inertia-slide, carrier-platform, teleport-pair, line-of-sight-attack, thief, dig-hole, player-death, undo-unlimited, restart-level, skip-level, world-map, achievements-window, save-autosave, +raft-slide, +undo-after-death, +lure-enemy, +fast-travel, +apple-counter]
proposes: ["+card:raft-slide", "+card:lure-enemy", "+feature:fast-travel"]
author: opus
date: 2026-11-23
---

# Kiko's Apple Adventure — ведмедик штовхає яблука на пліт, а пліт ковзає морем до упору, поки акули чатують на одній лінії

## Суть
Покроковий Sokoban на островах (PawPaw Games, 2025): ведмедик Kiko збирає яблука на пиріг. У кожному пазлі треба заштовхати одне чи кілька яблук на пліт; пліт рухається як у ковзному пазлі — їде, доки не впреться в острів чи інший блок, і зупинити його посеред шляху не можна. Ускладнюють акули (полюють на пліт, щойно стали з ним на одну лінію), вири, що переносять Kiko, ворогів і яблука, та бабаки, які риють нори й крадуть яблука. 50+ пазлів на мапі островів, будь-який можна пропустити.

## Поле і час
- Квадратна сітка (тег Grid-Based Movement): острови-суша і вода; розміри пазлів — (?).
- Шари: вода / суша / нора → обʼєкти (яблука, плоти) → істоти (Kiko, акули, бабаки).
- Хід = крок Kiko; вороги реагують у відповідь (тег Turn-Based) — `time: turn`.
- Камера на пазл; між пазлами — мапа островів.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Kiko (ведмедик) | player | — | рух 4 напрямки; штовхає яблука; стає на пліт і зіскакує на вільну сушу |
| Яблуко | object | — | зсувається на 1, якщо за ним вільно; ціль — на пліт |
| Пліт | object | — | ковзає водою до острова чи блока; везе Kiko і яблука |
| Вода | terrain | — | Kiko ходить лише сушею і плотом |
| Острів (суша) | terrain | — | зупиняє пліт |
| Акула | enemy | — | на одній лінії з плотом — кидається на нього; з Kiko на плоту — зʼїдає Kiko, без — зʼїдає пліт |
| Бабак | enemy | — | риє нору; краде яблука |
| Нора | terrain | — | хід бабака; закрита нора не випускає ворога |
| Вир | terrain | парний (?) | переносить Kiko, ворогів і яблука, як портал |
| Відьма, друзі-ведмеді | neutral | — | NPC на мапі (демо v0.6.0) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(kiko, dir)`; вода чи перешкода → `block`.
- КОЛИ `contact(kiko, apple)` → ЯКЩО `free(cell_behind)` або `occupied(cell_behind, raft)` → ТО `push`; інакше `block` (Sokoban: потрібне місце за яблуком).
- КОЛИ `input(dir)` → ЯКЩО `occupied(raft, kiko)` і `cell(next_cell, water)` → ТО `slide(raft, dir)` з Kiko і яблуками на ньому, до острова чи блока (?).
- КОЛИ `input(dir)` → ЯКЩО `occupied(raft, kiko)` і `free(shore_cell)` → ТО `move(kiko, dir)` (зіскочити); яблуко в кутку може замкнути Kiko на плоту.
- КОЛИ `line_of_sight(shark, raft)` → ТО `custom: «акула кидається до плоту»`.
- КОЛИ `contact(shark, raft)` → ЯКЩО `occupied(raft, kiko)` → ТО `lose` (Kiko зʼїдено); інакше `disappear` (пліт зʼїдено).
- КОЛИ `enter(kiko | enemy | apple, whirlpool)` → ТО `teleport` (до пари) (?).
- КОЛИ `custom: «бабак бачить яблуко біля нори»` → ТО `custom: «тягне яблуко в нору»` (крадіжка) (?).
- КОЛИ `custom: «бабака спонукали рити»` → ТО `spawn_at(hole, …)` (?); КОЛИ `occupied(hole, apple | kiko)` → ТО `block` для бабака (закрита нора не випускає).
- КОЛИ `all_on(apple, raft)` → ТО `win`, `counter(apples, +n)` (?).
- КОЛИ `input(z)` → ТО `undo(1)` — і після смерті; КОЛИ `input(r)` → ТО `restart`.
- Перемога: яблука на плоту (?). · Поразка: акула зʼїла Kiko → undo. · Рахунок: лічильник зібраних яблук на мапі.

## Керування і ввід
- WASD / стрілки, D-pad (з v1.2.1) або стік — крок; пробіл — взаємодія (розмова з NPC (?)); Z — undo; R — рестарт.
- Повна підтримка контролера (v1.1.0), режим «лише клавіатура».

## Вікна, меню, HUD
- `main-menu` (?) → `map-window` — мапа островів у стилі Super Mario World: кнопки рівнів, швидке переміщення між відвіданими островами, NPC.
- `game-screen`: пазл; HUD — лічильник яблук (?).
- `dialogue-window` — вступна анімація про пиріг і розмови з NPC.
- `settings-window` — гучність (Custom Volume Controls), мова (8 мов).
- `achievements-window` (Steam).

## Фічі поза полем
- `world-map` з островами (острів Kiko, острів акул; острови 4–5 — бабаки зі своєю темою), швидке переміщення між відвіданими.
- `skip-level` без ліміту: будь-який пазл можна пропустити й повернутись.
- `undo` без ліміту, у тому числі після смерті; `restart-level`.
- `autosave` (Save Anytime, Steam Cloud), `achievements`, `gamepad-support`, `localization`.
- Тег Level Editor — редактора в описі не знайшов (?).

## Варіації й родичі
- Родичі: `sokoban`, `ice-sliding-puzzles` / `pengo` (ковзання до упору), `adventures-of-lolo` (вороги з жорсткою поведінкою в Sokoban-кімнаті), `thinky/a-monsters-expedition` (острови й вода).
- Осі варіацій:
  - **рух носія**: пліт ковзає до упору (Kiko) / їде на 1 / за кнопкою;
  - **ворог**: перешкода / полює по лінії бачення (акула) / краде цілі (бабак);
  - **ціна смерті**: рестарт / undo після смерті (Kiko).

## Цікавинки для курсу
- Пліт: ковзання до упору з пасажирами (Kiko + яблука) — 🌳.
- Акула: лінія бачення на пліт і два наслідки залежно від того, хто на плоту — 🌳.
- Вир-портал для трьох видів сутностей — ☘️.
- Бабак-злодій і нора, яку можна закрити обʼєктом — 🥉 (правила взаємодії з (?) — треба дослідити).
- Undo, що відкочує й смерть (стек станів з подією «програв») — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ яблука; `impassable-cells` ↔ вода; `inertia-slide` + `carrier-platform` ↔ пліт; `teleport-pair` ↔ вири; `line-of-sight-attack` ↔ акули; `thief` + `dig-hole` ↔ бабаки; `player-death`; `undo-unlimited`, `restart-level`, `skip-level`; `world-map`; `achievements-window`; `save-autosave`.
- **Нема** → пропозиції карток:
  - `+raft-slide` «Носій, що ковзає водою до упору з усім, що на ньому» · entities/move · 🌳 · слот {stops: land|block}.
  - `+lure-enemy` «Гравець як приманка: відвести ворога в кут» · entities/move · ☘️ — акули на Kiko.
  - `+undo-after-death` «Undo відкочує смерть» · game-logic/history · ☘️; `+fast-travel`, `+apple-counter`.

## Пропозиції до словників
- `+card:raft-slide` · `+card:lure-enemy` — див. «Мапа на каталог».
- `+feature:fast-travel` — миттєве переміщення між відвіданими вузлами мапи світу.

## Джерела
- ⭐ [Steam: Kiko's Apple Adventure](https://store.steampowered.com/app/2916300/Kikos_Apple_Adventure/) — опис, 50+ пазлів, пропуск пазлів, вороги «with fun and surprising behaviors», теги; Steam News: демо v0.6.0 (мапа, NPC, швидке переміщення, вир, акула, лічильник яблук), v1.1.1 (бабак і нора, undo «groundhog loop»), консолі 2026.
- [The Xbox Hub: рецензія](https://www.thexboxhub.com/kikos-apple-adventure-review/) — ціль «get one or more apples onto a raft», плоти до упору, акули на лінії, вири як портали, бабаки й нори, undo після смерті, мапа SMW.
- [itch.io (lunardust)](https://lunardust.itch.io/kikos-apple-adventure) — керування WASD / Space / Z / R, devlog 2024–2025.
- [Aalto Media Lab Demo Day 2024](https://medialabdemoday.aalto.fi/2024-winter/kikos-apple-adventure/) — походження проєкту.
- YouTube: пошук «Kiko's Apple Adventure gameplay».

## Непевне
- (?) Як саме рухається пліт: Kiko стоїть на ньому й тисне напрям, чи штовхає з берега — рецензія каже лише «hop onto the raft to reposition» і «до упору».
- (?) Точна умова перемоги (усі яблука на плоту чи потрібна кількість) і що далі з плотом.
- (?) Поведінка бабака: що його «спонукає» рити, куди веде нора, як саме він краде яблука.
- (?) Вири парні чи односторонні; «портали» з рецензії — ті самі вири чи окремий елемент.
- (?) Чи акула рухається на 1 клітину за хід чи кидається одразу до плоту.
