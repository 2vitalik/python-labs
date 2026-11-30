---
id: deployment-phase
written: template
kind: new
name_ua: "Розстановка загону перед боєм"
zone: game-logic/opponent
games: 10
coin: tin
coin_seen: {"wood": 1, "tin": 2}
---
# Розстановка загону перед боєм

## Суть
Розстановка загону перед боєм. Один описаний варіант — «розстановка з обмеженнями». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що розміщують або обирають перед початком | розстановка з обмеженнями · є, tactics · Фаза розстановки в кожному раунді | `tactics/blood-bowl` · `tower-lanes/mechabellum` · `tactics/sunken-stones` |

Для чернетки можна взяти вісь «що розміщують або обирають перед початком».

## Приклади
1. **Blood Bowl** (`tactics/blood-bowl`) — Лінія сутички, wide zones — обмеження розстановки (≥3 на лінії, ≤2 у кожній бічній). [Джерело](<https://en.wikipedia.org/wiki/Blood_Bowl>)
2. **Mechabellum** (`tower-lanes/mechabellum`) — Є, tactics. [Джерело](<https://store.steampowered.com/app/669330/Mechabellum/>)
3. **Sunken Stones** (`tactics/sunken-stones`) — Фаза розстановки в кожному раунді. [Джерело](<https://store.steampowered.com/app/2601810/Sunken_Stones/>)
4. **Final Fantasy Tactics** (`tactics/final-fantasy-tactics`) — Розстановка загону перед боєм. [Джерело](<https://en.wikipedia.org/wiki/Final_Fantasy_Tactics>)
5. **Zero Orders Tactics** · **Для першого прототипу** (`tactics/zero-orders-tactics`) — Перед першим ходом — фаза розстановки (девлог 0.330). [Джерело](<https://store.steampowered.com/app/1877650/Zero_Orders_Tactics/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що розміщують або обирають перед початком».

## Сусіди
`placement-phase` — Окрема фаза розстановки фігур.

## Непевне
—

## Чернетка картки
```yaml
- deployment-phase: "🌳 Розстановка загону перед боєм ✍️ — Розстановка загону перед боєм."
```
