---
id: reaction-attack
written: template
kind: new
name_ua: "Ворог бʼє у відповідь на дію гравця"
zone: entities/combat
games: 6
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Ворог бʼє у відповідь на дію гравця

## Суть
Ворог бʼє у відповідь на дію гравця. Один описаний варіант — «тут 360° і лише для ШІ». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка дія суперника запускає відповідь | Ворог бʼє у відповідь на дію гравця · тут 360° і лише для ШІ · Атака-реакція | `tactics/fights-in-tight-spaces` · `tactics/hard-west` · `tactics/battle-brothers` |

Для чернетки можна взяти вісь «яка дія суперника запускає відповідь».

## Приклади
1. **Fights in Tight Spaces** (`tactics/fights-in-tight-spaces`) — Карта контратаки (counter) — стійка: удар у відповідь на кожну дію ворога, що атакує агента. [Джерело](<https://steamah.com/fights-in-tight-spaces-tips-tricks-core-mechanics/>)
2. **Hard West** (`tactics/hard-west`) — Тут 360° і лише для ШІ. [Джерело](<https://en.wikipedia.org/wiki/Hard_West>)
3. **Battle Brothers** (`tactics/battle-brothers`) — Атака-реакція. [Джерело](<https://en.wikipedia.org/wiki/Battle_Brothers>)
4. **Rondo of Swords** (`tactics/rondo-of-swords`) — Удар по кожному ворогу на маршруті + обрив маршруту контратакою з шансом за кутом. [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)
5. **Mario + Rabbids Kingdom Battle** · **Для першого прототипу** (`tactics/mario-rabbids-kingdom-battle`) — Повна інформація: видно рух і зону атаки ворога при наведенні; шанс влучання показано перед пострілом. [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яка дія суперника запускає відповідь».

## Сусіди
`line-of-sight-attack` — Ворог стріляє чи бʼє, щойно ціль опинилась з ним на одному ряду чи стовпці і між ними нема перешкод (лучник у Hoplite, Медуза в Lolo, горохострел у PvZ).

## Непевне
—

## Чернетка картки
```yaml
- reaction-attack: "🌳 Ворог бʼє у відповідь на дію гравця ✍️ — Ворог бʼє у відповідь на дію гравця."
```
