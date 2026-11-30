---
id: ai-minimax
written: template
kind: catalog
name_ua: "AI-суперник з minimax"
zone: game-logic/opponent
games: 80
coin: gold
coin_seen: {}
---
# AI-суперник з minimax

## Суть
Суперник-компʼютер дивиться на кілька ходів уперед за себе й за тебе і обирає найкращий. Мінімум — гра, де дерева до кінця партії не перебрати (шахи, шашки, реверсі, «4 в ряд»): глибина щонайменше 3 напівходи, оцінка недограної позиції власною функцією, альфа-бета. Повний перебір хрестиків-нуликів платить «Жадібний AI-суперник». Це вже містить жадібного — заявляється одна з двох; глибина — параметр заявки.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | AI minimax з обовʼязковим взяттям (мало гілок у тактичних позиціях) —  · У Microsoft Reversi команда меню Pass передає перший хід компʼютеру або… · ідеальний AI з повного аналізу | `chess-abstract/checkers` · `chess-abstract/reversi` · `connect-rotate/hackenbush` |

У картці вже є `depth` (Глибина).

## Приклади
1. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — AI minimax з обовʼязковим взяттям (мало гілок у тактичних позиціях) — ; піддавки — той самий AI з перевернутою оцінкою. [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
2. **Reversi / Othello (Реверсі)** (`chess-abstract/reversi`) — У Microsoft Reversi команда меню Pass передає перший хід компʼютеру або пропускає хід без легального виставлення. [Джерело](<https://en.wikipedia.org/wiki/Reversi>)
3. **Hackenbush (Хакенбуш)** (`connect-rotate/hackenbush`) — Ai-opponent-levels: один, ідеальний — перед партією програма робить повний аналіз через surreal numbers (дівчинка з малюнка — 10 447 позицій; дві, що тримаються за руки, — мільйони). [Джерело](<https://en.wikipedia.org/wiki/Hackenbush>)
4. **Mastermind (+ Bulls and Cows, «Бики й корови»)** (`hidden-deduction/mastermind`) — Кнут. [Джерело](<https://en.wikipedia.org/wiki/Mastermind_(board_game)>)
5. **Kōnane (Конане)** · **Для першого прототипу** (`chess-abstract/konane`) — Minimax / alpha-beta на 6×6–8×8: мало ходів, глибоке дерево. [Джерело](<https://en.wikipedia.org/wiki/Konane>)

## Ціна
Каталог — 🥇. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`ai-opponent` — Компʼютер грає за цілу сторону в покроковій грі — шахи, шашки, хрестики-нулики, реверсі: щоходу обирає один хід серед усіх дозволених.

## Непевне
—
