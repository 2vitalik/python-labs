---
title: Bunny's Flowers
slug: bunnys-flowers
aka: []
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
year: 2021
platforms: [Windows]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1375480/Bunnys_Flowers/", best: true, note: "опис: кролик іде до бабусі, Sokoban-задачі з «таємничою магічною силою»; теги, 5 досягнень, повна підтримка контролера; трейлер"}
  - {kind: other, url: "https://gamebrain.co/game/bunnys-flowers", note: "добірка цитат з відгуків: портал дає ходити по воді, проходити крізь блоки, зберігати блоки й випускати пізніше"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Bunny%27s+Flowers+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, floor-types, sequential-levels, restart-level, achievements-window, +portal, +portal-pocket, +npc-tips]
proposes: ["+card:portal-pocket"]
author: opus
date: 2026-11-23
---

# Bunny's Flowers — Sokoban з одним магічним порталом: стань на нього й ігноруй, що під ним, або сховай у нього блок

## Суть
Затишна Sokoban-головоломка (zuza, 2021): кролик іде через ліс і озера до бабусі, штовхаючи камʼяні блоки. Уся гра тримається на одній механіці — **єдиному порталі**, який створює гравець: стоячи на ньому, кролик ігнорує те, що під порталом (воду, блок), а блок, заштовхнутий на портал, зберігається в ньому і може проявитися пізніше. Після навчання нових елементів, за відгуками, не додається — рівні досліджують наслідки порталу.

