---
id: repetition-draw
written: template
kind: catalog
name_ua: "Нічия повторенням позиції"
zone: game-logic/opponent
games: 24
coin: tin
coin_seen: {"silver": 2}
---
# Нічия повторенням позиції

## Суть
Партія закінчується нічиєю, коли та сама позиція повторилась утретє: гра памʼятає історію позицій і звіряє з нею кожну нову (шахи; у го так ловлять ко — хід, що повторює позицію, заборонено). Правило 50 ходів без взяття — лише разом із повтором, саме по собі не рахується.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка позиція чи дія змінює права учасників | тут n=4 і вічний шах · тут повторення може бути і поразкою · Нічия повторенням | `chess-abstract/shogi` · `chess-abstract/xiangqi` · `connect-rotate/khet` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка позиція чи дія змінює права учасників».

## Приклади
1. **Shogi (Сьоґі, японські шахи)** (`chess-abstract/shogi`) — КОЛИ repetition(position + hands + side_to_move, 4) → ТО draw (у профі — перегравання зі зміною кольорів); ЯКЩО повторення — вічний шах → ТО lose того, хто шахує. [Джерело](<https://en.wikipedia.org/wiki/Shogi>)
2. **Xiangqi (Сянці, китайські шахи)** (`chess-abstract/xiangqi`) — Тут повторення може бути і поразкою. [Джерело](<https://en.wikipedia.org/wiki/Xiangqi>)
3. **Khet (Deflexion, Laser Chess)** (`connect-rotate/khet`) — Трикратний повтор як нічия. [Джерело](<https://en.wikipedia.org/wiki/Khet_(game)>)
4. **Phantom Go** (`hidden-deduction/phantom-go`) — Суперко. [Джерело](<https://www.chessprogramming.org/Phantom_Go>)
5. **Великі шогі — Chu shogi і Tenjiku shogi (Чу-шогі, Тендзіку-шогі)** · **Для першого прототипу** (`chess-abstract/large-shogi-variants`) — Інакше draw. На Lishogi четверта поява тієї самої позиції дає нічию. [Джерело](<https://en.wikipedia.org/wiki/Chu_shogi>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥈 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`move-timer` — Кожна сторона має свій час на хід (або на всю партію).

## Непевне
—
