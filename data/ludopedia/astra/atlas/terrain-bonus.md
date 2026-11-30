---
id: terrain-bonus
written: template
kind: new
name_ua: "Бонус від клітини"
zone: entities/combat
games: 9
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Бонус від клітини

## Суть
Бонус від клітини. Один описаний варіант — «Бонус захисту/ухилу від клітини». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості беруть для вибору наслідку | Бонус захисту/ухилу від клітини · Будівлі дають бонуси від сусідньої місцевості й вербують загони · захист від терену | `tactics/fire-emblem` · `falling-match/drop-duchy` · `tactics/langrisser` |

Для чернетки можна взяти вісь «які властивості беруть для вибору наслідку».

## Приклади
1. **Fire Emblem (GBA, The Blazing Blade як база)** (`tactics/fire-emblem`) — Бонус захисту/ухилу від клітини. [Джерело](<https://en.wikipedia.org/wiki/Fire_Emblem:_The_Blazing_Blade>)
2. **Drop Duchy** (`falling-match/drop-duchy`) — Будівлі дають бонуси від сусідньої місцевості й вербують загони; наприкінці раунду, де є вороги, гравець сам зводить свої загони з ворожими в бій. [Джерело](<https://store.steampowered.com/app/2525310/>)
3. **Langrisser** (`tactics/langrisser`) — Захист від терену. [Джерело](<https://en.wikipedia.org/wiki/Langrisser>)
4. **Shining Force** (`tactics/shining-force`) — Спільна з AW/FE. [Джерело](<https://en.wikipedia.org/wiki/Shining_Force>)
5. **Archon: The Light and the Dark** · **Для першого прототипу** (`tactics/archon`) — Бонус від клітини. [Джерело](<https://en.wikipedia.org/wiki/Archon:_The_Light_and_the_Dark>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які властивості беруть для вибору наслідку».

## Сусіди
`height-attack-bonus` — Бонус атаки згори.

## Непевне
—

## Чернетка картки
```yaml
- terrain-bonus: "☘️ Бонус від клітини ✍️ — Бонус від клітини."
```
