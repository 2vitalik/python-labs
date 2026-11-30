---
id: speed-turn-order
written: template
kind: new
name_ua: "Черга ходів юнітів за швидкістю"
zone: game-logic/opponent
games: 5
coin: bronze
coin_seen: {"bronze": 2}
---
# Черга ходів юнітів за швидкістю

## Суть
Черга ходів юнітів за швидкістю. Один описаний варіант — «Очки руху й швидкість визначають, хто ходить». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає порядок або тривалість ходів | Очки руху й швидкість визначають, хто ходить · Черга ходів юнітів за швидкістю · Хід — покроковий по раундах: кожен живий учасник ходить раз за раунд у порядку ініціативи | `roguelike/cataclysm-dark-days-ahead` · `tactics/triangle-strategy` · `tower-lanes/darkest-dungeon` |

Для чернетки можна взяти вісь «що визначає порядок або тривалість ходів».

## Приклади
1. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Очки руху й швидкість визначають, хто ходить. [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
2. **Triangle Strategy** (`tactics/triangle-strategy`) — Черга ходів юнітів за швидкістю. [Джерело](<https://en.wikipedia.org/wiki/Triangle_Strategy>)
3. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Хід — покроковий по раундах: кожен живий учасник ходить раз за раунд у порядку ініціативи (Speed + випадковий кидок, за LP — автор «не на 100 % певен»). [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
4. **Heroes of Might and Magic III (Герої меча і магії III)** (`tactics/heroes-of-might-and-magic-3`) — Черга дій за швидкістю + Wait (у зворотному порядку) + Defend. [Джерело](<https://en.wikipedia.org/wiki/Heroes_of_Might_and_Magic_III>)
5. **Legend of Keepers** · **Для першого прототипу** (`tower-lanes/legend-of-keepers`) — Бій «3 на 3» з позиціями перед/центр/тил і вміннями, що бʼють позицію чи всіх; черга за швидкістю. [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`initiative-order` — Черга ходів за ініціативою.

## Непевне
—

## Чернетка картки
```yaml
- speed-turn-order: "🥉 Черга ходів юнітів за швидкістю ✍️ — Черга ходів юнітів за швидкістю."
```
