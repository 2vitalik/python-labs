---
id: loadout-select
written: template
kind: new
name_ua: "Лоадаут перед рівнем"
zone: game-logic/economy
games: 9
coin: wood
coin_seen: {"wood": 1, "bronze": 1}
---
# Лоадаут перед рівнем

## Суть
Лоадаут перед рівнем. Один описаний варіант — «Вибір набору перед рівнем». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які поліпшення доступні в момент вибору | Вибір набору перед рівнем · Лоадаут перед рівнем · Level-select | `tower-lanes/plants-vs-zombies` · `tower-lanes/orcs-must-die` · `tower-lanes/arknights` |

Для чернетки можна взяти вісь «які поліпшення доступні в момент вибору».

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Вибір набору юнітів перед рівнем із превʼю ворогів. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Orcs Must Die!** (`tower-lanes/orcs-must-die`) — Лоадаут перед рівнем. [Джерело](<https://en.wikipedia.org/wiki/Orcs_Must_Die!>)
3. **Arknights** (`tower-lanes/arknights`) — Level-select (етапи розділу, зірки) → +window:loadout-select (вибір загону з 12 операторів + підтримка друга) → game-screen. [Джерело](<https://en.wikipedia.org/wiki/Arknights>)
4. **Random Dice (+ Rush Royale)** (`tower-lanes/random-dice`) — Loadout-select (⏳): колода з 5 видів, кілька збережених колод; рівень класу кожного кубика. [Джерело](<https://en.wikipedia.org/wiki/Rush_Royale>)
5. **Unstoppable Gorg** · **Для першого прототипу** (`tower-lanes/unstoppable-gorg`) — Level-select / map-window: рівні кампанії (станції, місяці, планети) й челенджі. [Джерело](<https://en.wikipedia.org/wiki/Unstoppable_Gorg>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які поліпшення доступні в момент вибору».

## Сусіди
`equip-loadout` — Екіпіровка обмеженої кількості пасивних бонусів перед рівнем.

## Непевне
—

## Чернетка картки
```yaml
- loadout-select: "☘️ Лоадаут перед рівнем ✍️ — Лоадаут перед рівнем."
```
