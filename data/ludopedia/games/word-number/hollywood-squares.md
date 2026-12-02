---
title: Hollywood Squares
slug: hollywood-squares
aka: [The Hollywood Squares, The New Hollywood Squares, Hip Hop Squares, Celebrity Squares, Голлівудські квадрати]
family: word-number
also: [chess-abstract]
klass: cursor
axes:
  field: square
  time: turn
  opponent: hotseat
  info: partial
  random: runtime
  goal: state
year: 1966
platforms: [TV, board, MS-DOS, C64, Apple II, NES, Wii, iOS, PS3]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Hollywood_Squares", best: true, note: "правила хрестиків-нуликів зі знаменитостями, правило «не виграти помилкою суперника», 5 клітин, Secret Square, гроші й бонуси всіх версій, ігри за мотивами"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Tic-tac-toe", note: "база: 8 ліній 3×3"}
  - {kind: other, url: "https://www.hasbro.com/common/instruct/HollywoodSquares.PDF", note: "правила настільного видання: перемога та винятки"}
stage: v1
coverage: 65
mechanics: [cell-click, hot-seat, turn-enforcement, event-points, game-screen, end-screen, match-setup, +line-win, +quiz-capture-cell, +agree-disagree-bluff, +no-win-by-error, +majority-fallback-win, +secret-square-bonus, +sudden-death-tiebreak, +round-wins-match, +bonus-round, +champion-streak]
proposes: ["+cond:answer_correct", "+cond:would_complete_line", "+effect:award_opponent", "+ui:host-question", "+ui:agree-disagree-buttons", "+window:bonus-round", "+feature:secret-square", "+feature:champion-streak", "+feature:question-bank", "+card:no-win-by-error", "+card:agree-disagree-bluff"]
author: opus
date: 2026-11-23
---

# Hollywood Squares — хрестики-нулики, де клітину не ставиш, а виграєш: погодься чи заперечи відповідь знаменитості

## Суть
Американське телешоу (NBC з 1966, ведучий Peter Marshall; відродження 1986, 1998, 2025): дев'ять знаменитостей сидять у «будиночку» 3×3, двоє учасників грають за X і O. Учасник обирає знаменитість, та відповідає на питання ведучого (часто спершу жартом-«zinger»; іноді навмисно хибно), а учасник лише каже «згоден» чи «не згоден». Вгадав — клітина його; помилився — клітина супернику, **крім** випадку, коли це дало б супернику перемогу. Ядро: тактика хрестиків-нуликів, де кожен хід — ставка на те, чи блефує знаменитість.

## Поле і час
- Поле 3×3 (тик-так-то): 8 ліній — 3 ряди, 3 стовпці, 2 діагоналі; центр — найсильніша клітина (у шоу там постійна зірка: Paul Lynde, Joan Rivers, Whoopi Goldberg, Martin Mull).
- Хід = вибір вільної клітини → питання → відповідь знаменитості → «agree / disagree» → рішення про клітину; ходять по черзі.
- Гра закінчується трьома в ряд або «5 клітин», або дзвінком часу шоу; матч — серія ігор (денна версія 1966 — найкращий з трьох).
- Таймер: лише хронометраж шоу; у версії 1986 незакінчена гра оплачувалась за клітини.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Учасник X / O | player | символ, гроші, виграні ігри | обирає клітину, погоджується чи заперечує |
| Клітина-знаменитість | zone | власник: нічий / X / O | дає питання; захоплюється за правильну оцінку відповіді |
| Знаменитість | neutral | — | відповідає на питання, часто спершу жартом; може блефувати |
| Центральна клітина | zone | постійна зірка | як інші, але входить у 4 лінії |
| Ведучий | neutral | — | читає питання й називає правильну відповідь |
| Secret Square | zone | випадкова клітина, видна лише глядачам | правильна оцінка в ній дає бонусний приз |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `game_start` → ТО `custom: «випадково обрано Secret Square — відомий лише глядачам»` (денна версія; у CBS-відродженні зірку оголошують перед раундом 1).
- КОЛИ `input(choose square)` → ЯКЩО `turn_of(side)` and `free(square)` → ТО `custom: «ведучий ставить питання знаменитості в клітині, та відповідає»`.
- КОЛИ `input(agree | disagree)` → ЯКЩО `custom: «оцінка правильна»` → ТО `set_side(square, side)`.
- КОЛИ `input(agree | disagree)` → ЯКЩО `custom: «оцінка хибна»` and `not custom: «клітина дала б супернику перемогу»` → ТО `set_side(square, opponent)`.
- КОЛИ `input(agree | disagree)` → ЯКЩО `custom: «оцінка хибна»` and `custom: «клітина дала б супернику перемогу»` → ТО `custom: «клітина лишається вільною, хід переходить супернику»`.
- КОЛИ `after(set_side)` → ТО `end_turn` (ходи чергуються).
- КОЛИ `after(set_side)` → ЯКЩО `pattern(line(3))` → ТО `win` гри, `score(+ставка гри)`.
- КОЛИ `custom: «три в ряд неможливі ні для кого»` → ЯКЩО `count(own squares, >=, 5)` → ТО `win`.
- КОЛИ `custom: «настільне видання Hasbro»` → ЯКЩО `count(own squares, >=, 5)` → ТО `win`.
- КОЛИ `input(choose square)` → ЯКЩО `custom: «це Secret Square»` and `custom: «оцінка правильна»` → ТО `give(player, prize package)`.
- КОЛИ `timer` (кінець ефірного часу) → ЯКЩО `custom: «гра не завершена»` → ТО `score(+сума за кожну свою клітину)` (1986: $100 за клітину).
- КОЛИ `custom: «рівний рахунок наприкінці»` → ТО `custom: «одне sudden-death питання»` (з 1986; у 1998 право відповісти чи передати — тому, хто має більше ігор / клітин / виграв останню гру).
- КОЛИ `counter(games_won, ==, 2)` → ТО `custom: «матч виграно»` (денна версія: найкращий з трьох) → бонусний раунд (у різних версіях різний).
- Чемпіон: КОЛИ `custom: «матч виграно»` → ЯКЩО `counter(days, <, 5)` → ТО `custom: «грає далі з новим суперником»`.
- Перемога: три в ряд або ≥ 5 клітин, коли лінія неможлива · Поразка: суперник зробив те саме першим · Рахунок: гроші за гру (від $100–300 у 1966 до $1000–5000 за раунд у CBS-2025) + бонуси.

