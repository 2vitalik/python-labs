---
title: Pygmalion
slug: pygmalion
aka: [피그말리온, Pigmalion]
family: push-slide
also: [falling-match]
klass: cursor
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2023
platforms: [PC]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2234960/Pygmalion/", best: true, note: "опис правил («colliding the blocks», ліміт рухів, синтез і розділення кольорів), 480 пазлів, 120 епізодів історії, знімки поля"}
  - {kind: steam, url: "https://store.steampowered.com/app/2456680", note: "безкоштовне демо (16.06.2023)"}
  - {kind: itch, url: "https://team-candle.itch.io/pygmalion", note: "демо для Windows; ввід: клавіатура, миша, геймпади, тач"}
  - {kind: other, url: "https://zdnet.co.kr/view/?no=20230703114919", note: "ZDNet Korea (KO): «переміщати блоки одного кольору, щоб зʼєднати»; відгук, що змішування кольорів пояснено слабко"}
  - {kind: other, url: "https://store.onstove.com/games/2366", note: "STOVE: та сама гра, опис коротко"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Pygmalion+CandLE+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 30
mechanics: [inertia-slide, tile-merge, move-limit, selection-highlight, path-preview, keyboard-controls, cell-click, floor-types, sequential-levels, difficulty-levels, achievements-window, theme-select, shop-catalog, +color-mix, +color-filter-tile, +clear-all-blocks, +elapsed-timer, +stream-vote, +visual-novel-between-levels]
proposes: ["+effect:mix_color", "+feature:stream-integration", "+card:color-mix", "+card:color-filter-tile"]
author: opus
date: 2026-11-23
---

# Pygmalion — зштовхуй кольорові блоки, змішуй і розділяй кольори, доки поле не спорожніє за ліміт рухів

## Суть
Корейська пазл-гра студії CandLE з візуальною новелою між рівнями (сюжет про дослідження робота з емоціями, кольори = емоції). На малій сітці стоять кольорові блоки; гравець обирає блок і посилає його в напрямку, блоки «зіштовхуються» між собою, і мета — прибрати з поля всі блоки за обмежену кількість рухів. Кольори синтезуються й розділяються: є основні (червоний, жовтий, синій), складені (помаранчевий, зелений, фіолетовий), сірий і плитки підлоги, що змінюють колір блока на шляху. Точні правила зіткнень у відкритих джерелах не описані — див. «Непевне».

## Поле і час
- Квадратна сітка 5×5 – 6×5 на знімках (більші поля — (?)); клітина: підлога (звичайна, кольорова напівпрозора, ромб, біла, «ґратка») + блок.
- Хід = один рух одного блока; лічильник COUNT зменшується; TIME — секундомір (вимикається в налаштуваннях), не ліміт.
- Поле видно повністю.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Блок основного кольору (R, Y, B) | tile | колір; восьмикутна форма | рухається на вибір гравця до упору (?); зіткнення змінює колір або прибирає |
| Блок складеного кольору (O, G, P) | tile | колір; квадрат зі зрізаним кутом | так само; може розділятися (?) |
| Сірий блок (N) | tile | — | (?) |
| Кольорова плитка підлоги (червона, жовта, синя) | terrain | колір | блок, що проїжджає, далі їде кольором плитки (видно з кольору превʼю шляху) (?) |
| Ромб | terrain | — | «пристрій» (плитка розділення кольору?) (?) |
| Біла / «ґратчаста» клітина | static | — | зупиняє рух (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(select, block)` → ТО `custom: «показати пунктирні шляхи в 4 напрямки до точки зупинки»`.
- КОЛИ `input(dir)` → ТО `slide(block, dir)` до іншого блока, перешкоди чи краю (за превʼю), `counter(moves, -1)`.
- КОЛИ `blocked(block)` → ЯКЩО `occupied(next_cell, block)` і `same(a, b, color)` → ТО `disappear_both` (?) — «блоки одного кольору зʼєднати» (ZDNet).
- КОЛИ `blocked(block)` → ЯКЩО `occupied(next_cell, block)` і `not same(a, b, color)` → ТО `custom: «синтез: блоки зливаються в змішаний колір»` (?) — `merge(a, b → c)`.
- КОЛИ `enter(block, color_tile)` → ТО `custom: «блок далі їде кольором плитки»` (?) — плитки розділення кольору.
- КОЛИ `all_gone(block)` → ЯКЩО `counter(moves, ≥, 0)` → ТО `win`, `next_level`.
- КОЛИ `counter(moves, =, 0)` → ЯКЩО `count(block, >, 0)` → ТО `lose` (?) → рестарт.
- Перемога: поле порожнє в межах ліміту рухів. · Поразка: рухи скінчились (?). · Рахунок: монети за «дослідження» (пазли й досягнення) — на скіни.

## Керування і ввід
- Курсор (рамка) обирає блок — миша, клавіатура або геймпад; напрямок — стрілками / джойстиком; тач на itch-сторінці теж заявлено.
- Esc — вихід зі стадії (EXIT); H — підказка (HINT).
- Режим стриму: глядачі Twitch голосують за рух; після кожного руху — 3 с блокування команд через затримку трансляції.

## Вікна, меню, HUD
- `splash-screen`, `main-menu`.
- `dialogue-window` — сцени візуальної новели перед і між стадіями (SKIP / Esc).
- `game-screen`: поле; HUD — EPISODE.N, режим (STORY / NORMAL / HARD) і номер стадії «12/15», `timer-elapsed`, `remaining-counter` (COUNT), `selection-highlight`, `path-preview`; кнопки EXIT і HINT.
- `chapter-select` / `puzzle-select` — епізоди й розділи за кольорами (Yellow Chapter…); повторний вибір епізоду скидає його стан.
- `shop-window` + `skin-select` — «Customization»: фон (BG), ядро (вигляд блоків), плитки за монети.
- `settings-window` — гучність, чутливість миші, вимкнути таймер.
- `achievements-window` (Steam).

## Фічі поза полем
- Режими: Story (епізоди з новелою) і Puzzle (Normal / Hard), 480 стадій і 120 епізодів історії в ранньому доступі.
- `hint`, `restart-level` (?), `stars-rating` — (?).
- `unlockables`: скіни за монети й досягнення; сезонні теми.
- `stream-integration`: Twitch-голосування.
- `localization`: EN, KO, JA, ZH (спр./трад.); озвучка персонажів.

## Варіації й родичі
- Родичі: `ice-sliding-puzzles` (ковзання до упору), `colorboration` і `color-block-jam` (кольорові блоки), `falling-match/puzznic` (прибрати всі блоки зіткненням однакових), `atomix` (запуск обʼєкта до упору).
- Осі варіацій:
  - **рух**: на 1 / до упору (тут, за превʼю);
  - **зіткнення**: однакові зникають / різні змішуються в новий колір / розділяються на плитці (тут — заявлено, деталі (?));
  - **ліміт**: без ліміту / ліміт рухів на стадію (тут).

## Цікавинки для курсу
- Ковзання до упору з превʼю шляху в 4 напрямки — 🌳.
- Таблиця змішування кольорів (R+Y=O, Y+B=G, R+B=P) як правило зіткнення — ☘️ (якщо так, як припускаю).
- Плитка, що фільтрує колір блока на ходу (превʼю перефарбовує пунктир) — 🌳.
- Ліміт рухів + перевірка «поле порожнє» — ☘️.
- Голосування глядачів стриму за хід із затримкою команд — 🥈.

## Мапа на каталог
- Є: `inertia-slide` ↔ ковзання; `tile-merge` ↔ злиття однакових; `move-limit` ↔ COUNT; `selection-highlight` + `path-preview` ↔ курсор і пунктир; `keyboard-controls`, `cell-click`; `floor-types` ↔ кольорові плитки; `sequential-levels`, `difficulty-levels`, `achievements-window`, `theme-select` + `shop-catalog` ↔ скіни за монети.
- **Нема** → пропозиції карток:
  - `+color-mix` «Зіткнення різних кольорів дає змішаний» · entities/interact · 🌳 · слоти {palette}.
  - `+color-filter-tile` «Плитка змінює колір обʼєкта, що проїжджає» · entities/interact · 🌳.
  - `+clear-all-blocks` «Перемога: поле порожнє» · game-logic/win · ☘️.
  - `+elapsed-timer` (уже пропонована) — секундомір стадії.
  - `+stream-vote` «Глядачі стриму голосують за хід» · game-logic/opponent · 🥈.
  - `+visual-novel-between-levels` «Сюжетні сцени між рівнями» · interface/menus · 🌳.

## Пропозиції до словників
- `+effect:mix_color` — два кольори при зіткненні дають третій (Pygmalion; фарбувальні пазли).
- `+feature:stream-integration` — керування чи голосування глядачів трансляції.
- `+card:color-mix` · `+card:color-filter-tile` — див. «Мапа на каталог».

## Джерела
- ⭐ [Steam: Pygmalion](https://store.steampowered.com/app/2234960/Pygmalion/) — опис («Clear the stage by colliding the blocks with each other», «Removing all blocks within a certain number of times», «synthesize and separate various colors»), реліз у ранньому доступі 23.11.2023, CandLE; 9 знімків (поле, превʼю шляхів, кастомізація, новела). Новини Steam: «color separation tiles», монети на скіни, Twitch-голосування й 3-секундна затримка, вимкнення таймера, H/Esc, команда з 4 людей стала однією (31.12.2025).
- [Steam: демо](https://store.steampowered.com/app/2456680) — 16.06.2023.
- [itch.io: Pygmalion](https://team-candle.itch.io/pygmalion) — демо, список вводу.
- [ZDNet Korea](https://zdnet.co.kr/view/?no=20230703114919) — «같은 색깔의 블록을 … 이동시켜 합쳐야 하는 퍼즐»; відгук про слабко пояснене змішування.
- [STOVE](https://store.onstove.com/games/2366) — та сама гра в корейському магазині.

## Непевне
- (?) Головне: що саме стається при зіткненні — однакові зникають обидва чи зливаються в один; різні змішуються (і за якою таблицею) чи зупиняються; цього в текстах нема, висновок — з опису й знімків.
- (?) Ковзання до упору — з превʼю-пунктиру на знімках, не з тексту.
- (?) Роль ромба, білих і «ґратчастих» клітин, сірого блока N, блискавки між блоками на знімках.
- (?) Чи є поразка при COUNT = 0, чи лише неможливість ходити далі; чи є undo.
- (?) Розміри полів понад 6×5; кількість стадій у повній версії (ранній доступ без оновлень з 2024).
