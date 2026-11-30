---
id: piston-extend
written: template
kind: new
name_ua: "Висування поршня"
zone: entities/move
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Висування поршня

## Суть
Висування поршня. Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що зміщується при дії механізму | Поршень — за сигналом висуває плече й штовхає (1 тік), втягується (1 тік) · Витягнутий втягнутий поршень → set_state(piston, extended), set_state(piston, cold) · Прес і поршні за кнопками, що розчавлюють | `program-robots/warp-factory` · `push-slide/maxwells-puzzling-demon` · `grid-platformer/amazoo` |

Для чернетки можна взяти вісь «що зміщується при дії механізму».

## Приклади
1. **Warp Factory** (`program-robots/warp-factory`) — Поршень — за сигналом висуває плече й штовхає (1 тік), втягується (1 тік). [Джерело](<https://store.steampowered.com/app/1601860/Warp_Factory/>)
2. **Maxwell's puzzling demon** (`push-slide/maxwells-puzzling-demon`) — Витягнутий втягнутий поршень → set_state(piston, extended), set_state(piston, cold). [Джерело](<https://store.steampowered.com/app/2770160/>)
3. **AmaZoo** (`grid-platformer/amazoo`) — Прес і поршні за кнопками, що розчавлюють. [Джерело](<https://store.steampowered.com/app/3066360/AmaZoo/>)
4. **Opus Magnum** (`program-robots/opus-magnum`) — Поршнева рука — extend/retract змінює довжину. [Джерело](<https://en.wikipedia.org/wiki/Opus_Magnum_(video_game)>)
5. **Kaizen: A Factory Story** · **Для першого прототипу** (`program-robots/kaizen-a-factory-story`) — Рука-маніпулятор — висувається/втягується вздовж осі, штовхає або тягне деталь; не обертається. [Джерело](<https://en.wikipedia.org/wiki/Kaizen:_A_Factory_Story>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-climb-1` — Підйом на перешкоду висотою 1.

## Непевне
—

## Чернетка картки
```yaml
- piston-extend: "🌳 Висування поршня ✍️ — Висування поршня."
```