## Керування і ввід
- Учасник називає знаменитість (у цифровій версії — клік по клітині 3×3).
- Після відповіді — одне з двох: «agree» або «disagree» (у цифрових версіях — дві кнопки).
- Ведучий і знаменитості — «ведення»; гравець не відповідає на питання сам, лише оцінює чужу відповідь.
- Черга: X і O по черзі, незалежно від результату ходу.

## Вікна, меню, HUD
- (цифрова версія) `match-setup`: імена, хто X, хто O, кількість ігор.
- (цифрова версія) `game-screen`: дошка 3×3 з портретами, X/O на захоплених, `host-question` (текст питання), відповідь знаменитості, `agree-disagree-buttons`, гроші кожного, `turn-indicator`.
- (цифрова версія) `bonus-round` (`custom-window`): за версією — ключі від машини, конверти знаменитостей, 60-секундний бліц.
- (цифрова версія) `end-screen`: переможець матчу, виграш.
- Переходи: match-setup → game-screen (гра 1…3) → bonus-round → end-screen → (чемпіон) game-screen з новим суперником.

## Фічі поза полем
- (цифрова версія) `question-bank` — питання з відповідями й «блефами» знаменитостей.
- `champion-streak`: чемпіон грає до 5 днів у більшості версій.
- `hotseat` / `local-multiplayer` на двох; ігри за мотивами: GameTek (1988, MS-DOS / C64 / Apple II, далі NES), LCD Tiger (1999), Ludia (2010, PC / Wii / iPhone / iPad, голос Tom Bergeron, відео знаменитостей), PS3 PSN (2011); онлайн-версія на сайті шоу (2002) зі знаменитостями тижня.
- Настільні видання: Watkins-Strathmore (1967, дошка для запису й картки питань), Ideal (1974), Milton Bradley (1980, 1986), Parker Brothers (1999, 3-D дошка).

## Варіації й родичі
- Хрестики-нулики — [../chess-abstract/line-games.md](../chess-abstract/line-games.md): та сама дошка, але клітину ставиш, а не виграєш.
- [blockbusters.md](blockbusters.md) — вікторина на гекс-полі, де клітину захоплює правильна відповідь, а мета — шлях між краями (як Hex).
- [bingo.md](bingo.md) — лінія на сітці як перемога; [codenames.md](codenames.md) — командна гра на сітці 5×5 зі словами.
- Версії шоу: 1966–1981 (Marshall), 1983–1984 «Match Game–Hollywood Squares Hour» (multiple-choice / true-false; тут помилка могла віддати супернику виграшну клітину), 1986–1989 (Davidson), 1998–2004 (Bergeron), Hip Hop Squares (2012, 2017–2019 — знаменитості грають за глядача), Nashville Squares (2019), Celebrity Squares (2023–2024), CBS (з 2025, ставки $1000 / $2500 / $5000 за раунд).
- **Осі варіацій:** як здобути клітину (поставити / відповісти самому / оцінити чужу відповідь) · помилка (нічого / клітина супернику / супернику, але не виграшна) · запасна перемога (нема / 5 клітин) · прихована клітина з бонусом (Secret Square) · поле (3×3 / гекс-шлях Blockbusters).

