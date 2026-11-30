---
id: friendly-fire
written: template
kind: new
name_ua: "Атака бʼє і своїх"
zone: entities/combat
games: 19
coin: wood
coin_seen: {"wood": 7, "tin": 1}
---
# Атака бʼє і своїх

## Суть
У правилах атаки задай, чи може ефект зачепити союзника. Для удару по області перевіряй належність кожної фігури, що потрапила під нього.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли атака зачіпає союзника | Гравці можуть уразити одне одного · Атака ворога зачіпає союзника · Friendly fire від області удару | `maze-arcade/wizard-of-wor` · `roguelike/shogun-showdown` · `build-sim/boom-beach` |

Для чернетки можна взяти вісь «коли атака зачіпає союзника».

## Приклади
1. **Wizard of Wor** (`maze-arcade/wizard-of-wor`) — Гравці можуть уразити одне одного. [Джерело](<https://en.wikipedia.org/wiki/Wizard_of_Wor>)
2. **Shogun Showdown** (`roguelike/shogun-showdown`) — Атака ворога зачіпає союзника. [Джерело](<https://en.wikipedia.org/wiki/Shogun_Showdown>)
3. **Boom Beach** (`build-sim/boom-beach`) — Friendly fire від області удару. [Джерело](<https://en.wikipedia.org/wiki/Boom_Beach>)
4. **Fights in Tight Spaces** (`tactics/fights-in-tight-spaces`) — Повалений ворог (throw): не блокує, не ціль, встаючи ранить того, хто на ньому. [Джерело](<https://steamah.com/fights-in-tight-spaces-tips-tricks-core-mechanics/>)
5. **Rebelstar / Laser Squad** · **Для першого прототипу** (`tactics/laser-squad`) — Хід перехоплено: власник u стріляє залишком AP, END FIRE повертає хід. [Джерело](<https://en.wikipedia.org/wiki/Laser_Squad>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 7 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «коли атака зачіпає союзника».

## Сусіди
`hp-damage` — Замість миттєвої смерті.

## Непевне
—

## Чернетка картки
```yaml
- friendly-fire: "☘️ Атака бʼє і своїх ✍️ — У правилах атаки задай, чи може ефект зачепити союзника."
```
