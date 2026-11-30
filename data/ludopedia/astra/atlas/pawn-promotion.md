---
id: pawn-promotion
written: template
kind: catalog
name_ua: "Перетворення фігури на останньому ряду"
zone: entities/legality
games: 40
coin: tin
coin_seen: {"tin": 1}
---
# Перетворення фігури на останньому ряду

## Суть
Пішак, що дійшов до останнього ряду, перетворюється на сильнішу фігуру — у шахах гравець обирає яку (дамка в шашках, зона перетворення в сьоґі).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Звідки і куди можна пересунути фігуру | тут без вибору фігури, зате з режимом «посеред серії» · Перетворення пішака · Герої = інші колоди й одне правило-виняток (перетворення пішака, ланцюг коней, Ward) | `chess-abstract/checkers` · `chess-abstract/chess` · `roguelike/pawnbarian` |

У каталозі слотів немає. Для обговорення можна взяти вісь «звідки і куди можна пересунути фігуру».

## Приклади
1. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Тут без вибору фігури, зате з режимом «посеред серії». [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
2. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Перетворення пішака. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
3. **Pawnbarian** (`roguelike/pawnbarian`) — Герої = інші колоди й одне правило-виняток (перетворення пішака, ланцюг коней, Ward). [Джерело](<https://www.pocketgamer.com/pawnbarian/mobile-review/>)
4. **Reconnaissance Blind Chess (RBC)** (`hidden-deduction/reconnaissance-blind-chess`) — Пішак по діагоналі на порожню / пішак у зайняту / рокіровка крізь фігуру. [Джерело](<https://rbc.jhuapl.edu/gameRules>)
5. **Шогі з твістом руху — Kyoto shogi і Annan shogi (Кіото-шогі, Аннан-шогі)** · **Для першого прототипу** (`chess-abstract/shogi-rule-twists`) — Рука / комадай — Kyoto: пара, дроп будь-яким боком; Annan: як у шогі. [Джерело](<https://en.wikipedia.org/wiki/Kyoto_shogi>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`piece-move-patterns` — Кожна фігура ходить за своїм візерунком: кінь буквою Г через фігури, тура й слон по лінії до першої перешкоди, пішак уперед.

## Непевне
—
