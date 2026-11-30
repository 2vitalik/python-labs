---
id: movement-points
written: template
kind: new
name_ua: "Очки руху на хід"
zone: entities/move
games: 7
coin: wood
coin_seen: {"wood": 1, "tin": 1, "bronze": 1}
---
# Очки руху на хід

## Суть
Очки руху на хід. Один описаний варіант — «ліс/гора зупиняють, дорога прискорює». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що задає довжину переміщення | Кожен юніт має очки руху (MP) · ліс/гора зупиняють, дорога прискорює · Move клітин + обмеження Jump | `tactics/civilization` · `tactics/polytopia` · `tactics/final-fantasy-tactics` |

Для чернетки можна взяти вісь «що задає довжину переміщення».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Кожен юніт має очки руху (MP); клітини мають вартість входу; дороги й залізниці (у Civ I — необмежений рух по залізниці) зменшують вартість. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **The Battle of Polytopia** (`tactics/polytopia`) — Ліс/гора зупиняють, дорога прискорює. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_of_Polytopia>)
3. **Final Fantasy Tactics** (`tactics/final-fantasy-tactics`) — Шлях ≤ Move клітин і кожен крок по висоті ≤ Jump. [Джерело](<https://en.wikipedia.org/wiki/Final_Fantasy_Tactics>)
4. **Dofus (бойова система)** (`tactics/dofus`) — Кожен має очки дії (ОД/PA) на закляття й удари і очки руху (ОР/PM) на кроки — окремі бюджети, що щоходу відновлюються. [Джерело](<https://en.wikipedia.org/wiki/Dofus>)
5. **The Battle for Wesnoth (Битва за Веснот)** · **Для першого прототипу** (`tactics/battle-for-wesnoth`) — Очки руху з ціною клітини. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_for_Wesnoth>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що задає довжину переміщення».

## Сусіди
`terrain-move-cost` — Кожен крок списує вартість входу на місцевість.

## Непевне
—

## Чернетка картки
```yaml
- movement-points: "☘️ Очки руху на хід ✍️ — Очки руху з ціною клітини."
```
