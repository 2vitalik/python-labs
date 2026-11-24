---
title: Sushi For Robots
slug: sushi-for-robots
aka: [Sushi for Robots]
family: program-robots
also: [build-sim, thinky]
klass: cursor
axes:
  field: square
  time: programmed
  opponent: none
  info: full
  random: none
  goal: state
year: 2023
platforms: [PC (Windows, Linux), Steam Deck, Switch]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2160240/Sushi_For_Robots/", best: true, note: "Ludipe & Friends, 03.08.2023; опис: наліпки змінюють поведінку страв, вчасно нагодувати роботів, reset; знімки: конвеєр по клітинах ресторану, страви, роботи-клієнти, календар рівнів «Spring»"}
  - {kind: itch, url: "https://ludipe.itch.io/sushi-for-robots", note: "сторінка гри: миша й тач, ~кілька хвилин на рівень, devlog патчів"}
  - {kind: play, url: "https://ludipe.itch.io/sushi-for-robots-prototype", note: "прототип з Ludum Dare 47, грається в браузері (HTML5)"}
  - {kind: official, url: "https://ec.nintendo.com/AU/en/titles/70010000107514", note: "eShop Switch (Mameshiba Games): наліпки на конвеєр міняють страву (tuna roll → salmon nigiri), Play — запуск, reset"}
  - {kind: other, url: "https://www.pcgamer.com/you-get-two-guesses-as-to-what-puzzle-game-sushi-for-robots-is-about", note: "PC Gamer, превʼю 2022"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Sushi+for+Robots+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [row-conveyor, cell-transform, cursor-place, drag-drop-piece, move-limit, restart-level, sequential-levels, level-select, game-screen, +instruction-on-track-cells, +redirect-sticker, +dish-collision-destroy, +client-demand, +creative-mode-no-limit, +narrative-scenes, +contextual-hints]
proposes: ["+effect:place", "+effect:redirect(dir)", "+cond:order_matches", "+role:client", "+window:season-calendar", "+feature:creative-mode", "+feature:contextual-hints"]
author: opus
date: 2026-11-23
---

# Sushi For Robots — наклей наліпки на конвеєр, натисни Play і дивись, чи кожен робот вчасно отримає свою страву

## Суть
Короткий пазл «розстав і запусти»: у ресторані для роботів страви їдуть конвеєром, прокладеним клітинами підлоги, а клієнти-роботи сидять поруч і чекають конкретну страву. Гравець перетягує на клітини **наліпки**, що змінюють страву, яка через них проїжджає: перетворюють одну страву на іншу (tuna roll → salmon nigiri), спрямовують її в інший бік («міст»). Далі Play — і програма-конвеєр виконується за кроками; страви, що зіткнулися, зникають; не встиг за ліміт ходів — роботи сердяться. Між рівнями — сцени розмов трьох друзів-роботів.

## Поле і час
- Ресторан — квадратна сітка плиток підлоги; конвеєр (бірюзовий жолоб) займає ланцюжок клітин і може бути замкненою петлею; навколо — роботи, столи, табурети, горщики, рослини.
- Шари: підлога · конвеєр · страви на конвеєрі · наліпки на клітинах · роботи й меблі.
- Час `programmed`: гравець розставляє наліпки, потім запускає; страви рухаються по ходах, ліміт ходів рівня (у creative mode — без ліміту).
- Рівні згруповано в сезони-календарі (Spring, Winter …), сітка 5×4 = 20 клітинок на сезон, серед них — сюжетні сцени.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Конвеєр | terrain | напрям | везе страву на клітину вперед щокроку (?) |
| Страва (роли, нігірі, онігірі …) | object | тип | їде конвеєром; змінюється наліпками; зіткнулась з іншою — знищена |
| Робот-клієнт | neutral | замовлення (тип страви), терпіння | їсть свою страву, коли та під'їхала поруч (?); не дочекався — сердиться |
| Наліпка-перетворення | switch | з якої → на яку | страва на клітині стає іншою |
| Наліпка-міст | switch | напрям | страва змінює напрям руху, може йти кількома мостами підряд |
| Інші наліпки | switch | — | (?) — назв не знайшов |
| Стіл, табурет, горщик, рослина | static | — | не дають ставити (наліпку можна покласти на стіл — хибна підказка в 1.02) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag sticker → cell)` → ЯКЩО `custom: «клітина конвеєра вільна від наліпки»` → ТО `place(player, sticker)`; ЯКЩО `adjacent(cell, client)` → ТО `message(hint: client is too close to the sticker)` (?).
- КОЛИ `input(play)` → ТО щокроку `move(dish, conveyor_dir)`, `counter(turns, +1)`.
- КОЛИ `enter(dish, transform_sticker)` → ТО `transform(dish, sticker_target)`.
- КОЛИ `enter(dish, bridge_sticker)` → ТО `custom: «страва змінює напрям / переходить на інший відрізок»` (`+effect:redirect`).
- КОЛИ `contact(dish, dish)` → ТО `disappear_both`, `message(hint)` (з 1.03).
- КОЛИ `adjacent(dish, client)` → ЯКЩО `same(dish, order, type)` → ТО `disappear_a`, `custom: «клієнт нагодований»` (?).
- КОЛИ `custom: «усі клієнти нагодовані»` → ТО `win`, `next_level`.
- КОЛИ `counter(turns, ==, limit)` → ЯКЩО `not custom: «усі нагодовані»` → ТО `lose` — роботи сердяться (анімація).
- КОЛИ `input(reset)` → ТО `restart`; окрема кнопка скидає розстановку наліпок.
- Перемога: кожен клієнт отримав свою страву за ліміт ходів · Поразка: ліміт вичерпано · Рахунок: нема; деякі рівні можна пройти меншою кількістю наліпок.

## Керування і ввід
- Лише миша або тач: перетягнути наліпку з запасу на клітину; кнопки Play, Reset, скидання наліпок.
- Без таймерів реакції: розстановка — пауза, симуляція — після Play.

## Вікна, меню, HUD
- `level-select` у вигляді календаря сезону: клітинки 1–20, іконки «рол» (пазл) і «бульбашка з зіркою» (сцена), пройдені — насичені, майбутні — блідо; стрілка на наступний сезон.
- `game-screen`: ресторан згори, конвеєр, роботи, запас наліпок; кнопки Play / Reset.
- `dialogue-window`: портрет робота й репліка в рамці — сцени між рівнями.
- `settings-window`: creative mode (без ліміту ходів), налаштування запамʼятовуються з 1.03.

## Фічі поза полем
- Близько 60 рівнів + сюжетні сцени; 2–6 годин; гра завершена, DLC не буде.
- `creative-mode` — без ліміту ходів (експерименти або легше).
- Контекстні підказки: зіткнення страв, наліпка біля клієнта.
- Steam Deck Verified; англійська й іспанська; досягнення.

## Варіації й родичі
- [manufactoria](manufactoria.md) — клітини-інструкції на шляху конвеєра; тут інструкція міняє страву, а не читає стрічку.
- [cargo-bot](cargo-bot.md), [lightbot](lightbot.md) — «розстав і запусти» в одну дію.
- [automachef](../build-sim/automachef.md) — автоматизація кухні, але з машинами й рецептами.
- Осі варіацій: **де живе програма** (список команд / клітини на шляху обʼєкта); **що робить клітина** (змінює тип / напрям / читає); **ліміт** (ходів / наліпок / нема — creative).

## Цікавинки для курсу
- Наліпки-інструкції на клітинах конвеєра: обʼєкт виконує програму, проїжджаючи її — 🌳.
- Зіткнення страв на перетині шляхів: перевірка «двоє в одній клітині або помінялись місцями» — 🌳.
- Перетворення типу на клітині + вимога клієнта = мінімальна задача доставки — ☘️.
- Ліміт ходів і creative mode як перемикач складності — ☘️.
- Календар рівнів, де пазли перемежовані сценами — ☘️.

## Мапа на каталог
- Є: `row-conveyor` ↔ конвеєр; `cell-transform` ↔ наліпка-перетворення; `cursor-place` + `drag-drop-piece` ↔ розстановка наліпок; `move-limit` ↔ ліміт ходів; `restart-level` ↔ Reset; `sequential-levels` + `level-select` ↔ календар сезонів; `game-screen`.
- **Нема** → пропозиції карток:
  - `+redirect-sticker` «Клітина міняє напрям обʼєкта» · entities/move · 🌳.
  - `+dish-collision-destroy` «Зіткнення двох вантажів — обидва зникають» · entities/interact · ☘️.
  - `+client-demand` «Клієнт чекає предмет свого типу» · game-logic/win · 🌳.
  - `+creative-mode-no-limit` «Режим без ліміту» · game-logic/difficulty · ☘️; `+contextual-hints` «Підказка на типову помилку» · interface/hud · ☘️.
  - Повтори: `+instruction-on-track-cells` (SpaceChem), `+narrative-scenes`.

## Пропозиції до словників
- `+effect:place` — поставити наліпку з запасу (є в 🔥, у ✅ ще нема); `+effect:redirect(dir)` — змінити напрям обʼєкта на клітині.
- `+cond:order_matches` — предмет збігається з замовленням клієнта.
- `+role:client` — сутність, що чекає предмет і має терпіння (зараз `neutral`).
- `+window:season-calendar` — вибір рівня календарем сезону.
- `+feature:creative-mode` · `+feature:contextual-hints`.

## Джерела
- ⭐ [Steam: Sushi For Robots](https://store.steampowered.com/app/2160240/Sushi_For_Robots/) — опис (stickers change the behavior of dishes, get food in time, reset), теги (Automation, Time Management), знімки ресторану й календаря.
- Steam News (ISteamNews API, appid 2160240): демо 2023 (creative mode без ліміту ходів, скидання наліпок), патчі 1.01–1.03 (анімація сердитих роботів після провалу, підказка «наліпка біля клієнта», Winter 8 / 13, зіткнення страв, «bridge stickers» кілька підряд, гра завершена).
- [Nintendo eShop](https://ec.nintendo.com/AU/en/titles/70010000107514) — наліпки на конвеєр (tuna roll → salmon nigiri), Play / reset.
- [itch: Sushi For Robots](https://ludipe.itch.io/sushi-for-robots) · [тема «Questions about the game»](https://itch.io/t/3046171/questions-about-the-game) — ~60 рівнів, 2–6 годин, одне задумане рішення з відкритими альтернативами.
- [Прототип LD47](https://ludipe.itch.io/sushi-for-robots-prototype) — браузерна версія з джему.

## Непевне
- (?) Повний набір наліпок і точна дія «моста» — назва лише з патчу.
- (?) Коли саме робот «зʼїдає» страву (сусідня клітина? проїзд повз?) і чи терпіння — окремий таймер на кожного.
- (?) Чи страва рухається на клітину за хід; що означають бурі точки на конвеєрі.
- (?) Чи наліпку взагалі не можна ставити біля клієнта, чи лише виходить підказка.
- (?) Кількість сезонів (на знімку Spring — 20 клітинок; ~60 рівнів разом зі сценами?); Xbox-версія — лише сніпет Metacritic.
