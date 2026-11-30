---
id: move-timer
written: template
kind: catalog
name_ua: "Таймер ходу / шаховий годинник"
zone: game-logic/opponent
games: 102
coin: tin
coin_seen: {}
---
# Таймер ходу / шаховий годинник

## Суть
Кожна сторона має свій час на хід (або на всю партію); годинник іде лише в того, хто ходить; скінчився — поразка цієї сторони. Один спільний відлік на рівень — «Вичерпано час», секундомір усієї партії — «Секундомір партії».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | годинник · байо-йомі · опційний ліміт часу на запис | `chess-abstract/chess` · `chess-abstract/shogi` · `tactics/wooden-ships-and-iron-men` |

У картці вже є `per_move` (На хід). Серед тегів є кандидати у слоти: «На що відведено час одного ходу» (16). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Turn-timer / move-timer: Fischer-інкремент; кореспонденція — дні на хід. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
2. **Shogi (Сьоґі, японські шахи)** (`chess-abstract/shogi`) — Годинник: основний час + байо-йомі (на кожен хід після основного — фіксований відлік, у профі зазвичай від 1 хв; останні 10 с відлічуються вголос); професійні — довгий основний час (Мейдзін — 9 год на сторону). [Джерело](<https://en.wikipedia.org/wiki/Shogi>)
3. **Wooden Ships and Iron Men** (`tactics/wooden-ships-and-iron-men`) — Turn-timer — опційний ліміт часу на запис наказів. [Джерело](<https://rulespal.com/wooden-ships-iron-men/rulebook>)
4. **Crystal Defenders: Vanguard Storm** (`tower-lanes/crystal-defenders-vanguard-storm`) — Trigger turn_timer_end: таймер перестановки вичерпано. [Джерело](<https://en.wikipedia.org/wiki/Crystal_Defenders>)
5. **Codenames** · **Для першого прототипу** (`word-number/codenames`) — Turn-timer — пісочний годинник (опційно); у застосунку-таймері на сайті видавця. [Джерело](<https://en.wikipedia.org/wiki/Codenames_(board_game)>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`time-out` — Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash).

## Непевне
—
