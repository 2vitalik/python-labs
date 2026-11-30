---
id: time-track-turns
written: template
kind: new
name_ua: "Черга ходів за треком часу"
zone: game-logic/opponent
games: 6
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Черга ходів за треком часу

## Суть
Черга ходів за треком часу. Один описаний варіант — «Черга ходів за треком часу: ходить найзадніший». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає порядок або тривалість ходів | Черга ходів за треком часу: ходить найзадніший · Черга ходів за треком часу · Час — трек часу: маркер просувається на тригер «Time!» або коли хтось добрав останню карту колоди | `hidden-deduction/the-search-for-planet-x` · `board-digital/patchwork` · `tactics/combat-commander-europe` |

Для чернетки можна взяти вісь «що визначає порядок або тривалість ходів».

## Приклади
1. **The Search for Planet X** (`hidden-deduction/the-search-for-planet-x`) — Трек часу замість черги ходів: активний — найзадніший, тай-брейк «хто прийшов останнім, той попереду». [Джерело](<https://foxtrotgames.com/planetx/>)
2. **Patchwork (Печворк)** (`board-digital/patchwork`) — Черга ходів — за треком часу, не по колу: інтерфейс мусить явно показувати, чий хід і чому. [Джерело](<https://www.ultraboardgames.com/patchwork/game-rules.php>)
3. **Combat Commander: Europe** (`tactics/combat-commander-europe`) — Час — трек часу: маркер просувається на тригер «Time!» або коли хтось добрав останню карту колоди. [Джерело](<https://www.gmtgames.com/p-1028-combat-commander-europemed-20th-anniversary-edition.aspx>)
4. **Nova Luna** (`board-digital/nova-luna`) — Трек місяця — черга ходів. [Джерело](<https://www.ultraboardgames.com/nova-luna/game-rules.php>)
5. **Happy Home (Щасливий дім)** · **Для першого прототипу** (`board-digital/happy-home`) — Час: черга за треком — активний той, чий мейпл найзадніший; можливі два ходи поспіль. [Джерело](<https://brettjgilbert.co.uk/games/happy-home.html>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що визначає порядок або тривалість ходів».

## Сусіди
`speed-turn-order` — Черга ходів юнітів за швидкістю.

## Непевне
—

## Чернетка картки
```yaml
- time-track-turns: "🌳 Черга ходів за треком часу ✍️ — Черга ходів за треком часу."
```
