---
title: Mimic Logic
slug: mimic-logic
aka: [ミミックロジック]
family: hidden-deduction
also: [roguelike, pencil-logic]
klass: cursor
axes:
  field: square
  time: turn
  opponent: ai
  info: hidden
  random: both
  goal: state
year: 2024
platforms: [PC (Steam, Windows)]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2455920/Mimic_Logic/", best: true, note: "опис ядра: скрині кажуть, мімік бреше, відкрий решту; demo"}
  - {kind: other, url: "https://steamcommunity.com/sharedfiles/filedetails/?id=3173999119", note: "фан-гайд «Score system…» з файлів гри: формула рахунку, 7 підземель, структура поверхів, міста, вороги, бій"}
  - {kind: other, url: "https://steamcommunity.com/sharedfiles/filedetails/?id=3196859758", note: "фан-гайд: усі предмети, зброя, броня, реліквії з цінами (v1.003)"}
  - {kind: other, url: "https://steamcommunity.com/sharedfiles/filedetails/?id=3229483306", note: "гайд Confuse: рівно 1 спантеличена скриня, ≤2 міміки, 7 Blue Crystal"}
  - {kind: other, url: "https://steamcommunity.com/sharedfiles/filedetails/?id=3233912202", note: "гайд Numbers: 3×3, числа сусідніх міміків, міміки брешуть"}
  - {kind: other, url: "https://steamah.com/?p=127198", note: "прийоми дедукції: суперечність, звинувачення, самозвинувачення, цикли"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2455920&count=15&maxlength=3000", note: "патчноути: Practice, Optimal Gear, кольорові напрямки, нові вороги"}
  - {kind: itch, url: "https://antoine-foucault.itch.io/mimic-logic-unlimited", note: "фан-гра: лише пазли без роглайку"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Mimic+Logic+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [cell-click, dot-mark, hidden-under-block, satisfy-constraints, neighbor-count-clue, unique-puzzle-generation, dungeon-generation, hp-damage, inventory, inventory-items, round-currency, shop-between-levels, shop-catalog, run-relics, hunger-clock, permadeath, player-death, stairs-levels, sequential-levels, mode-select, difficulty-levels, level-unlock, event-points, time-bonus, score-records, game-screen, shop-window, +knights-and-knaves, +liar-reveal-item, +statement-clues, +color-groups, +liar-variants, +weapon-durability, +town-services, +floor-schedule, +optimal-gear, +practice-mode]
proposes: ["+trigger:open(a)", "+cond:truthful(a)", "+cond:statement_true(s)", "+role:speaker", "+effect:reveal_safe", "+effect:reveal_mimic", "+effect:fight", "+ui:statement-bubble", "+ui:chest-symbols", "+window:town-window", "+feature:practice-mode", "+feature:optimal-gear", "+card:knights-and-knaves", "+card:liar-variants", "+axis:rules=switchable"]
author: opus
date: 2026-11-23
---

# Mimic Logic — роглайк-підземелля зі скринь, що говорять: знайди брехунів-міміків і відкрий решту

## Суть
На кожному поверсі стоять скрині трьох кольорів; кожна каже одне твердження («1 мімік ховається в червоних скринях», «ця скриня — мімік», «2 з цих скринь містять міміка»). Чесні скрині кажуть правду, **мімік бреше**; відкрив міміка — кінець забігу. Це головоломка «лицарі й брехуни» (knights and knaves), згенерована процедурно, обгорнута в роглайк: скарби зі скринь — зброя, броня, їжа, кристали-підказки; поверхи з останньою цифрою 5 або 9 — бойові, крім стоянки перед босом; кожен десятий — місто, крім фінального поверху з босом. Сім підземель міняють саме **правила брехні** (грабіжники, сумнівні, спантеличені, числа).

## Поле і час
- Поверх — невелика кімната зі скринями, розставленими рядами; у Numbers — сітка 3×3, де важать сусіди. Твердження посилаються на колір, на «ці скрині» і на напрямки (опція 1.004 фарбує напрямки «праворуч» і «вгору») (?).
- Покроково: дія = відкрити скриню / поставити мітку / використати предмет; час іде лише для рахунку (−3 очки за секунду).
- Підземелля: 30 поверхів на рівнях LV1–4, 50 — на LV5; вищі LV починають зі складності 11-го, 21-го, 31-го поверху.
- Розклад поверхів: скарбові (закінчення 1, 2, 4, 6, 8), бонусні (3, 7), бойові (5, 9), місто кожен 10-й (крім боса), стоянка на 29/49, бос на 30/50.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Герой (з напарницею-магом Nehsa (?)) | player | HP, Max HP, ATK, DEF, Gut, золото; зброя й броня з міцністю | відкриває скрині, бʼється, купує |
| Чесна скриня | container | колір Red/Blue/Black, твердження | твердження істинне; відкрита → скарб |
| Мімік | enemy (container) | колір | твердження хибне; відкрита → кінець забігу (або Charm рятує раз) |
| Правдивий мімік | enemy | — | у частині підземель: мімік, що каже правду (у Confuse їх нема) |
| Грабіжник (Robbers) | neutral | 1 на поверх | займає скриню; каже правду, може звинуватити свою групу |
| Сумнівна скриня (Doubt) | container | колір | якщо в кольорі ≥1 мімік, усі не-міміки цього кольору брешуть; міміки можуть назвати себе міміками |
| Спантеличена скриня (Confuse) | container | рівно 1 на пазл | не мімік, але бреше; брехунів = міміків + 1 |
| Числова скриня (Numbers) | container | число | показує кількість сусідніх міміків (центр — без числа); міміки брешуть |
| Спляча скриня | container | 50 % спецпідказок з 11-го поверху | підказку ховає «Zzz…»; Wakeup Bell відкриває її |
| «Я не мімік» / отруйний газ | custom | 25 % / 25 % спецпідказок | особливі скрині (?) |
| Orc / 2 Birds / 3 Rodents | enemy | HP (Bird 66 %, Rodent 50 % від Orc), шкода | бій на поверхах 5 і 9 |
| Бос | boss | HP (Expert LV5 — 344) | 30-й/50-й поверх |
| Merchant / Arms Dealer / Masseuse | neutral | ціни | крамниці на бонусних поверхах і в місті |
| Міські служби | neutral | — | Restaurant (HP/Gut), Lottery (200 G), Mechanic (міцність), Doctor (50/50 ±30 HP), Rock Collector |
| Blue Crystal / Red Crystal | pickup | 130 / 320 G | показує одну безпечну / одного міміка |
| Charm · Answer Stone | pickup | 800 / 900 G | рятує від міміка раз · відкриває всі доступні скрині поверху |
| Зброя (40 видів) · броня (10) | pickup | ATK +1…+21 / DEF +1…+15; частина з міцністю | екіпірування |
| Їжа й ліки | pickup | +HP / +Gut | Cure S…Z, Cookie…BBQ Meat, Weird Med (50 % погано) |
| Метальні й сувої | pickup | 5–20 шкоди одному / 5–15 усім | використовуються в бою |
| Реліквії | pickup | стакаються | +магія Nehsa, +шанс рідкісних скарбів, +золото, лікування від відкриття скринь |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(open, chest)` → ЯКЩО `state(chest, safe)` → ТО `reveal(chest)`, `give(player, treasure)`, `counter(treasures, +1)`.
- КОЛИ `input(open, chest)` → ЯКЩО `state(chest, mimic)` → ЯКЩО `has(player, charm)` → ТО `take(player, charm)`; інакше `lose` (кінець забігу).
- Стандарт: `custom: «твердження чесної скрині істинне, міміка — хибне»`; кількість у твердженні — **рівно** N («2 з цих скринь містять міміка» = рівно два).
- Random: кількість міміків на поверсі задано діапазоном, а не числом.
- Robbers: `custom: «на поверсі один грабіжник; грабіжник каже правду»`.
- Doubt: КОЛИ `custom: «у кольорі ≥1 мімік»` → ТО `custom: «усі не-міміки цього кольору брешуть»`.
- Confuse: `custom: «рівно одна спантеличена скриня — безпечна, але бреше; міміків ≤ 2; правдивих міміків нема»`.
- Numbers: `adjacent_count(chest, mimic, ==, n)` для чесних скринь; мімік показує хибне число; згодом частину чисел заміняють текстові твердження.
- КОЛИ `input(use, blue_crystal)` → ТО `reveal(custom: «одна безпечна скриня»)`; `red_crystal` → `reveal(custom: «один мімік»)`; `answer_stone` → `custom: «відкрити всі доступні скрині поверху»`.
- КОЛИ `input(mark, chest)` → ТО `mark(chest, o|x)`; «Remove Symbols» стирає мітки, крім відкритих.
- КОЛИ `level_start` → ЯКЩО `custom: «номер закінчується на 5 або 9 і це не передостанній поверх»` → ТО `spawn(custom: «1 Orc | 2 Birds | 3 Rodents»)`, `custom: «бій»`; шкода гравцю = шкода ворога − DEF.
- КОЛИ `level_start` на поверсі 3/7 → ТО `prob(0.2)`: Arms Dealer або Masseuse, далі `prob(0.33)`: Merchant; інакше 2–3 монстри, що лишають ATK Candy.
- КОЛИ `reach(player, floor_10n)` → ЯКЩО `custom: «це не останній поверх»` → ТО `window(town-window)`.
- КОЛИ `hp_zero(player)` → ТО `lose`.
- КОЛИ `destroyed(boss)` → ТО `win`, `window(end-screen)`.
- Рахунок: `2000 − 3×секунди + 60×поверх + 80×скарб` (+ бонус Robbers, +80 за «зайвого» міміка в Random, −10 % вартості апгрейдів); після «Save and Quit» і завантаження часовий доданок `2000 − 3×секунди` замінюється на `−100×поверх`.
- Перемога: пройти бос-поверх. · Поразка: відкрити міміка без Charm або HP = 0. · Рахунок: формула вище.

## Керування і ввід
- Клік / контролер: відкрити скриню, поставити мітку o/x, правий клік — лічильник (?); кнопка «Remove Symbols».
- Екіпірування й крамниця — окремий екран (мишею з 1.006), кнопка «Optimal Gear» підбирає зброю під ворога.
- F12 — скріншот; повна підтримка контролера.

## Вікна, меню, HUD
- `main-menu` → `mode-select` (сім підземель) → вибір рівня складності LV1–5 (`difficulty-select`); Practice (з 1.003).
- `game-screen`: кімната зі скринями, `statement-bubble` над кожною (текст твердження), мітки o/x, HUD — HP, Gut, золото (≥200 — жовтим), поверх, `inventory-bar` предметів, кількість міміків/діапазон (`remaining-counter`).
- `shop-window` (Merchant: вкладки Items / Relics / Weapon / Armor), `inventory-window` екіпірування з «Optimal Gear».
- `town-window` (custom): Restaurant, Lottery, Mechanic, Doctor, Rock Collector; підказки городян.
- `dialogue-window` (NPC, інструкції режимів) (?), `end-screen` з рахунком і часом проходження, `achievements-window` (Steam) (?).
- Налаштування: кольорові напрямки «праворуч/вгору», мови EN/JA/zh-CN.
- Переходи: mode-select → поверх → (усе відкрито) наступний поверх → … місто → … бос → end-screen; мімік → end-screen.

## Фічі поза полем
- Процедурні пазли (`seed` не показується (?)) → безкінечна реіграбельність; сім підземель як `custom-rules`; розблокування Numbers і Confuse після Standard, Expert, Random.
- `meta-progression`: adventure points за проходження (40 за 50-й поверх) (?) — на що витрачаються, не бачив.
- `practice` режим; `stats` часу проходження; Steam Cloud; demo.
- Фан-гра «Mimic Logic Unlimited» — ті самі пазли без роглайку.

## Варіації й родичі
- Класика логіки: «лицарі й брехуни» Смалліана; цифрові родичі — [clues-by-sam](clues-by-sam.md) (текстові підказки на сітці підозрюваних), [dupery](dupery.md) (кому вірити), [minesweeper](minesweeper.md) (Numbers-режим — сапер 3×3 з брехливими числами).
- Сиквел від тих самих авторів — Lethal Dungeon (анонс на 20.02.2026) (?).
- Осі варіацій «хто бреше»:
  - лише міміки (Standard);
  - міміки + один правдивий-сторонній (Robbers);
  - брехня заразна за кольором (Doubt);
  - один безпечний брехун (Confuse);
  - числа замість слів (Numbers);
  - невідома кількість міміків (Random).

## Цікавинки для курсу
- Перевірка твердження як предиката над розкладом «хто мімік» і перебір усіх розкладів (2ⁿ) — 🥉.
- Генератор пазлів з **єдиним** розвʼязком під обрані правила брехні — 🥇.
- Перемикач правил брехні (Standard / Doubt / Confuse) поверх одного рушія тверджень — 🥈.
- Numbers-режим: сапер, де частина чисел бреше, — 🥉.
- Кристали-підказки як «платний оракул» з бюджетом — ☘️.
- Розклад поверхів за останньою цифрою (скарби / бонус / бій / місто / бос) — ☘️.
- Формула рахунку з часом, поверхами, скарбами — ☘️.

## Мапа на каталог
- Є: `cell-click`, `dot-mark` (мітки o/x) · `hidden-under-block` (що в скрині — невідомо) · `satisfy-constraints` · `neighbor-count-clue` (Numbers) · `unique-puzzle-generation`, `dungeon-generation` · `hp-damage` · `inventory`, `inventory-items` · `round-currency`, `shop-between-levels`, `shop-catalog` · `run-relics` · `hunger-clock` (Gut) · `permadeath`, `player-death` · `stairs-levels`, `sequential-levels` · `mode-select`, `difficulty-levels`, `level-unlock` · `event-points`, `time-bonus`, `score-records` · `game-screen`, `shop-window`.
- **Нема** → пропозиції карток:
  - `+knights-and-knaves` «Твердження правдивих і брехунів» · game-logic/constraints · 🥉 · слоти {statement_types}.
  - `+statement-clues` «Підказка-твердження про групу/колір/кількість» · entities/legality · 🌳.
  - `+color-groups` «Групи за кольором як область тверджень» · entities/state · ☘️.
  - `+liar-variants` «Правила брехні як режим» · game-logic/constraints · 🥈 · слот {mode: standard|robbers|doubt|confuse|numbers|random}.
  - `+liar-reveal-item` «Предмет-оракул: показати безпечну/небезпечну клітину» · entities/interact · ☘️.
  - `+weapon-durability` «Міцність спорядження» · entities/state · ☘️; `+optimal-gear` «Автопідбір спорядження під ворога» · interface · 🌳.
  - `+town-services` «Місто з послугами між поверхами» · levels · 🌳; `+floor-schedule` «Тип поверху за номером» · levels · ☘️; `+practice-mode`.

## Пропозиції до словників
- `+trigger:open(a)` — гравець відкрив контейнер (не `contact`: аватара на полі нема).
- `+cond:truthful(a)` — сутність каже правду за правилами режиму; `+cond:statement_true(s)` — твердження істинне на розкладі.
- `+role:speaker` — сутність, що лише видає твердження-підказку.
- `+effect:reveal_safe` / `+effect:reveal_mimic` — оракул відкриває тип однієї клітини; `+effect:fight` — авто-бій (з Magic Tower).
- `+ui:statement-bubble` — текст твердження над клітиною; `+ui:chest-symbols` — мітки o/x з кнопкою «прибрати».
- `+window:town-window` — екран міста з NPC-послугами.
- `+feature:practice-mode`, `+feature:optimal-gear`.
- `+card:knights-and-knaves`, `+card:liar-variants`.
- `+axis:rules=switchable` — режим міняє семантику брехні.

## Джерела
- ⭐ [Steam: Mimic Logic](https://store.steampowered.com/app/2455920/Mimic_Logic/) — ядро правил, роглайк-обгортка, Nihohe Soft, 22.02.2024, мови.
- [Score system and other random stuff](https://steamcommunity.com/sharedfiles/filedetails/?id=3173999119) — з файлів гри: формула рахунку, 7 підземель зі скарбами за LV, розклад поверхів, міста, стоянка, вороги й HP, формула шкоди, ранги ATK/DEF.
- [A list of all items](https://steamcommunity.com/sharedfiles/filedetails/?id=3196859758) — предмети, реліквії, 40 видів зброї, броня з цінами (v1.003; гайд позначено як прихований).
- [A Guide to Confuse Mode](https://steamcommunity.com/sharedfiles/filedetails/?id=3229483306) — правила Confuse; [Numbers Dungeon Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3233912202) — правила Numbers.
- [Обговорення Steam](https://steamcommunity.com/app/2455920/discussions/0/4406290986179883075) — Robbers, Doubt, правдиві міміки; [ще одне](https://steamcommunity.com/app/2455920/discussions/0/4339860355402189413) — «рівно N», порівняння «більше/менше міміків».
- [steamah: прийоми](https://steamah.com/?p=127198) — суперечність, звинувачення, самозвинувачення, цикли звинувачень, 50/50.
- [Steam News](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2455920&count=15&maxlength=3000) — патчі 1.003–1.010.

## Непевне
- (?) Як саме йде бій (покроковий обмін чи автоматичний підрахунок) і роль мага Nehsa (шанс магічної атаки) — бачив лише назви реліквій і формулу шкоди.
- (?) Чи треба відкрити **всі** безпечні скрині, щоб спуститися, чи можна йти далі раніше.
- (?) Як витрачається Gut (голод) між поверхами; що дають adventure points.
- (?) Таймери скринь: в обговоренні згадано, що грабіжники й правдиві міміки «вбивають», коли їхній таймер спливає, — механіку не підтвердив.
- (?) Спецпідказки «Я не мімік» і «отруйний газ»: точні умови їхньої дії в конкретних режимах.
- (?) Розташування скринь (ряди за кольором чи сітка) поза Numbers і що означають напрямки «праворуч/вгору» в твердженнях.
