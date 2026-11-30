---
id: terrain-move-cost
written: template
kind: new
name_ua: "Режим руху × місцевість"
zone: entities/move
games: 17
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Режим руху × місцевість

## Суть
Кожен крок списує вартість входу на місцевість. Маршрут можливий, доки вистачає бюджету руху, тому дві дороги однакової довжини можуть мати різну ціну.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як тип місцевості змінює ціну кроку | MP і вартість клітин · Економіка — у будівлях: піхота захоплює міста за кілька ходів, кожна власна будівля дає… · Режим руху × місцевість | `tactics/civilization` · `tactics/advance-wars` · `roguelike/gearhead` |

Для чернетки можна взяти вісь «як тип місцевості змінює ціну кроку».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — MP і вартість клітин. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **Advance Wars** (`tactics/advance-wars`) — Економіка — у будівлях: піхота захоплює міста за кілька ходів, кожна власна будівля дає 1000 G на хід, а заводи/аеропорти/порти виробляють нові юніти. [Джерело](<https://en.wikipedia.org/wiki/Advance_Wars>)
3. **GearHead (GearHead: Arena)** (`roguelike/gearhead`) — Режим руху × місцевість. [Джерело](<https://www.roguebasin.com/index.php/GearHead>)
4. **Feed All Monsters** (`connect-rotate/feed-all-monsters`) — Бруд. [Джерело](<https://store.steampowered.com/app/1597720/Feed_All_Monsters/>)
5. **Rondo of Swords** · **Для першого прототипу** (`tactics/rondo-of-swords`) — Юніт гравця — маршрут у межах Move; бʼє кожного ворога на шляху. [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як тип місцевості змінює ціну кроку».

## Сусіди
`action-points` — На початку ходу дай учаснику запас очок дій.

## Непевне
—

## Чернетка картки
```yaml
- terrain-move-cost: "🌳 Режим руху × місцевість ✍️ — Кожен крок списує вартість входу на місцевість."
```
