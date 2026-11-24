---
title: Logica Emotica
slug: logica-emotica
aka: []
family: thinky
also: [push-slide]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2022
platforms: [iOS, Android, PC, web]
links:
  - {kind: play, url: "https://www.crazygames.com/game/logica-emotica", best: true, note: "браузерна версія (перші 25 рівнів), керування; на сторінці — 20-секундне відео рівнів 1–4"}
  - {kind: steam, url: "https://store.steampowered.com/app/1979700/Logica_Emotica/", note: "50 рівнів, керування, досягнення 10/25/50, ~30 мов"}
  - {kind: itch, url: "https://bartbonte.itch.io/logica-emotica", note: "опис: «кожен рівень — своя логіка», стрілки/WSAD, Z — undo, R — рестарт"}
  - {kind: official, url: "https://www.bontegames.com/2022/06/a-new-bontegame-logica-emotica-news.html?m=1", note: "анонс Bart Bonte: мету рівня підказують емодзі; лінки на App Store, Google Play, Steam; коментарі гравців"}
  - {kind: official, url: "https://bontegames.com/2022/06/logica-emotica-browser-version-browser.html", note: "браузерна версія — лише перші 25 рівнів"}
  - {kind: other, url: "https://apps.apple.com/gb/app/logica-emotica/id1615739474", note: "App Store: лампочка-підказка, преміум прибирає рекламу; відгуки — підказка показує весь розвʼязок відео"}
  - {kind: other, url: "https://play.google.com/store/apps/details?id=air.com.bartbonte.logicaemotica", note: "Google Play"}
  - {kind: other, url: "https://www.pocketgamer.com/logica-emotica/review", note: "огляд: без інструкцій і тексту, undo/reset, підказка за рекламу, портретний екран, вимкнення музики"}
  - {kind: other, url: "https://videos.crazygames.com/logica-emotica/1/logica-emotica-landscape-1280x720_30fps.mp4", note: "відео-превʼю CrazyGames: рівні 1–4 з HUD"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Logica+Emotica+Bart+Bonte", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, swipe-gestures, impassable-cells, push-object, all-on-targets, reach-exit, visited-trail, undo-redo, restart-level, sequential-levels, level-select, particles, background-music, music-toggle, game-screen, +per-level-ruleset, +sync-avatars, +emoji-goal-hint, +mood-swap-on-goal, +hint-solution-video, +rewarded-ad, +no-text-tutorial]
proposes: ["+effect:leave_trail", "+feature:rewarded-ad", "+axis:rules", "+card:per-level-ruleset", "+card:sync-avatars", "+card:emoji-goal-hint"]
author: opus
date: 2026-11-23
---

# Logica Emotica — 50 крихітних сокобан-рівнів з емодзі, у кожного своє правило, і мету треба вгадати з самих емодзі

## Суть
Пазл Bart Bonte: кожен рівень — маленьке поле з емодзі, де гравець рухає героя стрілками. Правила **не пояснюються жодним словом**: «за емодзі здогадайся, що треба зробити» — дійти до крана, нагодувати мавп бананами, засунути піцу на тарілку, лишити слід. Опис гри зводить усе до трьох дій: рухати, ставити речі на місце, заповнювати області. Ядро — «кожен рівень має власну логіку»: гравець спершу відкриває правило, потім розвʼязує сокобан-подібну задачу.

## Поле і час
- Квадратна сітка з емодзі; стіни — тематичні емодзі навколо коридорів (кактуси, листя, стільці), або поле без стін з крапками-клітинами (рівень 4).
- Кожен рівень — свій фон і своя тема; номер рівня згори.
- Хід = один крок за натисканням; без вводу нічого не відбувається (`time: turn`).
- Мобільна версія — портретний екран, ПК/браузер — альбомний.
- Розміри полів (?) — на відео приблизно 10–14 клітин завширшки.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Герой-емодзі (😓 / 🧑‍🍳 / 😀) | player | настрій-емодзі | крок у 4 напрямки; штовхає предмети; міняє вираз, коли досягнув мети |
| Мавпи 🙈 ×2 (рівень 2) | player | — | обидві рухаються від одного натискання (?) |
| Стіна (🌵, листя, 🪑) | static | — | непрохідна, задає коридори |
| Кран 🚰 (рівень 1) | static | — | мета: герой дійшов — кран зникає, 😓 → 😀 |
| Камінь 🪨 (рівень 1) | object | — | перешкода; чи штовхається — (?) |
| Банан 🍌 (рівень 2) | pickup | — | мавпа, що стала на нього, зʼїдає його й міняє вираз |
| Піца 🍕 (рівень 3) | object | — | штовхається, якщо за нею вільно |
| Тарілка 🍽️ (рівень 3) | zone | — | ціль: піца на тарілці → 💯 |
| Жовтий кружок 🟡 (рівень 4) | mark | — | слід, що лишається в кожній клітині, яку покинув герой |
| Рука 👉 (рівень 4) | object | — | герой штовхає її |
| Сіра рука (рівень 4) | zone | — | ймовірно, ціль для 👉 (?) |
| Святкові емодзі (🌸 / ✨ / 🎆) | — | — | розсипаються полем, коли рівень пройдено |

## Правила (КОЛИ → ЯКЩО → ТО)
Загальні (видно на всіх рівнях відео й з опису):
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `input(dir)` → ЯКЩО `cell(next_cell, wall)` → ТО `block`.
- КОЛИ `contact(player, object)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(undo)` → ТО `undo(1)`; КОЛИ `input(restart)` → ТО `restart`.
- КОЛИ `custom: «виконано мету рівня»` → ТО `spawn_at(celebration_emoji, random_cells)`, `win`, `next_level`.

Рівень 1 (пустеля):
- КОЛИ `contact(😓, 🚰)` → ТО `disappear(🚰)`, `transform(😓, 😀)`, `win`.

Рівень 2 (джунглі, дві мавпи):
- КОЛИ `input(dir)` → ТО `move(each 🙈, dir)` — кожна, якщо перед нею вільно (`+sync-avatars`) (?).
- КОЛИ `contact(🙈, 🍌)` → ТО `disappear(🍌)`, `transform(🙈, 🙉)` (?).
- КОЛИ `all_gone(🍌)` → ТО `win`.

Рівень 3 (їдальня):
- КОЛИ `enter(🍕, 🍽️)` → ТО `transform(🍕, 💯)`, `win`.

Рівень 4 (синє поле без стін):
- КОЛИ `leave(😀, cell)` → ТО `custom: «у клітині лишається 🟡»` (слід).
- КОЛИ `contact(😀, 👉)` → ЯКЩО `free(cell_behind)` → ТО `push`.
- Мета — `custom: «👉 на місце сірої руки»` (?); чи блокує слід рух — (?).

Інші рівні (з опису, без перевірки):
- «ставити речі на місце» → `all_on(object, target)`; «заповнювати області» → `custom: «слід покриває всю область»` (?).
- Перемога: своя на кожен рівень, підказана емодзі · Поразка: нема, глухий кут лікується undo/рестартом · Рахунок: нема.

## Керування і ввід
- ПК: стрілки або WASD — крок; Z — undo; R — рестарт рівня.
- Мобільна: свайп — крок; кнопки undo, рестарт, підказка на екрані.
- У рівні 1 на полі показано іконку клавіш-стрілок — єдине «навчання».

## Вікна, меню, HUD
- `game-screen`: поле; HUD — `level-number` (згори по центру), кнопка ◀ назад (згори ліворуч), 💡 `hint-button` (згори праворуч), ⟲ `restart-button` (знизу ліворуч), ⏪ `undo-button` (знизу праворуч).
- `hints-window` — відео повного розвʼязку рівня; на мобільній — після перегляду реклами.
- `level-select` (?) — куди веде ◀; список рівнів не бачив.
- `settings-window` — щонайменше вимкнення музики.
- `shop-window` (мобільна) — разова покупка «преміум» прибирає рекламу.
- Переходи: рівень → (мету виконано) святкові емодзі → наступний рівень; 💡 → відео розвʼязку → назад до рівня.

## Фічі поза полем
- `levels-sequential`: 50 рівнів зі зростанням складності (браузерна версія — перші 25).
- `undo`, `restart-level`, `show-solution` (відео всього розвʼязку, не наступного кроку — відгуки просять покрокову підказку).
- `+rewarded-ad`: на мобільній підказка за рекламу; IAP «преміум» прибирає рекламу.
- `achievements` у Steam: пройти 10 / 25 / 50 рівнів.
- `music-toggle`, `localization` (~30 мов у Steam, хоча тексту в грі майже нема).
- `touch-controls` (свайп) і `mouse-and-keyboard`.

## Варіації й родичі
- Сокобан і [Tactic Toe](../push-slide/tactic-toe.md) — окреме правило на кожен рівень (`+per-level-ruleset`).
- [Baba Is You](baba-is-you.md) — теж «відкрий правило», але правила написані словами на полі; тут їх треба вгадати з образів.
- Інші гри Bart Bonte в корпусі: [Sugar, Sugar](../dig-gravity/sugar-sugar.md).
- Змійка/Tron — слід за героєм (рівень 4).
- **Осі варіацій:** як подано правило — текстом / словами на полі (Baba) / лише образами-емодзі (тут); правило — одне на гру / нове на рівень; мета — дійти / нагодувати всіх / поставити на ціль / заповнити область слідом; аватарів — один / кілька одним вводом.

## Цікавинки для курсу
- Рушій «рівень = набір хуків» (`before_move`, `after_move`, `win_check`) — 50 різних логік на одному коді — 🥈.
- Кілька аватарів одним вводом: порядок обробки, коли мавпи стоять одна за одною — 🌳.
- Слід, що лишається за героєм, + перевірка «вся область заповнена» — 🌳.
- Зміна емодзі-настрою (😓 → 😀) як індикатор виконаної підцілі — ☘️.
- Святкові емодзі-частинки на випадкових клітинах при перемозі — ☘️.
- Підказка = запис ходів розвʼязку й відтворення анімацією — 🥉.
- Undo стеком станів + рестарт — 🌳.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` + `swipe-gestures` ↔ стрілки/WASD/свайп; `impassable-cells` ↔ кактуси, листя, стільці; `push-object` ↔ піца, рука; `all-on-targets` ↔ піца на тарілці; `reach-exit` ↔ герой до крана; `visited-trail` ↔ 🟡; `undo-redo` + `restart-level` ↔ Z/R; `sequential-levels` + `level-select` ↔ 50 рівнів; `particles` ↔ святкові емодзі; `background-music` + `music-toggle`; `game-screen`.
- **Нема** → пропозиції карток:
  - `+per-level-ruleset` «Окреме правило для кожного рівня» · game-logic · 🥈 (уже пропонована, Tactic Toe).
  - `+sync-avatars` «Один ввід рухає кілька аватарів» · entities/move · 🌳 (уже пропонована).
  - `+emoji-goal-hint` «Мета рівня читається з образів, без тексту» · support/docs · 🥉.
  - `+mood-swap-on-goal` «Аватар міняє вигляд, коли досягнув підцілі» · entities/state · ☘️.
  - `+hint-solution-video` «Підказка — повний розвʼязок анімацією» · levels/solvability · 🥉.
  - `+rewarded-ad` (уже пропонована) — підказка за рекламу.
  - `+no-text-tutorial` «Навчання без жодного слова» · support/docs · ☘️.

## Пропозиції до словників
- `+effect:leave_trail` — клітина, яку покинув герой, отримує мітку-слід (рівень 4; уже пропонована в корпусі).
- `+feature:rewarded-ad` — підказка чи бонус за перегляд реклами.
- `+axis:rules` — значення `per-level`: правило своє на кожен рівень і не пояснюється.
- `+card:per-level-ruleset`, `+card:sync-avatars`, `+card:emoji-goal-hint` — див. «Мапа на каталог».

## Джерела
- ⭐ [CrazyGames: Logica Emotica](https://www.crazygames.com/game/logica-emotica) — браузерна версія, керування (стрілки/WSAD, Z, R, свайп), 25 рівнів; [відео-превʼю](https://videos.crazygames.com/logica-emotica/1/logica-emotica-landscape-1280x720_30fps.mp4) — рівні 1–4 і HUD (переглянуто покадрово).
- [Steam](https://store.steampowered.com/app/1979700/Logica_Emotica/) — 50 рівнів, керування, досягнення, дата 7.06.2022.
- [itch.io](https://bartbonte.itch.io/logica-emotica) — опис «кожен рівень має свою логіку», «рухати речі на місце, заповнювати області».
- [Блог Bart Bonte: анонс](https://www.bontegames.com/2022/06/a-new-bontegame-logica-emotica-news.html?m=1) і [браузерна версія](https://bontegames.com/2022/06/logica-emotica-browser-version-browser.html) — мета з емодзі, платформи, 25 проти 50 рівнів, коментарі («класичний сокобан з емодзі», «різноманіття механік»).
- [App Store](https://apps.apple.com/gb/app/logica-emotica/id1615739474) — лампочка-підказка, преміум без реклами, v1.0 від 26.04.2022; відгуки — підказка-відео показує весь розвʼязок.
- [PocketGamer](https://www.pocketgamer.com/logica-emotica/review) — без інструкцій, undo/reset, підказка за рекламу, портретний екран, музика в налаштуваннях.
- YouTube: [пошук «Logica Emotica Bart Bonte»](https://www.youtube.com/results?search_query=Logica+Emotica+Bart+Bonte).

## Непевне
- (?) Правила рівнів 5–50 не бачив: опис каже лише «рухати речі на місце, заповнювати області»; пошукове резюме згадує «штовхати, але не тягнути», «зібрати всі предмети» і рівні, де герой лишає непрохідний слід, як змійка — у відкритих джерелах не підтвердив.
- (?) Рівень 2: що обидві мавпи рухаються одним натисканням — з покадрового перегляду превʼю (позиції змінюються разом); правило блокування однієї з них не перевірено.
- (?) Рівень 4: роль сірої руки (ціль для 👉?) і чи слід 🟡 непрохідний — відео обривається до кінця рівня.
- (?) Камінь 🪨 у рівні 1 — штовхається чи лише стіна.
- (?) Чи є окремий екран вибору рівнів і збереження прогресу; куди веде кнопка ◀.
- (?) Рік: iOS 1.0 — 26.04.2022 (App Store), офіційний анонс і Steam — 7.06.2022.
