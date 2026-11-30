---
id: reverse-td
written: template
kind: new
name_ua: "Реверс-TD: атака проти готової оборони"
zone: game-logic/opponent
games: 5
coin: silver
coin_seen: {"silver": 1}
---
# Реверс-TD: атака проти готової оборони

## Суть
Реверс-TD: атака проти готової оборони. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як надіслана перешкода змінює поле суперника | Герой (Monk, Bard, Hoplite, Nomad, Druidess, Mamluk, Knight, Ice Wizard, Hunter, Wizard…) · Турель — атакує авантюриста з-поза шляху · Ворог випускає загони випадковими дорогами; міста обороняють дороги, на яких стоять | `tower-lanes/legend-of-keepers` · `tower-lanes/maze-keeper` · `tower-lanes/necronator-dead-wrong` |

Для чернетки можна взяти вісь «як надіслана перешкода змінює поле суперника».

## Приклади
1. **Legend of Keepers** (`tower-lanes/legend-of-keepers`) — Герой (Monk, Bard, Hoplite, Nomad, Druidess, Mamluk, Knight, Ice Wizard, Hunter, Wizard…) — атакує позиції монстрів; тікає при моралі 0. [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)
2. **Maze Keeper** (`tower-lanes/maze-keeper`) — Турель — атакує авантюриста з-поза шляху. [Джерело](<https://store.steampowered.com/app/2940990/Maze_Keeper/>)
3. **Necronator: Dead Wrong** (`tower-lanes/necronator-dead-wrong`) — Ворог випускає загони випадковими дорогами; міста обороняють дороги, на яких стоять. [Джерело](<https://store.steampowered.com/app/1144970/Necronator_Dead_Wrong/>)
4. **Plants vs. Zombies: Vasebreaker і I, Zombie (режим Puzzle)** (`tower-lanes/pvz-puzzle-modes`) — Реверс-TD: атака проти готової оборони. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
5. **Anomaly: Warzone Earth** · **Для першого прототипу** (`tower-lanes/anomaly-warzone-earth`) — Перезаряд готовий. [Джерело](<https://en.wikipedia.org/wiki/Anomaly:_Warzone_Earth>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`speed-turn-order` — Черга ходів юнітів за швидкістю.

## Непевне
—

## Чернетка картки
```yaml
- reverse-td: "🥈 Реверс-TD: атака проти готової оборони ✍️ — Реверс-TD: атака проти готової оборони."
```
