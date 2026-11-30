---
id: equipment-slots
written: template
kind: new
name_ua: "Лялька-слоти за типом предмета"
zone: entities/state
games: 7
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Лялька-слоти за типом предмета

## Суть
Лялька-слоти за типом предмета. Один описаний варіант — «Обладнання на юніт з лімітом слотів». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінює стан спорядження | Лялька-слоти за типом предмета · Обладнання на юніт з лімітом слотів · Save-slots — збереження; частина головоломок використовує слоти збереження | `build-sim/diablo2-inventory` · `tower-lanes/mechabellum` · `roguelike/requiem-of-reuinis` |

Для чернетки можна взяти вісь «що змінює стан спорядження».

## Приклади
1. **Diablo II (inventory)** (`build-sim/diablo2-inventory`) — Лялька-слоти за типом предмета. [Джерело](<https://en.wikipedia.org/wiki/Diablo_II>)
2. **Mechabellum** (`tower-lanes/mechabellum`) — Обладнання на юніт з лімітом слотів. [Джерело](<https://store.steampowered.com/app/669330/Mechabellum/>)
3. **Requiem of Reuinis (列乌尼斯的挽歌)** (`roguelike/requiem-of-reuinis`) — Save-slots — збереження; частина головоломок використовує слоти збереження. [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)
4. **Castle Doombad** (`tower-lanes/castle-doombad`) — Лут героїв → equipment-slots лиходія з обмеженою кількістю слотів; кожен предмет має свій «Baddie Bonus» апгрейд. [Джерело](<https://store.steampowered.com/app/2888470/Castle_Doombad_Classic/>)
5. **Escape from Tarkov (inventory)** · **Для першого прототипу** (`build-sim/tarkov-inventory`) — Слоти екіпірування — один предмет відповідного типу. [Джерело](<https://en.wikipedia.org/wiki/Escape_from_Tarkov>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що змінює стан спорядження».

## Сусіди
`item-identification` — Предмети одного виду спершу невідомі («синє зілля», «дивний сувій»): що вони роблять, гравець дізнається, лише використавши, — далі всі такі показуються під справжньою назвою (Rogue, NetHack).

## Непевне
—

## Чернетка картки
```yaml
- equipment-slots: "☘️ Лялька-слоти за типом предмета ✍️ — Лялька-слоти за типом предмета."
```
