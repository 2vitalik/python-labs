---
id: place-bridge
written: template
kind: new
name_ua: "Міст над прірвою"
zone: entities/interact
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Міст над прірвою

## Суть
Міст над прірвою. Один описаний варіант — «тут будівник сходинками, 12 цеглин». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | тут будівник сходинками, 12 цеглин · кубик у розрив · Міст над прірвою | `dig-gravity/lemmings` · `thinky/ilomilo` · `grid-platformer/toki-tori` |

Для чернетки можна взяти вісь «який стан має клітина після взаємодії».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Тут будівник сходинками, 12 цеглин. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **ilomilo** (`thinky/ilomilo`) — Кубик у розрив. [Джерело](<https://en.wikipedia.org/wiki/Ilomilo>)
3. **Toki Tori** (`grid-platformer/toki-tori`) — Міст над прірвою. [Джерело](<https://en.wikipedia.org/wiki/Toki_Tori>)
4. **Lemmings 2: The Tribes** (`dig-gravity/lemmings-2-the-tribes`) — Клей, який розливає Glue Pourer, тече до краю платформи і застигає, утворюючи міст. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_2:_The_Tribes>)
5. **Starquake** · **Для першого прототипу** (`grid-platformer/starquake`) — BLOB несе до 4 предметів у черзі FIFO (першим узяв — першим віддаси), будує під собою мости, що швидко розсипаються, літає на ховер-падах (які сідають лише в доках) і міняє предмети в пірамідах Хеопса. [Джерело](<https://en.wikipedia.org/wiki/Starquake_(video_game)>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`bridge-cell` — Клітина-міст з двома каналами.

## Непевне
—

## Чернетка картки
```yaml
- place-bridge: "🌳 Міст над прірвою ✍️ — Міст над прірвою."
```