## Поле і час
- Невеликі компактні рівні на сітці (тег Sokoban; клітинність — з тегу й опису, не перевірено очима (?)).
- Шари: підлога (суша / вода) + блоки + портал.
- Покроково (`turn`), часу й ворогів нема.
- Рівні йдуть лінійно (тег Linear) зонами — назви досягнень: Forest, Lakes, Edges.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Кролик | player | — | рух 4 напрямки, штовхає блоки, створює портал |
| Камʼяний блок | object | — | зсувається на 1, якщо за ним вільно |
| Вода | terrain | — | непрохідна без порталу (?) |
| Портал | zone | один на рівень | стоячи на ньому, кролик ігнорує клітину під ним; заштовхнутий блок зберігається |
| Тварини-сусіди | neutral | живуть у будиночках | говорять з кроликом |
| Ціль рівня | static | — | дорога далі, до бабусі (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(bunny, dir)`.
- КОЛИ `contact(bunny, block)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next_cell, water)` і `not occupied(next_cell, portal)` → ТО `block` (?).
- КОЛИ `input(cast)` → ТО `spawn_at(portal, custom: «клітина, яку обирає гравець»)` (?); ЯКЩО `count(portal, ==, 1)` → ТО `custom: «старий портал зникає»` (?).
- КОЛИ `enter(bunny, portal)` → ТО `custom: «клітина під порталом ігнорується»` — кролик стоїть над водою або «всередині» блока.
- КОЛИ `enter(block, portal)` → ТО `pickup` — портал забирає блок на зберігання.
- КОЛИ `custom: «портал прибрано або перенесено»` → ЯКЩО `has(portal, block)` → ТО `spawn_at(block, portal)` — збережений блок проявляється (?).
- КОЛИ `reach(bunny, exit)` → ТО `next_level` (?).
- КОЛИ `input(restart)` → ТО `restart`.
- КОЛИ `contact(bunny, animal)` → ТО `message(dialogue)`; поговорити з усіма — досягнення Chatterbox.
- Перемога: дійти до кінця рівня; фінал — у бабусі (досягнення Goodnight). · Поразки нема. · Рахунку нема.

## Керування і ввід
- Клавіатура (?) і повна підтримка контролера (Steam).
- Стрілки — крок; окрема дія — створити портал (?); рестарт рівня.
- Відгук: керування «трохи незграбне» — не можна швидко набивати напрямки, рестарт не скасовується через undo.

## Вікна, меню, HUD
- `main-menu` (?).
- `game-screen`: рівень у мінімалістичному стилі, кролик, блоки, портал.
- `dialogue-window` — репліки тварин-сусідів.
- `achievements-window` (Steam): Forest, Lakes, Edges, Chatterbox, Goodnight.
- `end-screen` — прихід до бабусі (?).

## Фічі поза полем
- `levels-sequential` лінійна подорож через зони.
- `restart-level`; чи є `undo` ходів — (?).
- `achievements` (5), спокійний саундтрек.
- Підказок і редактора не згадано.

## Варіації й родичі
- Родичі за порталом: `portalbox` (портал на ящику), `a-slugs-dream`, `after-light-fades`.
- Осі варіацій «магічна здатність у Sokoban»:
  - **кількість**: один портал (Bunny's Flowers) / пари порталів (`portalbox`) / без порталів (`sokoban`);
  - **що робить портал з тим, що під ним**: ігнорує (прохід по воді й крізь блок) / переносить у пару (`teleport-pair`);
  - **блок на порталі**: зберігається й випускається пізніше (Bunny's Flowers) / проходить наскрізь / блокує.

## Цікавинки для курсу
- Sokoban-ядро (рух, штовхання, `free(cell_behind)`) — ☘️.
- Вода як прохідність, що залежить від стану (є портал під ногами) — 🌳.
- Портал-кишеня: один на рівень, «сховати блок» і «проявити пізніше» без втрати стану — 🥉 (стан порталу + збережений блок).
- Розвʼязувач BFS, де стан = кролик + блоки + портал + вміст порталу — 🥈.
- Діалоги з NPC-сусідами як тло між рівнями — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `floor-types` ↔ вода; `sequential-levels` ↔ лінійні зони; `restart-level`; `achievements-window`.
- **Нема** → пропозиції карток:
  - `+portal` (уже пропонована) — портал як сутність.
  - `+portal-pocket` «Портал-кишеня: стоячи на ньому ігноруєш клітину під ним; заштовхнутий обʼєкт зберігається й проявляється пізніше» · entities/interact · 🥉 · слоти {portals: 1, capacity: 1 (?)}.
  - `+npc-tips` (уже пропонована) — тут репліки сусідів радше сюжетні, ніж підказки (?).

## Пропозиції до словників
- `+card:portal-pocket` — див. «Мапа на каталог».
- Нових слів у реченнях не знадобилось: правила записано `pickup`, `spawn_at`, `has`, `occupied` і `custom`.

## Джерела
- ⭐ [Steam: Bunny's Flowers](https://store.steampowered.com/app/1375480/Bunnys_Flowers/) — опис «box-pushing challenges using your mysterious magical power», теги (Sokoban, Linear, Logic), 5 досягнень, контролер, 15 березня 2021, zuza.
- [Game Brain](https://gamebrain.co/game/bunnys-flowers) — цитати з відгуків: «cast magic portals… walk on water, phase through blocks, or even store blocks and then manifest them later», «no additional mechanics beyond that», незграбне керування.
- Пошук (WebSearch) — цитата відгуку: «a single portal you can create which lets you ignore what's underneath and "store" whatever you push on top of it»; гра на 1–2 години.
- YouTube: пошук «Bunny's Flowers gameplay».

## Непевне
- (?) Як створюється портал: на клітині кролика чи на обраній, скільки ходів коштує, чи зникає старий — відомо лише, що портал один.
- (?) Коли саме збережений блок проявляється (при перенесенні порталу, за командою чи коли кролик сходить) і скільки блоків портал вміщує.
- (?) Чи вода — єдина «особлива» клітина і чи кролик може пройти крізь блок лише стоячи на порталі.
- (?) Ціль рівня — вихід на край, квітка чи будинок; що роблять квіти з назви — не знайшов.
- (?) Undo ходів: відгук про «undo a level reset» натякає, що undo є, але рестарт ним не скасовується.
- (?) Клітинна сітка — за тегом Sokoban; скриншотів не бачив.
