---
id: escort-npc
written: template
kind: new
name_ua: "Забрати NPC до виходу"
zone: game-logic/win
games: 8
coin: tin
coin_seen: {"wood": 1, "tin": 2, "bronze": 1}
---
# Забрати NPC до виходу

## Суть
Забрати NPC до виходу. Один описаний варіант — «Довести іншу сутність до зустрічі». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які фігури та куди треба доставити | Довести іншу сутність до зустрічі · Супровід слабших підконтрольних до виходу · Забрати NPC до виходу | `grid-platformer/popils` · `thinky/puddle-knights` · `dig-gravity/banana` |

Для чернетки можна взяти вісь «які фігури та куди треба доставити».

## Приклади
1. **Popils (Magical Puzzle Popils)** (`grid-platformer/popils`) — Довести іншу сутність до зустрічі. [Джерело](<https://en.wikipedia.org/wiki/Popils>)
2. **Puddle Knights** (`thinky/puddle-knights`) — Супровід слабших підконтрольних до виходу. [Джерело](<https://store.steampowered.com/app/1180540/Puddle_Knights/>)
3. **Banana** (`dig-gravity/banana`) — Забрати NPC до виходу. [Джерело](<https://en.wikipedia.org/wiki/Banana_(1986_video_game)>)
4. **Fidel Dungeon Rescue** (`roguelike/fidel-dungeon-rescue`) — Бабуся. [Джерело](<https://store.steampowered.com/app/573170/Fidel_Dungeon_Rescue/>)
5. **Spherical** · **Для першого прототипу** (`grid-platformer/spherical`) — Провести автономну кулю. [Джерело](<https://en.wikipedia.org/wiki/Spherical_(video_game)>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які фігури та куди треба доставити».

## Сусіди
`satisfy-constraints` — Гра сама помічає, що всі обмеження виконано (чи всі безпечні клітини відкрито), і оголошує перемогу — без кнопки «Перевірити».

## Непевне
—

## Чернетка картки
```yaml
- escort-npc: "🌳 Забрати NPC до виходу ✍️ — Провести автономну кулю."
```
