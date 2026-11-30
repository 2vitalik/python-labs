---
id: armor-by-facing
written: template
kind: new
name_ua: "Броня за стороною удару"
zone: entities/combat
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Броня за стороною удару

## Суть
Броня за стороною удару. Один описаний варіант — «Броня залежить від сторони удару». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| З якого боку атака змінює результат | Броня залежить від сторони удару · Атака прийшла з боку (фронт / бік / тил) · Броня за стороною удару | `tactics/laser-squad` · `tower-lanes/eye-of-judgment` · `tactics/steel-panthers` |

Для чернетки можна взяти вісь «з якого боку атака змінює результат».

## Приклади
1. **Rebelstar / Laser Squad** (`tactics/laser-squad`) — Броня залежить від сторони удару. [Джерело](<https://en.wikipedia.org/wiki/Laser_Squad>)
2. **The Eye of Judgment** (`tower-lanes/eye-of-judgment`) — Атака прийшла з боку (фронт / бік / тил). [Джерело](<https://en.wikipedia.org/wiki/The_Eye_of_Judgment>)
3. **Steel Panthers** (`tactics/steel-panthers`) — Броня за стороною + поворот ворожого танка до загрози ближче 2 гексів (кут між напрямком і вектором удару на гексах). [Джерело](<https://en.wikipedia.org/wiki/Steel_Panthers>)
4. **Conflict of Heroes** (`tactics/conflict-of-heroes`) — Фронтальна/флангова DR. [Джерело](<https://store.steampowered.com/app/510320>)
5. **Dynasty Tactics** · **Для першого прототипу** (`tactics/dynasty-tactics`) — Вибір напрямку після руху як частина ходу (захист і змога підтримати). [Джерело](<https://en.wikipedia.org/wiki/Dynasty_Tactics>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`facing-hit-bonus` — Удар у фланг/тил.

## Непевне
—

## Чернетка картки
```yaml
- armor-by-facing: "☘️ Броня за стороною удару ✍️ — Броня за стороною удару."
```
