---
id: solo-rank-table
written: template
kind: new
name_ua: "Звання за діапазоном очок у соло"
zone: interface/results
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Звання за діапазоном очок у соло

## Суть
Звання за діапазоном очок у соло. Один описаний варіант — «): Petit 50+ … 100+, Grande 110+ … 185+ (6 щаблів, «Too good for Tucana» — вершина)». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані спроби доступні після завершення | ): Petit 50+ … 100+, Grande 110+ … 185+ (6 щаблів, «Too good for Tucana» — вершина) · Звання за діапазоном очок у соло · Соло-режим з таблицею рангів (solo-rank-table) | `board-digital/trails-of-tucana` · `board-digital/fits` · `board-digital/dragon-castle` |

Для чернетки можна взяти вісь «які дані спроби доступні після завершення».

## Приклади
1. **Trails of Tucana** (`board-digital/trails-of-tucana`) — Соло з таблицею досягнень (+solo-rank-table): Petit 50+ … 100+, Grande 110+ … 185+ (6 щаблів, «Too good for Tucana» — вершина). [Джерело](<https://www.ultraboardgames.com/trails-of-tucana/game-rules.php>)
2. **FITS** (`board-digital/fits`) — Звання за діапазоном очок у соло. [Джерело](<https://en.wikipedia.org/wiki/FITS_(board_game)>)
3. **Dragon Castle** (`board-digital/dragon-castle`) — Соло-режим з таблицею рангів (solo-rank-table). [Джерело](<https://www.ultraboardgames.com/dragon-castle/game-rules.php>)
4. **Next Station: London** (`board-digital/next-station-london`) — Титул за діапазоном очок у соло. [Джерело](<https://rulespal.com/next-station-london/rulebook>)
5. **Harmonies** · **Для першого прототипу** (`board-digital/harmonies`) — Соло з рейтингом «сонць» (rank-tiers) залежно від очок, боку поля й духу. [Джерело](<https://www.libellud.com/game/harmonies/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`streak-stats` — Streak, розподіл спроб.

## Непевне
—

## Чернетка картки
```yaml
- solo-rank-table: "☘️ Звання за діапазоном очок у соло ✍️ — Звання за діапазоном очок у соло."
```
