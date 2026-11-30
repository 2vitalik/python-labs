---
id: junction-toggle
written: template
kind: new
name_ua: "Стрілка з двома гілками"
zone: entities/state
games: 10
coin: tin
coin_seen: {"tin": 4}
---
# Стрілка з двома гілками

## Суть
Стрілка з двома гілками. Один описаний варіант — «Стрілка, що перемикається після проїзду». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як дія змінює напрямок потоку | Стрілка, що перемикається після проїзду · Перемкнути гілку стрілки після проїзду (alternating) · Між боями — карта забігу в дусі Slay the Spire: нові карти, апгрейди з двома гілками, реліквії,… | `connect-rotate/trainyard` · `program-robots/upalu-mundi` · `tower-lanes/necronator-dead-wrong` |

Для чернетки можна взяти вісь «як дія змінює напрямок потоку».

## Приклади
1. **Trainyard** (`connect-rotate/trainyard`) — Стрілка, що перемикається після кожного поїзда: клітина зі станом і двома гілками. [Джерело](<https://trainyard.ca/>)
2. **Upalu Mundi** (`program-robots/upalu-mundi`) — Перемкнути гілку стрілки після проїзду (alternating). [Джерело](<https://store.steampowered.com/app/3623200/Upalu_Mundi/>)
3. **Necronator: Dead Wrong** (`tower-lanes/necronator-dead-wrong`) — Між боями — карта забігу в дусі Slay the Spire: нові карти, апгрейди з двома гілками, реліквії, табори, крамниці, бос. [Джерело](<https://store.steampowered.com/app/1144970/Necronator_Dead_Wrong/>)
4. **Marvin's Maze** (`maze-arcade/marvins-maze`) — Є пропозиція. [Джерело](<https://en.wikipedia.org/wiki/Marvin%27s_Maze>)
5. **GraviTrax (+ THE GAME)** · **Для першого прототипу** (`connect-rotate/gravitrax`) — Перехрестя (Junction) — кулька йде прямо, шляхи не взаємодіють. [Джерело](<https://de.wikipedia.org/wiki/GraviTrax>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`toggle-spikes` — Шипи, що циклічно висуваються.

## Непевне
—

## Чернетка картки
```yaml
- junction-toggle: "🌳 Стрілка з двома гілками ✍️ — Стрілка з двома гілками."
```
