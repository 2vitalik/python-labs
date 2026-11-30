---
id: line-sum-clue
written: template
kind: catalog
name_ua: "Підказка на лінії"
zone: game-logic/constraints
games: 36
coin: tin
coin_seen: {"tin": 2}
---
# Підказка на лінії

## Суть
Підказка збоку ряду чи стовпця задає суму або кількість у ньому, і гра перевіряє її після ходу (Kakuro, Skyscrapers, Hexcells). Правило без чисел — без повторів у рядку, стовпці, регіоні — «Валідність розмітки», показ хибного ряду — «Конфлікти розмітки».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що рахує підказка і в яких клітинах | Підказка-лічильник лінії · суми рядків і стовпців у UNKNOWNS · Viewpoint-числа (лічба по лініях) | `hidden-deduction/battleship` · `pencil-logic/domino-lockpicking-company` · `thinky/islands-of-insight` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що рахує підказка і в яких клітинах».

## Приклади
1. **Battleship (Морський бій)** (`hidden-deduction/battleship`) — Пазл: лічильник ряду/стовпця — скільки клітин лінії зайнято кораблями. [Джерело](<https://en.wikipedia.org/wiki/Battleship_(game)>)
2. **The Domino Lockpicking Company** (`pencil-logic/domino-lockpicking-company`) — Суми рядків і стовпців у UNKNOWNS. [Джерело](<https://garth-sidious.itch.io/domino-lockpicking-company>)
3. **Islands of Insight** (`thinky/islands-of-insight`) — Viewpoint-числа (лічба по лініях). [Джерело](<https://freethoughtblogs.com/atrivialknot/2024/03/18/islands-of-insight-teaches-logic-puzzles>)
4. **Hexcells / Hexcells Plus / Hexcells Infinite** (`hidden-deduction/hexcells`) — Підказка на лінії: скільки цілей у рядку/діагоналі. [Джерело](<https://en.wikipedia.org/wiki/Hexcells>)
5. **Tracks (Tatham)** · **Для першого прототипу** (`pencil-logic/tracks`) — Число рядка / стовпця — кількість клітинок з колією в лінії. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/tracks.html>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`markup-validity` — Після кожного ходу гра перевіряє рядок, стовпець і регіон на правила без чисел-підказок (без повторів, як у судоку) і знаходить порушення — свідомо хибну цифру викладача ловить одразу.

## Непевне
—
