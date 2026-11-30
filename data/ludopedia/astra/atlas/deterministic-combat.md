---
id: deterministic-combat
written: template
kind: new
name_ua: "Бій без випадковості"
zone: entities/combat
games: 18
coin: tin
coin_seen: {"wood": 1, "tin": 4}
---
# Бій без випадковості

## Суть
Однакові позиції та параметри учасників дають однаковий результат бою. Виділи обчислення в окрему функцію, яку можна перевірити на двох заданих станах.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як визначають результат удару | Формула бою ceil(HP/(ATK−DEF)) раундів × (mATK−DEF) · Бій без випадковості · Вороги (ящірка та ін.) — атакують за патерном, без випадковості; превʼю атаки — перемикач | `roguelike/magic-tower` · `tactics/frozen-synapse` · `dig-gravity/dig-dig-boom` |

Для чернетки можна взяти вісь «як визначають результат удару».

## Приклади
1. **Tower of the Sorcerer / Magic Tower (魔塔)** (`roguelike/magic-tower`) — Формула бою ceil(HP/(ATK−DEF)) раундів × (mATK−DEF) — детермінований бій з прогнозом (одна чиста функція, ідеальна для unit-тестів). [Джерело](<https://thinkygames.com/games/tower-of-the-sorcerer/>)
2. **Frozen Synapse** (`tactics/frozen-synapse`) — Бій без випадковості. [Джерело](<https://en.wikipedia.org/wiki/Frozen_Synapse>)
3. **Dig Dig Boom** (`dig-gravity/dig-dig-boom`) — Вороги (ящірка та ін.) — атакують за патерном, без випадковості; превʼю атаки — перемикач. [Джерело](<https://store.steampowered.com/app/2026040/Dig_Dig_Boom/>)
4. **Vapormancer** (`roguelike/vapormancer`) — Детермінований бій «удари до смерті» з формулою й превʼю шкоди до бою (hp-damage + чиста функція). [Джерело](<https://hazelstorm.itch.io/vapormancer>)
5. **Magic Tower: Legion (军团魔塔)** · **Для першого прототипу** (`roguelike/magic-tower-legion`) — Покроково: бій — розрахунок за фіксованими числами, без кидків. [Джерело](<https://store.steampowered.com/app/4012830/Magic_Tower_Legion/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 4. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як визначають результат удару».

## Сусіди
`hit-chance` — Перед завданням шкоди обчисли шанс влучання та виконай одну випадкову перевірку.

## Непевне
—

## Чернетка картки
```yaml
- deterministic-combat: "🌳 Бій без випадковості ✍️ — Однакові позиції та параметри учасників дають однаковий результат бою."
```
