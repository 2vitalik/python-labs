---
title: LinkedIn Crossclimb
slug: linkedin-crossclimb
aka: [Crossclimb]
family: word-number
also: []
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: partial
  random: none
  goal: state
year: 2024
platforms: [web, mobile]
links:
  - {kind: other, url: "https://www.lilachbullock.com/linkedin-crossclimb/", best: true, note: "гайд: підказки середніх рядів у будь-якому порядку, drag, замкнені верх і низ, Hint / Reveal row, Auto-reorder, серії й заморозки, гість"}
  - {kind: play, url: "https://www.linkedin.com/games/crossclimb", note: "офіційна гра (сторінка — JS-оболонка)"}
  - {kind: other, url: "https://word.tips/linkedin-crossclimb-todays-hints-answers/", note: "7 рядів (5 кроків), одна літера на тій самій позиції, drag за ручку або стрілки, правильні ряди фіксуються"}
  - {kind: other, url: "https://crossclimb-site.pages.dev/how-to-play", note: "фан-сайт: приклад FISH → FOWL, підказка на кожен крок, скидання опівночі PT"}
  - {kind: other, url: "https://fortune.com/2024/05/02/linkedin-adds-games-like-wordle-microsoft/", note: "запуск ігор LinkedIn (травень 2024): драбина слів, раз на день, ~5 хв"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=linkedin+crossclimb+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [daily-puzzle, drag-drop-piece, keyboard-controls, completion-detection, streak-stats, leaderboard, profile-stats, share-result, game-screen, end-screen, help-window, settings-window, +one-letter-step, +trivia-clue-rows, +drag-reorder-rows, +locked-end-rows, +reveal-letter, +reveal-word-row, +auto-reorder, +streak-freeze, +elapsed-time-score, +shared-clue-pair]
proposes: ["+cond:hamming_one", "+cond:answer_correct", "+cond:in_place", "+ui:ladder-rungs", "+ui:row-handle", "+ui:clue-display", "+feature:auto-reorder", "+feature:streak-freeze", "+feature:guest-play", "+card:drag-reorder-rows", "+card:locked-end-rows"]
author: opus
date: 2026-11-23
---

# LinkedIn Crossclimb — драбина слів з тривіа-підказками: відгадай середні щаблі, перетягни їх у порядок «по одній літері», тоді відкриються верх і низ

## Суть
Щоденна гра LinkedIn (запуск ігор — травень 2024, разом із Queens і Pinpoint): гібрид міні-кросворду й словесної драбини. Гравець розгадує тривіа-підказки п'яти середніх щаблів, а потім перетягує слова так, щоб сусідні відрізнялись рівно однією літерою на тій самій позиції. Лише коли середина впорядкована, відмикаються верхній і нижній щаблі зі спільною підказкою. Результат — час розвʼязання; поразки нема.

## Поле і час
- Поле — 7 рядів однакової довжини: 5 середніх «кроків» + замкнені верхній і нижній (word.tips: «5 word ladder steps»).
- Довжина слів змінна: у пазлі #935 — 4 літери (SCOT / FREE), у #936 — 5 (POWER → MOVES).
- Кожен ряд — комірки літер; над полем — підказка обраного ряду.
- Час: пазл статичний, але секундомір рахує тривалість розвʼязання (результат = швидкість); новий пазл щодня опівночі за тихоокеанським часом.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Середній щабель | tile | тривіа-підказка, слово-відповідь, позиція | відкривається в будь-якому порядку; слово вписується; ряд перетягується |
| Верхній / нижній щабель | gate | спільна підказка, замкнений | відмикається, коли середина у правильному порядку |
| Комірка літери | mark | літера / порожня / відкрита підказкою | частина слова ряду |
| Ручка ряду | static | — | drag або фокус + стрілки ↑/↓ зсувають ряд |
| Підказка (clue) | mark | текст тривіа | показується для обраного ряду |
| Заморозка серії | pickup | до 2 штук | дається за 5 перемог поспіль; рятує один пропущений день |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `level_start` → ТО `custom: «5 середніх рядів у перемішаному порядку, верхній і нижній замкнені»`, `timer(start)`.
- КОЛИ `input(select row)` → ТО `message(clue of row)` — ряди можна брати в будь-якому порядку, пропуск без штрафу.
- КОЛИ `input(type word in row)` → ЯКЩО `custom: «слово = відповідь на підказку ряду»` → ТО `set_state(row, solved)` (?); інакше `custom: «помилка не завершує гру — пробувати далі»`.
- КОЛИ `input(drag row handle | arrow up/down)` → ТО `move(row, dir)` (ряди міняються місцями).
- КОЛИ `after(move)` → ЯКЩО `custom: «ряд стоїть на своєму місці драбини»` → ТО `set_state(row, locked)` («Correctly positioned rows lock in place»).
- Обмеження драбини: `custom: «сусідні слова відрізняються рівно однією літерою, і ця літера на тій самій позиції»`.
- КОЛИ `custom: «усі середні слова розвʼязано»` → ЯКЩО `mode(auto-reorder)` → ТО `custom: «драбину впорядковано автоматично»`.
- КОЛИ `all_constraints_met` (середина в правильному порядку) → ТО `unlock(top, bottom)`, `message(shared clue)`.
- КОЛИ `input(type top / bottom word)` → ЯКЩО `custom: «слово відповідає спільній підказці і відрізняється від сусіда на 1 літеру»` → ТО `set_state(row, solved)`.
- КОЛИ `input(hint)` → ТО `reveal(one letter of word)`; КОЛИ `input(reveal row)` → ТО `reveal(whole word)`.
- КОЛИ `custom: «усі 7 рядів розвʼязано»` → ТО `win`, `timer(stop)`, `window(end-screen)`.
- КОЛИ `win` → ЯКЩО `custom: «до опівночі PT»` → ТО `counter(streak, +1)`.
- КОЛИ `counter(wins_in_row, ==, 5)` → ЯКЩО `custom: «заморозок менше 2»` → ТО `give(player, streak_freeze)`.
- КОЛИ `custom: «день пропущено»` → ЯКЩО `has(player, streak_freeze)` → ТО `take(player, streak_freeze)`, `custom: «серія не обривається, але й не росте»`.
- КОЛИ `custom: «гість без акаунта»` → ТО `custom: «результат живе 30 хв, без серії й лідерборду»`.
- Перемога: уся драбина заповнена · Поразки нема (пазл зникає опівночі PT) · Рахунок: час розвʼязання; порівняння із середнім усіх, компанії, школи; лідерборд звʼязків (opt-in).

## Керування і ввід
- Клік/тап по ряду — обрати його й побачити підказку; набір літер з клавіатури (на мобільному — екранна клавіатура).
- Drag за ручку ряду; з клавіатури — фокус на ручці й стрілки ↑/↓.
- Кнопки Hint (одна літера) і Reveal row (усе слово); налаштування Auto-reorder.

## Вікна, меню, HUD
- `game-screen`: 7 рядів (`ladder-rungs`), `clue-display` над полем, `row-handle` біля кожного середнього ряду, замок на верхньому й нижньому, `timer-elapsed`, кнопки Hint / Reveal row.
- `help-window` — «How to play».
- `settings-window` — Auto-reorder.
- `end-screen`: час, порівняння із середнім (усі, компанія, CEO тощо), серія; поділитись результатом.
- `leaderboard` — лише звʼязки, що теж увімкнули opt-in.
- (?) `custom-window` — хаб ігор LinkedIn зі списком щоденних пазлів.
- Переходи: хаб ігор → game-screen → (усе розвʼязано) end-screen → leaderboard.

## Фічі поза полем
- `daily-puzzle` (номер пазла; #936 — 22.11.2026) + `streaks` із заморозками (5 перемог → 1 заморозка, максимум 2, застосовуються самі).
- `hint` двох рівнів: літера / ціле слово.
- `share-result`, `leaderboard-online` серед звʼязків (opt-in), статистика проти середнього.
- `guest-play`: без акаунта, результат 30 хв.

## Варіації й родичі
- [weaver.md](weaver.md) — класична драбина слів (крок = одна літера), але без підказок і з вільним вибором шляху; тут слова задані підказками, а гравець шукає порядок.
- [crosswordle.md](crosswordle.md), [cryptic-crossword.md](cryptic-crossword.md) — відгадування за підказками; [nyt-connections.md](nyt-connections.md) — щоденний пазл з групуванням.
- Інші ігри LinkedIn у корпусі: Queens ([../pencil-logic/star-battle.md](../pencil-logic/star-battle.md)), Tango ([../pencil-logic/takuzu.md](../pencil-logic/takuzu.md)).
- **Осі варіацій:** звідки слова (вільний вибір / задані підказками) · що шукає гравець (шлях між кінцями / порядок заданих слів) · кінці (дані наперед / замкнені й відкриваються останніми) · крок (одна літера на місці / анаграма + літера).

## Цікавинки для курсу
- Перевірка драбини: сусіди на відстані Геммінга 1 — ☘️.
- Знайти правильний порядок 5 слів (гамільтонів шлях у графі «відрізняються на 1 літеру», перебір 5! перестановок) — 🌳.
- Перетягування рядів drag-ом і стрілками з фіксацією правильно поставлених — 🥉.
- Замкнені кінці, що відмикаються умовою «середина впорядкована», + спільна підказка — ☘️.
- Генератор пазла: драбина зі словника з єдиним порядком і кінцями, що разом утворюють вираз — 🥈.
- Серія із заморозками (нарахування, ліміт 2, автозастосування) — 🌳.

## Мапа на каталог
- Є: `daily-puzzle` · `drag-drop-piece` ↔ перетягування рядів · `keyboard-controls` ↔ набір і стрілки · `completion-detection` · `streak-stats` · `leaderboard` ↔ звʼязки · `profile-stats` ↔ порівняння із середнім · `share-result` · `game-screen`, `end-screen`, `help-window`, `settings-window`.
- **Нема** → пропозиції карток:
  - `+one-letter-step` — уже пропонована корпусом (Weaver).
  - `+trivia-clue-rows` «Ряди-слова з тривіа-підказками, розгадуються в будь-якому порядку» · game-logic/constraints · ☘️.
  - `+drag-reorder-rows` «Перетягнути ряди в правильний порядок; правильні фіксуються» · interface/input · 🥉.
  - `+locked-end-rows` «Кінцеві ряди замкнені, доки не впорядкована середина» · levels/progression · ☘️.
  - `+reveal-letter`, `+reveal-word-row` «Підказка: одна літера / ціле слово» · levels/solvability · ☘️.
  - `+auto-reorder` «Автовпорядкування після розвʼязання всіх слів» · interface/input · ☘️.
  - `+streak-freeze` «Заморозка серії за N перемог поспіль, ліміт запасу» · interface/results · 🌳.
  - `+elapsed-time-score` «Результат = час розвʼязання» · game-logic/score · ☘️.
  - `+shared-clue-pair` «Одна підказка на два слова, що разом утворюють вираз» · game-logic/constraints · ☘️.

## Пропозиції до словників
- `+cond:hamming_one` — слова відрізняються рівно однією літерою на місці (Weaver, Crossclimb).
- `+cond:answer_correct` — відповідь на підказку правильна (Blockbusters, Crossclimb).
- `+cond:in_place` — елемент стоїть на своїй позиції в послідовності.
- `+ui:ladder-rungs` · `+ui:row-handle` · `+ui:clue-display`.
- `+feature:auto-reorder` · `+feature:streak-freeze` · `+feature:guest-play` (гра без акаунта з тимчасовим результатом).
- `+card:drag-reorder-rows`, `+card:locked-end-rows` — див. «Мапа на каталог».

## Джерела
- ⭐ [Lilach Bullock: LinkedIn Crossclimb](https://www.lilachbullock.com/linkedin-crossclimb/) — підказки середніх рядів у будь-якому порядку, drag, «The top and bottom rungs stay locked until the middle words are in the right order», Hint / Reveal row, Auto-reorder, заморозки серії (5 перемог, максимум 2), лідерборд звʼязків, гість 30 хв.
- [word.tips: Crossclimb hints & answers](https://word.tips/linkedin-crossclimb-todays-hints-answers/) — 7 рядів, «5 word ladder steps», одна літера на тій самій позиції, drag за ручку або стрілками, «Correctly positioned rows lock in place», пазли #935 (SCOT / FREE) і #936.
- [Crossclimb fan site: How to play](https://crossclimb-site.pages.dev/how-to-play) — неофіційний: приклад FISH → FOWL з п'ятьма кроками, підказка на кожен крок, помилки не завершують гру, скидання опівночі PT.
- [Fortune, 02.05.2024](https://fortune.com/2024/05/02/linkedin-adds-games-like-wordle-microsoft/) — запуск трьох ігор, драбина «lamp → lump», раз на день, ~5 хв, серія й рекорд.
- [LinkedIn Games: Crossclimb](https://www.linkedin.com/games/crossclimb) — сама гра.
- YouTube: пошук «linkedin crossclimb gameplay».

## Непевне
- (?) Чи ряд одразу показує, що слово правильне (зелений / фіксація), ще до впорядкування — джерела кажуть лише, що помилка не штрафується.
- (?) Чи підказки Hint / Reveal row погіршують результат або позначаються в ньому — не бачив.
- (?) Чи довжина слів у межах пазла завжди однакова і буває лише 4 або 5 — бачив тільки два пазли.
- (?) Формат «поділитись» і точний вигляд вікна результату — не бачив гру зсередини (офіційна сторінка — JS-оболонка).
- (?) Чи верхнє й нижнє слова завжди утворюють разом вираз (SCOT-FREE) — бачив один приклад; фан-сайт подає «FISHFOWL» як відповідь.
