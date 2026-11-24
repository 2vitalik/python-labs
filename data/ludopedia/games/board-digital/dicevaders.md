---
title: Dicevaders
slug: dicevaders
aka: [DiceVaders]
family: board-digital
also: [roguelike, tower-lanes]
klass: cursor
axes:
  field: square
  time: turn
  opponent: ai
  info: partial
  random: both
  goal: score
year: 2026
platforms: [PC (Windows / macOS), Switch / Switch 2]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3917700/Dicevaders/", best: true, note: "опис і трейлер: сітка, де розміщення множить очки, ряд кубиків, Chrono (переролл і магазин), Budge (підправити кидок), пари/трійки/четвірки, командири, пілоти StarVaders"}
  - {kind: official, url: "https://pengonauts.com/", note: "сайт розробника Pengonauts"}
  - {kind: other, url: "https://rogueliker.com/dicevaders-review/", note: "огляд: юніти з силою, артефакти привʼязані до стовпців — по одному на грань D6, жертва передніх юнітів, ціль очок росте"}
  - {kind: other, url: "https://macmyths.com/dicevaders-beginner-tips-build-a-reliable-strategy/", note: "сторонній гайд: 6 стовпців, грань = стовпець, атака = Dice Power × сила, Mult, Budge і тріщина, Chrono, Mini-Dice, пілоти"}
  - {kind: other, url: "https://www.pcgamer.com/games/roguelike/bored-with-roguelikes-you-might-still-want-to-play-dicevaders-a-game-about-perfecting-dice-rolls/", note: "огляд PC Gamer (тіло статті у фетчі не відкрилось)"}
  - {kind: other, url: "https://www.pocketgamer.com/dicevaders/", note: "сторінка гри на Pocket Gamer (з пошуку; не відкривав)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Dicevaders+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [run-relics, shop-between-levels, shop-window, round-currency, difficulty-levels, character-select, daily-puzzle, spawn-random-cell, telegraph-marker, unit-xp-skills, game-screen, end-screen, +lane-grid, +dice-roll-pool, +dice-to-column, +dice-nudge, +dice-freeze, +reroll-token, +shop-reroll, +special-combos, +score-multiplier-reset, +target-score-rounds, +boss-fight, +growing-board, +unit-sacrifice, +mini-dice-chain, +artifact-per-column, +commander-perks, +run-modifiers]
proposes: ["+trigger:dice_landed", "+trigger:launch", "+cond:dice_in_column", "+effect:reroll", "+effect:budge", "+effect:repeat", "+role:die", "+role:supply", "+ui:dice-row", "+ui:column-artifacts", "+ui:target-defense", "+window:perk-choice", "+feature:constellations", "+axis:session", "+card:dice-to-column", "+card:dice-nudge"]
author: opus
date: 2026-11-23
---

# Dicevaders — кидаєш кубики в шість стовпців свого війська загарбників: грань обирає стовпець, розставлення юнітів множить атаку

## Суть
Роглайк «навпаки» з всесвіту StarVaders: ти — командир інопланетного вторгнення, а захисники Землі (пілоти) мають **оборону**, яку треба пробити сумою атаки. Поле — сітка з шести стовпців (по одному на грань D6), у клітинах стоять куплені юніти з силою; кинутий кубик падає в стовпець свого значення й запускає юнітів цього стовпця. Кидок не фінал: Chrono перекидає кубики (і оновлює магазин), Budge зсуває грань на ±1, кілька кубиків в одному стовпці дають пари, трійки й четвірки для артефактів. Гравець будує двигун з розстановки юнітів, артефактів над стовпцями й перків командира.

## Поле і час
- **Сітка**: 6 стовпців, пронумерованих 1–6 за гранями кубика; у стовпці кілька рядів клітин-тайлів, юніти стоять знизу вгору («нижні юніти стовпця»). Перк The Duchess дозволяє будувати «до четвертого ряду», тож звичайна висота менша (?).
- Сітка **росте**: є покупка й ефекти «побудувати тайл» (у тому числі випадковий); юніти й токени зʼявляються на випадкових вільних тайлах.
- Над кожним стовпцем — слот артефакта (6 основних); сусідні артефакти можуть підсилювати один одного; частина слотів спершу закрита.
- **Хід**: кинути Base Dice → підправити (Budge, Chrono-переролл, заморожування) → запустити → атака стовпців × Mult → порівняти з обороною пілота. Бій має обмежену кількість ходів; Mult скидається в кінці ходу.
- Між боями — магазин; забіг — розділи (чаптери) з босами-пілотами, 6 складностей і «справжня кінцівка».

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Стовпець 1–6 | zone | номер = грань D6 | запускається кубиком свого значення |
| Тайл сітки | terrain | вільний / зайнятий | місце для одного юніта; додається покупкою чи ефектом |
| Юніт (Token, Apple, Worm, Web, Hemocyte, Worker Bee, Pawn, шахові…) | ally | STR, Shield, Charge, Warped-версія | при запуску стовпця дає атаку; ефекти при знищенні, парі, сусідстві |
| Base Die | object | значення 1–6, Dice Power, стан «тріснутий» | падає в стовпець свого значення; Budge ±1 робить його тріснутим |
| Mini-Die | resource | кількість | додаткові кубики ланцюга після Base Dice; лишок грошей магазину стає Mini-Dice |
| Артефакт | pickup | рідкість (Common…Legendary), рівень/XP, стовпець | пасивне правило для свого стовпця чи всіх; рівнем змінює ефект |
| Командир (10 на старті) | player | стартовий перк, XP, слоти перків | своя механіка: Rage (Blood Beast), Honey (Hex Prince), злиття двох командирів (The Overseer) |
| Пілот (Noel, Roxy, Kaia, Iris, Tippy, The Star…) | boss | Target Defense, здібність | заважає: блокує переролли, тріщить кубики, мітить стовпець, спавнить ляльку, блокує стовпці за розкладом |
| Chrono | resource | кількість | переролл Base Dice або оновлення магазину |
| Budge | resource | кількість | ±1 до грані кубика |
| $ (гроші) | resource | — | покупки в магазині |
| Mult | resource | множник ходу | множить атаку ходу, скидається в кінці ходу |
| Hearts | resource | кількість | «життя» забігу (?); прокляті товари коштують серце |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `turn_start(player)` → ТО `custom: «кинути Base Dice»`; кожен кубик `custom: «падає в стовпець, номер якого = значення грані»`.
- КОЛИ `input(budge(die, ±1))` → ЯКЩО `counter(budge, >, 0)` and not `state(die, cracked)` → ТО `set_value(die, v ± 1)`, `set_state(die, cracked)`, `counter(budge, -1)`.
- КОЛИ `input(freeze(die))` → ТО `set_state(die, frozen)`.
- КОЛИ `input(reroll)` → ЯКЩО `counter(chrono, >, 0)` → ТО `custom: «перекинути незаморожені Base Dice»`, `clear_state(die, cracked)`, `counter(chrono, -1)`.
- КОЛИ `input(launch)` → ТО для кожного стовпця з кубиком `score(+dice_power × STR юнітів стовпця)` (?); юніти інших стовпців мовчать, якщо ефект не каже інакше.
- КОЛИ `custom: «2 / 3 / 4 кубики в одному стовпці»` → ТО `custom: «спрацьовують ефекти пари / трійки / четвірки»` (артефакт стовпця, перк, «пари рахуються як трійки»).
- КОЛИ `custom: «Base Dice відпрацювали»` → ТО `custom: «ланцюг Mini-Dice»` — кожен міні-кубик теж падає в стовпець і запускає його.
- Атака ходу: `multiplier(×Mult)`; КОЛИ `turn_end(player)` → ТО `custom: «Mult скидається»`.
- КОЛИ `counter(attack_total, >=, target_defense)` → ТО `custom: «пілота переможено»`, `window(shop-window)`; оборона росте від бою до бою.
- КОЛИ `custom: «ходи бою скінчились, а оборону не пробито»` → ТО `lives(-1)` (?) / `game_over` (?).
- КОЛИ `input(buy(unit))` → ЯКЩО `counter($, >=, cost)` and `custom: «є вільний тайл»` → ТО `place(player, unit)`; нема місця → `custom: «купити Build Tile»`.
- КОЛИ `custom: «вихід з магазину»` → ТО `custom: «лишок $ перетворюється на Mini-Dice»`.
- КОЛИ `input(skip(planet))` → ТО `custom: «рідкість магазину зростає, решта ходів бою втрачена»`.
- КОЛИ `destroyed(unit)` → ТО `custom: «тригери знищення»` (наприклад, +1 Chrono і +2 Mini-Dice; Apple → дві Worm); жертва передніх юнітів підсилює задніх (огляд Rogueliker).
- КОЛИ `custom: «ефект спавну»` → ТО `spawn_at(unit, random_empty_tile)` (Web, Worker Bee, Apple, Pawn…).
- КОЛИ `custom: «трійка в стовпці із закритим слотом»` → ТО `unlock(artifact_slot)` (?).
- Repeat: `custom: «юніт рахується ще раз»` (+1/+2 Repeat від артефактів).
- Пілоти: Tippy `custom: «блокує стовпці у фіксованому порядку й показує, куди далі»`; Noel — `custom: «Hyperfreeze забороняє переролл»`; Roxy — `set_state(base_dice, cracked)` на старті ходу; Kaia — `custom: «Base Dice у позначеному стовпці підвищують оборону»`; Iris — `spawn_at(puppet, tile)`, якщо ляльки нема; The Star — оборона подвоюється щоразу.
- Перемога: пройти розділи забігу й фінального боса · Поразка: забіг обірвався (?) · Рахунок: атака проти оборони; у Endless — серія перемог.

## Керування і ввід
- Миша, клавіатура або геймпад (повна підтримка; «Playable without Timed Input» — без реакції на час).
- Клік по кубику — заморозити / підправити (Budge ±1); кнопка переролу (Chrono); кнопка запуску.
- У магазині — купити, заблокувати товар, оновити за Chrono; drag юніта на вільний тайл (?).
- Вибір перків у слотах командира; заміна артефактів, коли зʼявляються рідкісніші.

## Вікна, меню, HUD
- `main-menu`: Забіг · Daily · Multiverse Campaign · Endless · Налаштування.
- `character-select`: 10 командирів з перками.
- `difficulty-select`: 6 складностей; `custom-window` Sandbox-налаштування.
- `map-window` / `world-map`: розділи й планети з пілотами (?).
- `game-screen`: сітка 6 стовпців з юнітами (STR на кожному), `column-artifacts` над стовпцями, `dice-row` з кубиками й тріснутими, лічильники Chrono, Budge, $, Mini-Dice, Mult; `target-defense` пілота і `turn-counter`; `telegraph-marker` (куди піде Tippy).
- `shop-window`: юніти, артефакти, Budge, Chrono, Build Tile; кнопки lock і reroll.
- `perk-choice`: вибір перку в слот.
- `end-screen`: підсумок забігу; `achievements-window`.

## Фічі поза полем
- `difficulty-presets` (6 + True Ending), `mode-daily` (Daily Challenges), `mode-endless` із серією, Multiverse Campaign — 13 челендж-режимів, Constellations — модифікатори забігу (`custom-rules`).
- `meta-progression`: XP командирів, перки; `achievements`, `cloud-save`, «Save Anytime».
- `remap-controls`, `gamepad-support`, `mouse-and-keyboard`, гучність; 11 мов (`localization`).

## Варіації й родичі
- Спін-оф `starvaders` (у корпусі, `tactics`): там мех на сітці проти загарбників, що спускаються; тут ролі навпаки, а сітка — двигун очок, не поле бою.
- Родичі за ядром «кидок кубика → активація рядка/стовпця»: Dice Throne, Machi Koro (сума кубиків активує будівлі), Balatro (множник очок проти цілі раунду), Backpack Hero (розстановка = синергії).
- Родичі в корпусі: ігри зі стовпцями-смугами з `tower-lanes` (Inscryption, Wildfrost) — там смуга теж визначає, хто з ким взаємодіє.
- **Осі варіацій**: як кубик обирає місце (грань = стовпець / сума = будівля / вільний вибір) · маніпуляція кубиком (переролл / ±1 / заморозити) · що дає збіг (пара/трійка/четвірка в стовпці) · ріст поля (купити тайл / фіксоване) · ціль (оборона пілота / виживання).

## Цікавинки для курсу
- Кубик → стовпець → атака = Dice Power × сума STR стовпця, × Mult ходу — 🌳 (двигун очок з таблиці).
- Пари/трійки/четвірки в стовпцях і тригери на них — ☘️.
- Budge ±1 зі станом «тріснутий» до переролу і заморожування перед перекиданням — ☘️.
- Ланцюг Mini-Dice після Base Dice з тригерами «коли зіграв у стовпці» — 🥉 (черга подій).
- Сітка, що росте (Build Tile), спавн на випадковий вільний тайл — 🌳.
- Пілоти з здібностями-модифікаторами правил (блок переролу, мічений стовпець, телеграф блоку) — 🥉.
- Оцінка ходу ботом: перебір Budge/переролів і очікувана атака — 🥇.

## Мапа на каталог
- Є: `run-relics` ↔ артефакти; `shop-between-levels` + `shop-window` + `round-currency` ↔ магазин і $; `difficulty-levels`; `character-select` ↔ командири; `daily-puzzle` ↔ Daily Challenges; `spawn-random-cell` ↔ спавн юнітів; `telegraph-marker` ↔ наступний блок Tippy; `unit-xp-skills` ↔ XP артефактів і командирів; `game-screen`, `end-screen`.
- **Нема** → пропозиції карток:
  - `+dice-to-column` «Грань кубика обирає стовпець/ряд, який спрацьовує» · game-logic/score · 🌳.
  - `+dice-nudge` «Підправити грань на ±1 з тріщиною до переролу» · game-logic/economy · ☘️.
  - `+dice-freeze` «Заморозити кубики перед перекиданням решти» · interface/input · ☘️.
  - `+score-multiplier-reset` «Множник ходу, що скидається» · game-logic/score · ☘️.
  - `+unit-sacrifice` «Знищити свого юніта заради бонусу» · game-logic/economy · 🌳.
  - `+mini-dice-chain` «Ланцюг додаткових кубиків після основних» · game-logic/score · 🥉.
  - `+artifact-per-column` «Слот реліквії привʼязаний до стовпця» · game-logic/economy · 🌳.
  - `+commander-perks`, `+run-modifiers` (Constellations) — роглайт-фічі.
  - `+lane-grid`, `+dice-roll-pool`, `+reroll-token`, `+shop-reroll`, `+special-combos`, `+target-score-rounds`, `+boss-fight`, `+growing-board` — уже в корпусі.

## Пропозиції до словників
- `+trigger:dice_landed` — кубик упав у стовпець; `+trigger:launch` — гравець запустив кидок.
- `+cond:dice_in_column` — у стовпці N кубиків (пара/трійка/четвірка).
- `+effect:reroll` (як у StarVaders) · `+effect:budge` — ±1 до грані · `+effect:repeat` — сутність рахується ще раз.
- `+role:die` — кубик як сутність зі станом (тріснутий, заморожений, Dice Power); `+role:supply` — магазин.
- `+ui:dice-row` · `+ui:column-artifacts` · `+ui:target-defense` — ряд кубиків, артефакти над стовпцями, оборона пілота проти атаки.
- `+window:perk-choice` — вибір перку в слот командира.
- `+feature:constellations` — модифікатори забігу на вибір.
- `+axis:session` = `endless` / `daily` / `match` (забіг).
- `+card:dice-to-column`, `+card:dice-nudge` — див. «Мапа на каталог».

## Джерела
- ⭐ [Steam: Dicevaders](https://store.steampowered.com/app/3917700/Dicevaders/) — Pengonauts / Playstack, 29.09.2026; сітка, де розміщення важить, Chrono, Budge, пари–четвірки, командири, пілоти; категорії (контролер, без таймінгу, Save Anytime); той самий текст — `api/appdetails?appids=3917700`.
- Steam News (`api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3917700`) — реліз: 10 командирів, 60+ юнітів, 120 артефактів, 30+ сузірʼїв, 6 складностей, 13 челенджів, Daily; «build up to the fourth row», «bottom units in its column», «random tile», цілі оборони босів, Tippy.
- [Rogueliker: огляд](https://rogueliker.com/dicevaders-review/) — сила юнітів, артефакт на кожну грань, жертва передніх юнітів, ціль очок росте, розділи.
- [MacMyths: гайд](https://macmyths.com/dicevaders-beginner-tips-build-a-reliable-strategy/) — 6 стовпців, формула атаки, Mult, Budge/тріщина, Chrono, лишок $ → Mini-Dice, пілоти Noel/Roxy/Kaia/Iris (сторонній сайт).
- [PC Gamer](https://www.pcgamer.com/games/roguelike/bored-with-roguelikes-you-might-still-want-to-play-dicevaders-a-game-about-perfecting-dice-rolls/) — заголовок і посилання з пошуку, тіло у фетчі не відкрилось.

## Непевне
- (?) Формула «атака стовпця = Dice Power × сума STR» і «трійка відкриває закритий слот» — лише зі стороннього гайду MacMyths.
- (?) Скільки рядів у сітці від початку, скільки Base Dice за хід і скільки ходів у бою — у джерелах нема.
- (?) Що буває при непробитій обороні (втрата серця чи кінець забігу) — серця згадано лише як ціну проклятих товарів і в тексті артефакта.
- (?) Чи є мапа розділів як окреме вікно — не перевірено; «жертва передніх юнітів, щоб підняти задніх» — лише з огляду Rogueliker.
- (?) Мобільна версія — лише сторінка Pocket Gamer «coming to mobile» з пошуку, не відкривав.
