---
title: Double Trip
slug: double-trip
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: coop
  info: full
  random: none
  goal: state
year: 2025
platforms: [Windows, macOS, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3414480/Double_Trip/", best: true, note: "опис: два персонажі, камені в ями, колоди зʼєднують острови, мапа світу з розгалуженнями, необовʼязкові складні рівні, локальний кооп; трейлер"}
  - {kind: itch, url: "https://maxyland.itch.io/double-trip", note: "та сама гра; гравців 1–2, режими високого контрасту й без тексту"}
  - {kind: other, url: "https://thinkygames.com/features/double-trip-is-the-perfect-sokoban-for-beginners-and-those-after-a-cosy-break/", note: "огляд Thinky Games: камінь — міст через яму, колода котиться збоку й мостить лише воду, обидва до порталу (сторінка віддає 403 у фетчі; текст — з витягу пошуку)"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3414480&count=30&maxlength=0", note: "новини Steam: патч 1.01, перемикання персонажів, рестарт мапи, назви рівнів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Double+Trip+MaxyLAND+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, fill-hole, inertia-slide, floor-types, party-switch, reach-exit, restart-level, world-map, sound-volume, background-music, +all-must-exit, +local-coop, +overworld-travel, +bonus-stage, +typed-fill, +log-roll-side, +avatar-customization]
proposes: ["+cond:across", "+card:typed-fill", "+card:log-roll-side", "+feature:avatar-customization"]
author: opus
date: 2026-11-23
---

# Double Trip — два блоби на острові: камінь засипає яму, колода котиться й мостить воду, до порталу мають дійти обидва

## Суть
Затишний клітинний Sokoban (MaxyLAND, 2025) з двома персонажами-блобами. Острів поділений ямами й водою: **камінь** штовхається як звичайний ящик і, впавши в яму, стає мостом; **колода**, штовхнута збоку, котиться до упору і мостить лише воду, не ями. Кімнату пройдено, коли обидва персонажі стоять у порталі виходу; одному гравцеві персонажі перемикаються, удвох — кожен веде свого.

## Поле і час
- Квадратна сітка плиток: суша-острівці, вода, ями; рівні — кімнати, зʼєднані мапою світу з розгалуженими стежками.
- Шари: підлога (суша / вода / яма / міст) + обʼєкти (камені, колоди) + два персонажі + портал.
- Покроково: світ змінюється лише від кроку (Steam: «Playable without Timed Input»).
- Камера наближається до ділянок мапи; у режимі двох гравців — спільний екран (Steam: Shared/Split Screen Co-op).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Блоб 1, блоб 2 | player | активний / неактивний; вигляд налаштовується | крок 4 напрямки; штовхає камінь і колоду; одному гравцеві — по черзі, удвох — кожен свій |
| Камінь | object | — | зсувається на 1, якщо за ним вільно; у ямі зникає й стає мостом |
| Колода | object | орієнтація (довга вісь) | штовхнута поперек — котиться до упору; у воді стає мостом; ями не мостить |
| Яма | terrain | — | непрохідна; камінь засипає її |
| Вода | terrain | — | непрохідна; колода перекриває її мостом |
| Міст (камінь у ямі / колода у воді) | terrain | — | звичайна прохідна підлога |
| Портал виходу | static | — | ціль кімнати для обох персонажів |
| Вузол мапи світу | zone | звичайний / необовʼязковий складний | вхід у кімнату; стежки розгалужуються |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` → ТО `move(active_blob, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next, water|hole)` → ТО `block` (?).
- КОЛИ `contact(blob, stone)` → ЯКЩО `free(cell_behind_b)` → ТО `push`; інакше `block`.
- КОЛИ `enter(stone, hole)` → ТО `disappear(stone)`, `set_cell(hole, bridge)`.
- КОЛИ `contact(blob, log)` → ЯКЩО `custom: «штовхнули поперек довгої осі колоди»` → ТО `slide(log, dir)` — котиться, доки не вдариться в перешкоду.
- КОЛИ `contact(blob, log)` → ЯКЩО `custom: «штовхнули вздовж осі»` → ТО `push` на 1 (?).
- КОЛИ `enter(log, water)` → ТО `disappear(log)`, `set_cell(water, bridge)`.
- КОЛИ `enter(log, hole)` → ТО `custom: «колода не стає мостом над ямою»` — що саме з нею стається (`block` чи падіння) — (?).
- КОЛИ `input(switch)` → ТО `custom: «перемкнути активного блоба»` (один гравець).
- КОЛИ `all_on(blob, exit_portal)` → ТО `win`, `custom: «повернутись на мапу світу, вузол пройдено»`.
- КОЛИ `input(restart)` → ТО `restart`.
- Перемога: обидва блоби в порталі. · Поразка: формально нема; глухий кут — рестарт. · Рахунку нема.

## Керування і ввід
- Клавіатура або геймпад (повна підтримка; DualShock, DualSense): крок активного персонажа.
- Кнопка перемикання персонажа (один гравець); виділений персонаж має білий контур (патч 1.01).
- Кооп: два гравці на одному пристрої, кожен керує своїм блобом; через Steam Remote Play Together — і дистанційно.
- Сторінка «Керування» в меню (додана оновленням); конкретні клавіші — (?).

## Вікна, меню, HUD
- `main-menu` — гра одному / удвох (?), налаштування, керування.
- `map-window` — мапа світу острова з вузлами-рівнями й розгалуженими стежками.
- `game-screen` — кімната, два персонажі з контуром активного; HUD мінімальний (?).
- `settings-window` — гучність, роздільна здатність з вікном підтвердження зміни, високий контраст, режим без тексту.
- `confirm-dialog` — підтвердження зміни роздільної здатності.
- `character-select` — налаштування вигляду персонажів.
- Переходи: main-menu → map-window → game-screen → (обидва в порталі) map-window.

## Фічі поза полем
- `world-map` з розгалуженими стежками; необовʼязкові складніші рівні (`bonus-stage`).
- `mode-coop` — локальний кооп на двох, спільний екран; Remote Play Together.
- `restart-level`; `undo` — (?).
- `autosave` / Steam Cloud, «Save Anytime».
- `custom-skins` — повністю налаштовувані персонажі.
- `high-contrast`, режим без тексту, `volume-sliders`.
- 9 досягнень Steam.

## Варіації й родичі
- Демо (лютневий Steam Next Fest 2025) — кілька кімнат; рівні між версіями переставляли («Blockage» замінено на «Woodwork», додано «Falling Up»).
- Родичі: [Sokoban](sokoban.md); [Kwirk](kwirk.md) — блок засипає дірку, кілька персонажів; Chip's Challenge — блок у воді стає землею; A Monster's Expedition — колоди котяться й мостять воду.
- Осі варіацій:
  - **що заповнює яму**: будь-який блок / тип блока ↔ тип ями (камінь — лише яма, колода — лише вода);
  - **рух обʼєкта**: на 1 клітину (камінь) / котиться до упору залежно від боку поштовху (колода);
  - **кількість аватарів**: один / два з перемиканням / два гравці одночасно.

## Цікавинки для курсу
- Два персонажі з перемиканням і умовою «обидва в порталі» — 🥉.
- Типізоване заповнення: камінь → яма, колода → вода, таблиця «що в що падає» — 🌳.
- Колода: поперек — котиться до упору, вздовж — інакше; орієнтація як стан — 🥉.
- Кооп на одному полі: два гравці одночасно, без черги ходів — 🥉.
- Мапа світу з розгалуженими стежками й необовʼязковими вузлами — 🥉.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ крок; `push-object` ↔ камінь; `impassable-cells` ↔ вода, ями; `fill-hole` ↔ камінь у ямі; `inertia-slide` ↔ колода котиться до упору; `floor-types` ↔ суша / вода / яма / міст; `party-switch` ↔ два блоби; `reach-exit` ↔ портал; `restart-level` ↔ рестарт мапи; `world-map` ↔ острів; `sound-volume`, `background-music` ↔ гучність, саундтрек.
- **Нема** → пропозиції карток:
  - `+all-must-exit`, `+local-coop`, `+overworld-travel`, `+bonus-stage` — уже пропоновані корпусом.
  - `+typed-fill` «Тип заповнювача ↔ тип ями» · entities/interact · 🌳 · слот {pairs} — дитина `fill-hole`.
  - `+log-roll-side` «Обʼєкт котиться до упору лише поперек своєї осі» · entities/move · 🥉 · слот {axis} — дитина `inertia-slide`.
  - `+avatar-customization` «Налаштування вигляду персонажа» · interface/settings · ☘️.

## Пропозиції до словників
- `+cond:across` — рух поперек довгої осі обʼєкта (колода котиться лише так).
- `+card:typed-fill` — заповнення ями залежить від типу блока.
- `+card:log-roll-side` — кочення до упору залежно від боку поштовху.
- `+feature:avatar-customization` — редагування вигляду персонажів.

## Джерела
- ⭐ [Steam: Double Trip](https://store.steampowered.com/app/3414480/Double_Trip/) — опис, перелік фіч, категорії (кооп, спільний екран, контролери), трейлер.
- [itch: Double Trip](https://maxyland.itch.io/double-trip) — 1–2 гравці, доступність (high-contrast, textless).
- [Thinky Games: огляд](https://thinkygames.com/features/double-trip-is-the-perfect-sokoban-for-beginners-and-those-after-a-cosy-break/) — правила каменю й колоди, портал для обох (сторінка 403; зміст — з витягу пошуку).
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3414480&count=30&maxlength=0) — патч 1.01, демо Next Fest, Box Pushing Fest.
- YouTube: пошук «Double Trip MaxyLAND gameplay».

## Непевне
- (?) Чи блоб може ступити у воду / яму і що тоді (загибель чи просто `block`) — джерела не кажуть.
- (?) Колода: довжина в клітинах, рух при поштовху вздовж осі, що стається на краю ями.
- (?) Чи блоби штовхають один одного, чи треба штовхати удвох («help each other pushing» у витягу) — не перевірено.
- (?) Undo — у джерелах нема, згадано лише рестарт мапи; HUD і клавіші не бачили.
- (?) «Лише 6 пазлів» у відгуку з пошуку — найімовірніше, про демо; кількість рівнів повної гри не названа.
