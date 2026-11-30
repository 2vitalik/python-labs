---
id: equipment-durability
written: template
kind: new
name_ua: "Зношення зброї та спорядження"
zone: entities/state
games: 12
coin: wood
coin_seen: {"wood": 5, "tin": 2}
---
# Зношення зброї та спорядження

## Суть
Зношення зброї та спорядження. Один описаний варіант — «Знос і ремонт з падінням максимуму». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінює стан спорядження | Знос і ремонт з падінням максимуму · Інструмент на N застосувань, кінець — кінець забігу · Інструмент на N використань | `roguelike/quasimorph` · `dig-gravity/pocket-mine` · `maze-arcade/the-tower-of-druaga` |

Для чернетки можна взяти вісь «що змінює стан спорядження».

## Приклади
1. **Quasimorph** (`roguelike/quasimorph`) — Знос і ремонт з падінням максимуму. [Джерело](<https://store.steampowered.com/app/2059170/Quasimorph/>)
2. **Pocket Mine** (`dig-gravity/pocket-mine`) — Інструмент на N застосувань, кінець — кінець забігу. [Джерело](<https://www.148apps.com/reviews/pocket-review/>)
3. **The Tower of Druaga** (`maze-arcade/the-tower-of-druaga`) — Інструмент на N використань. [Джерело](<https://en.wikipedia.org/wiki/The_Tower_of_Druaga>)
4. **Fire Emblem (GBA, The Blazing Blade як база)** (`tactics/fire-emblem`) — Міцність зброї. [Джерело](<https://en.wikipedia.org/wiki/Fire_Emblem:_The_Blazing_Blade>)
5. **Paper Mario: The Origami King — бойова кільцева сітка** · **Для першого прототипу** (`push-slide/paper-mario-the-origami-king`) — Action Panel (бос) — зупинка: вибір зброї чи предмета для атаки. [Джерело](<https://www.mariowiki.com/Paper_Mario:_The_Origami_King>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 5 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що змінює стан спорядження».

## Сусіди
`equipment-slots` — Лялька-слоти за типом предмета.

## Непевне
—

## Чернетка картки
```yaml
- equipment-durability: "☘️ Зношення зброї та спорядження ✍️ — Зношення зброї та спорядження."
```
