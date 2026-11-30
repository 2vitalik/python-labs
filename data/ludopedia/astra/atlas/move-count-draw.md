---
id: move-count-draw
written: template
kind: new
name_ua: "Правило N ходів"
zone: game-logic/constraints
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Правило N ходів

## Суть
Правило N ходів. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що саме обмежено та як це рахується | лише дамками · Правило N ходів · Пішак Nemesis | `chess-abstract/checkers` · `chess-abstract/chess` · `chess-abstract/chess-2-sequel` |

Для чернетки можна взяти вісь «що саме обмежено та як це рахується».

## Приклади
1. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Лише дамками. [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
2. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Правило N ходів. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
3. **Chess 2: The Sequel (Sirlin's Chess)** (`chess-abstract/chess-2-sequel`) — Пішак Nemesis — звичайний хід (без подвійного кроку) або «nemesis move» — на 1 у бік ворожого короля (у межах прямокутника пішак–король, можна й назад); бʼє лише навскоси вперед. [Джерело](<https://en.wikipedia.org/wiki/Chess_2:_The_Sequel>)
4. **Rollerball (шаховий варіант)** (`chess-abstract/rollerball-chess`) — На 1 прямо вперед своїм кільцем або на 1 по діагоналі вперед на будь-яке кільце» → ТО move(pawn, to); взяття — тими самими кроками; назад і вбік не ходить. [Джерело](<https://en.wikipedia.org/wiki/Rollerball_(chess_variant)>)
5. **Шахи з серіями ходів (Marseillais, Progressive)** · **Для першого прототипу** (`chess-abstract/multi-move-chess`) — Звичайні шахові фігури й дошка, але хід сторони — серія ходів. [Джерело](<https://en.wikipedia.org/wiki/Marseillais_chess>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`piece-move-patterns` — Кожна фігура ходить за своїм візерунком: кінь буквою Г через фігури, тура й слон по лінії до першої перешкоди, пішак уперед.

## Непевне
—

## Чернетка картки
```yaml
- move-count-draw: "☘️ Правило N ходів ✍️ — Правило N ходів."
```
