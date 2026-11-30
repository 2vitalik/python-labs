---
id: edge-walls
written: template
kind: new
name_ua: "Стіни на ребрах клітин"
zone: entities/legality
games: 18
coin: tin
coin_seen: {"tin": 7, "bronze": 2}
---
# Стіни на ребрах клітин

## Суть
Перешкода належить межі між двома клітинами. Звертайся до одного запису з обох боків, щоб рух у зворотному напрямку бачив ту саму стіну.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що забороняє перетин ребра | Стіни на ребрах між клітинами, а не в клітинах: модель walls[(cell, dir)], перевірка… · Прямокутна сітка (типово 6×6–10×10), стіни — на ребрах між клітинами, а не клітини-стіни · Стіни на ребрах замість клітин (4 біти на клітину, перевірка з обох боків) | `hidden-deduction/das-magische-labyrinth` · `roguelike/theseus-and-the-minotaur` · `connect-rotate/lasergoose` |

Для чернетки можна взяти вісь «що забороняє перетин ребра».

## Приклади
1. **Das magische Labyrinth (Чарівний лабіринт)** (`hidden-deduction/das-magische-labyrinth`) — Стіни на ребрах між клітинами, а не в клітинах: модель walls[(cell, dir)], перевірка переходу. [Джерело](<https://de.wikipedia.org/wiki/Das_magische_Labyrinth>)
2. **Theseus and the Minotaur (Тесей і Мінотавр)** (`roguelike/theseus-and-the-minotaur`) — Прямокутна сітка (типово 6×6–10×10), стіни — на ребрах між клітинами, а не клітини-стіни; вихід — розрив на краю поля біля однієї з клітин. [Джерело](<https://www.basovda.ru/en/misc/abbott/theseus/>)
3. **Lasergoose** (`connect-rotate/lasergoose`) — Стіни на ребрах замість клітин (4 біти на клітину, перевірка з обох боків). [Джерело](<https://ravensisle.itch.io/lasergoose>)
4. **Bubble Sort (Patrick Traynor)** (`thinky/bubble-sort`) — На ребрі нема зачиненої брами. [Джерело](<https://patrickgh3.itch.io/bubble-sort>)
5. **CodinGame: The Great Escape** · **Для першого прототипу** (`program-robots/codingame-great-escape`) — Стіна — ставиться на ребра; блокує рух; не можна перетинати іншу стіну. [Джерело](<https://www.codingame.com/multiplayer/bot-programming/great-escape>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 7 · 🥉 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що забороняє перетин ребра».

## Сусіди
`impassable-cells` — Стіна не пускає на свою клітину — хід просто не відбувається.

## Непевне
—

## Чернетка картки
```yaml
- edge-walls: "🌳 Стіни на ребрах клітин ✍️ — Перешкода належить межі між двома клітинами."
```
