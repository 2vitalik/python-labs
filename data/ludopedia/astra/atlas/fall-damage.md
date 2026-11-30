---
id: fall-damage
written: template
kind: new
name_ua: "Шкода від падіння"
zone: entities/state
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Шкода від падіння

## Суть
Шкода від падіння. Один описаний варіант — «Шкода від висоти падіння». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якої умови контакт завдає шкоди | Шкода від висоти падіння · Висота падіння (для шкоди) · Шкода від падіння | `dig-gravity/steamworld-dig` · `roguelike/deep-rune` · `dig-gravity/motherload` |

Для чернетки можна взяти вісь «за якої умови контакт завдає шкоди».

## Приклади
1. **SteamWorld Dig** (`dig-gravity/steamworld-dig`) — Шкода від висоти падіння, амортизатори скасовують. [Джерело](<https://store.steampowered.com/app/252410/SteamWorld_Dig/>)
2. **Deep Rune** (`roguelike/deep-rune`) — Висота падіння (для шкоди). [Джерело](<https://store.steampowered.com/app/1631780/Deep_Rune/>)
3. **Motherload** (`dig-gravity/motherload`) — Шкода від падіння за швидкістю приземлення. [Джерело](<https://store.steampowered.com/app/269110/Super_Motherload/>)
4. **Infiniminer** (`dig-gravity/infiniminer`) — Швидкість падіння ≥ смертельної. [Джерело](<https://en.wikipedia.org/wiki/Infiniminer>)
5. **Spelunky** · **Для першого прототипу** (`dig-gravity/spelunky`) — Приземлення після падіння (повтор: SteamWorld Dig, Motherload). [Джерело](<https://tinysubversions.com/spelunkyGen/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`hp-damage` — Замість миттєвої смерті.

## Непевне
—

## Чернетка картки
```yaml
- fall-damage: "🌳 Шкода від падіння ✍️ — Шкода від падіння."
```