## Цікавинки для курсу
- Хрестики-нулики + перевірка 8 ліній — ☘️.
- Правило «помилка дає клітину супернику, але не виграшну»: перевірити гіпотетичний стан «а якби клітина була його» — 🌳.
- «Три в ряд неможливі ні для кого» → перевірка за 5 клітинами: для кожної лінії — чи нема в ній обох символів — 🌳.
- Банк питань з правильною відповіддю й «блефом» знаменитості, випадковий Secret Square — ☘️.
- AI-учасник: вибір клітини з урахуванням ймовірності вгадати (знання × ризик блефу) поверх minimax хрестиків-нуликів — 🥇 (очікувана цінність, а не чиста гра).
- Матч до двох перемог + тайбрейк sudden death + чемпіон до 5 днів — ☘️.

## Мапа на каталог
- Є: `cell-click` ↔ вибір знаменитості · `hot-seat` + `turn-enforcement` ↔ X і O по черзі · `event-points` ↔ гроші за гру й клітину (і за клітини, коли скінчився ефір) · `match-setup`, `game-screen`, `end-screen`.
- **Нема** → пропозиції карток:
  - `+line-win`, `+quiz-capture-cell`, `+round-wins-match`, `+bonus-round`, `+champion-streak` — уже пропоновані корпусом (N-in-a-row, Blockbusters).
  - `+agree-disagree-bluff` «Хід — оцінити чужу відповідь: згоден / не згоден; відповідач може блефувати» · game-logic/opponent · ☘️.
  - `+no-win-by-error` «Помилка віддає клітину супернику, але не виграшну — її він має заробити сам» · game-logic/opponent · 🌳.
  - `+majority-fallback-win` «Перемога за п’ятьма клітинами» · game-logic/win · ☘️.
  - `+secret-square-bonus` «Прихована від гравців клітина з бонусним призом» · game-logic/score · ☘️.
  - `+sudden-death-tiebreak` «Одне питання вирішує нічию» · game-logic/opponent · ☘️.

## Пропозиції до словників
- `+cond:answer_correct` — відповідь / оцінка правильна (Blockbusters, Crossclimb, Hollywood Squares).
- `+cond:would_complete_line` — гіпотетична перевірка: чи завершила б клітина лінію для сторони.
- `+effect:award_opponent` — клітина переходить до суперника через помилку ходу (відрізняється від `set_side` тим, що діє не той, хто ходив).
- `+ui:host-question` · `+ui:agree-disagree-buttons`.
- `+window:bonus-round` — окремий раунд після матчу (Blockbusters, Hollywood Squares).
- `+feature:secret-square` · `+feature:champion-streak` · `+feature:question-bank`.
- `+card:no-win-by-error`, `+card:agree-disagree-bluff` — див. «Мапа на каталог».

## Джерела
- ⭐ [Wikipedia: Hollywood Squares](https://en.wikipedia.org/wiki/Hollywood_Squares) — правила (agree / disagree, «unless doing so would result in an automatic win for the opponent», 5 клітин), Secret Square, гроші й тайбрейки версій 1966 / 1986 / 1998 / 2025, бонусні раунди, спінофи, настільні видання, відеоігри (GameTek 1988, Tiger 1999, Ludia 2010, PS3 2011).
- [Wikipedia: Tic-tac-toe](https://en.wikipedia.org/wiki/Tic-tac-toe) — база: 8 ліній, центр.
- [Hasbro: правила настільної гри](https://www.hasbro.com/common/instruct/HollywoodSquares.PDF) — п’ята клітина та виняток для помилки суперника.

## Непевне
- (?) Як саме виглядають і що вміють відеоігри GameTek / Ludia (вікна, AI-суперник) — не бачив; вікна вище — «(цифрова версія)» за логікою шоу.
- (?) Чи правило «5 клітин» діяло в усіх версіях, чи лише в частині — Wikipedia подає його як загальне.
- (?) Як часто знаменитості користувалися запропонованими блефами.
