---
id: day-night-cycle
written: template
kind: new
name_ua: "Зміна правил між днем і ніччю"
zone: entities/spawn
games: 19
coin: tin
coin_seen: {"wood": 3, "tin": 4, "bronze": 1, "silver": 1}
---
# Зміна правил між днем і ніччю

## Суть
Зберігай поточну фазу доби й перемикай її за лічильником. Правила появи або поведінки сутностей читають цю фазу під час своєї дії.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які події залежать від часу доби | Раунди день/ніч змінюють вартості й ресурси · Цикл день/ніч з різними правилами фаз · Цикл день/ніч змінює правила поля | `tactics/mage-knight` · `program-robots/lux-ai` · `grid-platformer/knight-lore` |

Для чернетки можна взяти вісь «які події залежать від часу доби». Серед тегів є кандидати у слоти: «Небезпеки, активні лише вночі» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Mage Knight Board Game** (`tactics/mage-knight`) — Раунди день/ніч змінюють вартості й ресурси. [Джерело](<https://www.ultraboardgames.com/mage-knight/game-rules.php>)
2. **Lux AI Challenge** (`program-robots/lux-ai`) — Цикл день/ніч з різними правилами фаз. [Джерело](<https://github.com/Lux-AI-Challenge/Lux-Design-S1>)
3. **Knight Lore** (`grid-platformer/knight-lore`) — Цикл день/ніч змінює правила поля. [Джерело](<https://en.wikipedia.org/wiki/Knight_Lore>)
4. **Dragon Quest Builders (rooms)** (`build-sim/dragon-quest-builders-rooms`) — Час — real-time з циклом день/ніч; уночі сильніші монстри; набіги з босом періодично. [Джерело](<https://dragon-quest.org/wiki/Room_Recipes_(Dragon_Quest_Builders)>)
5. **The Battle for Wesnoth (Битва за Веснот)** · **Для першого прототипу** (`tactics/battle-for-wesnoth`) — Цикл дня/ночі з alignment як глобальний модифікатор шкоди. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_for_Wesnoth>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 3 · 🌳 4 · 🥉 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які події залежать від часу доби».

## Сусіди
`spawn-schedule` — Нові вороги чи предмети зʼявляються кожні N тіків, доки на полі менше ліміту (ворожі танки в Battle City, кажани з гнізда).

## Непевне
—

## Чернетка картки
```yaml
- day-night-cycle: "🌳 Зміна правил між днем і ніччю ✍️ — Зберігай поточну фазу доби й перемикай її за лічильником."
```
