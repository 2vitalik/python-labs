---
id: draft-mode
written: template
kind: new
name_ua: "Драфт колоди перед серією"
zone: game-logic/opponent
games: 9
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Драфт колоди перед серією

## Суть
Драфт колоди перед серією. Один описаний варіант — «Драфт колоди з випадкових пропозицій». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що розміщують або обирають перед початком | Драфт колоди з випадкових пропозицій · Online-multiplayer 1×1; ai-opponent-levels (боти різної складності); драфт-режими (+draft-mode) · Драфт колоди перед серією | `tactics/faeria` · `tower-lanes/artifact` · `tactics/duelyst` |

Для чернетки можна взяти вісь «що розміщують або обирають перед початком».

## Приклади
1. **Faeria** (`tactics/faeria`) — Драфт колоди з випадкових пропозицій. [Джерело](<https://en.wikipedia.org/wiki/Faeria>)
2. **Artifact** (`tower-lanes/artifact`) — Online-multiplayer 1×1; ai-opponent-levels (боти різної складності); драфт-режими (+draft-mode). [Джерело](<https://en.wikipedia.org/wiki/Artifact_(video_game)>)
3. **Duelyst** (`tactics/duelyst`) — Драфт колоди перед серією. [Джерело](<https://en.wikipedia.org/wiki/Duelyst>)
4. **Caller's Bane (Scrolls)** (`tower-lanes/callers-bane`) — Judgement Mode: драфт карт із пулу, кілька ігор, карти лишаються за результатом (+draft-mode). [Джерело](<https://en.wikipedia.org/wiki/Caller's_Bane>)
5. **SolForge** · **Для першого прототипу** (`tower-lanes/solforge`) — Пак з кількох карт, вибір однієї. [Джерело](<https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/232450/manuals/SolForgeRulesV10.pdf>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що розміщують або обирають перед початком».

## Сусіди
`hot-seat` — Двоє грають по черзі за одним компʼютером: після ходу чи втраченого життя керування переходить до суперника, у кожного свої фігури чи життя й очки.

## Непевне
—

## Чернетка картки
```yaml
- draft-mode: "🌳 Драфт колоди перед серією ✍️ — Драфт колоди перед серією."
```
