---
id: ai-random
written: template
kind: catalog
name_ua: "Випадковий AI-суперник"
zone: game-logic/opponent
games: 29
coin: tin
coin_seen: {}
---
# Випадковий AI-суперник

## Суть
Суперник-компʼютер ходить випадковим дозволеним ходом — найпростіший, але чесний ШІ: правил він не порушує. Ворог на полі, що щотіку йде навмання, — «Випадкове блукання».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Джерело вибору | випадковий вибір · дія гравця | `dig-gravity/liquid-war` · `board-digital/quarto` |
| Умова або наслідок правила | Electronic Battleship · У Microsoft Reversi команда меню Pass передає перший хід компʼютеру або… · вбудовані агенти | `hidden-deduction/battleship` · `chess-abstract/reversi` · `program-robots/kaggle-hungry-geese` |

У каталозі слотів немає. Для обговорення можна взяти вісь «джерело вибору».

## Приклади
1. **Battleship (Морський бій)** (`hidden-deduction/battleship`) — Electronic Battleship (1977): компʼютер в коробці приймає координати з клавіатури й озвучує «hit/miss» — приклад того, що «рушій правил» відділений від поля. [Джерело](<https://en.wikipedia.org/wiki/Battleship_(game)>)
2. **Reversi / Othello (Реверсі)** (`chess-abstract/reversi`) — У Microsoft Reversi команда меню Pass передає перший хід компʼютеру або пропускає хід без легального виставлення. [Джерело](<https://en.wikipedia.org/wiki/Reversi>)
3. **Kaggle Hungry Geese** (`program-robots/kaggle-hungry-geese`) — Вбудовані агенти. [Джерело](<https://speakerdeck.com/hoxomaxwell/kaggle-hungry-geese>)
4. **Liquid War** (`dig-gravity/liquid-war`) — CPU, що «ціляє в випадкову точку ворога», — ; він же — гарний базовий суперник для порівняння з розумнішим. [Джерело](<https://en.wikipedia.org/wiki/Liquid_War>)
5. **Quarto** · **Для першого прототипу** (`board-digital/quarto`) — Запас фігур — звідси гравець обирає фігуру для суперника. [Джерело](<https://en.wikipedia.org/wiki/Quarto_(board_game)>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`ai-opponent` — Компʼютер грає за цілу сторону в покроковій грі — шахи, шашки, хрестики-нулики, реверсі: щоходу обирає один хід серед усіх дозволених.

## Непевне
—
