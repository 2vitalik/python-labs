---
id: initiative-roll
written: template
kind: new
name_ua: "Кидок на ініціативу щораунду"
zone: game-logic/opponent
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Кидок на ініціативу щораунду

## Суть
Кидок на ініціативу щораунду. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає порядок або тривалість ходів | Кидок на ініціативу щораунду · Ініціатива Speed + кидок щораунду · Кубик ініціативи — більший ходить першим; сума обох — очки призову | `tactics/heroscape` · `tower-lanes/darkest-dungeon` · `tactics/dreamblade` |

Для чернетки можна взяти вісь «що визначає порядок або тривалість ходів».

## Приклади
1. **Heroscape** (`tactics/heroscape`) — Кидок на ініціативу щораунду. [Джерело](<https://en.wikipedia.org/wiki/Heroscape>)
2. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Ініціатива Speed + кидок щораунду. [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
3. **Dreamblade** (`tactics/dreamblade`) — Кубик ініціативи — більший ходить першим; сума обох — очки призову. [Джерело](<https://en.wikipedia.org/wiki/Dreamblade>)
4. **Tannhäuser** (`tactics/tannhauser`) — Пул d10 проти поточного значення суперника + Shock Roll, що скасовує влучання, (дві фази кидка, натуральні 10/1). [Джерело](<https://en.wikipedia.org/wiki/Tannh%C3%A4user_(board_game)>)
5. **HeroClix** · **Для першого прототипу** (`tactics/heroclix`) — Кинути кубики як ефект (2d6 атаки, breakaway d6, тайбрейк). [Джерело](<https://en.wikipedia.org/wiki/HeroClix>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`initiative-order` — Черга ходів за ініціативою.

## Непевне
—

## Чернетка картки
```yaml
- initiative-roll: "☘️ Кидок на ініціативу щораунду ✍️ — Кидок на ініціативу щораунду."
```
