---
id: item-combine
written: template
kind: new
name_ua: "Два предмети → один"
zone: entities/interact
games: 6
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Два предмети → один

## Суть
Два предмети → один. Один описаний варіант — «Рецепти: два предмети в один». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які складники потрібні для результату | Два предмети → один · Рецепти: два предмети в один · Комбінування: два однакові → ґрейд +1, різні → змішані спецефекти зі штрафом | `build-sim/save-room` · `tower-lanes/teamfight-tactics` · `tower-lanes/gemcraft` |

Для чернетки можна взяти вісь «які складники потрібні для результату».

## Приклади
1. **Save Room – Organization Puzzle** (`build-sim/save-room`) — Поєднання двох предметів у третій, що займає менше (таблиця рецептів як дані). [Джерело](<https://store.steampowered.com/app/1955330/Save_Room__Organization_Puzzle/>)
2. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Рецепти: два предмети в один. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
3. **GemCraft** (`tower-lanes/gemcraft`) — Комбінування: два однакові → ґрейд +1, різні → змішані спецефекти зі штрафом (злиття як дані, ціна ≈ 2^g). [Джерело](<https://store.steampowered.com/app/296490/GemCraft_Chasing_Shadows/>)
4. **Resident Evil 4 (attaché case)** (`build-sim/re4-attache-case`) — Вибраний предмет: використати, поєднати з іншим, екіпірувати, викинути. [Джерело](<https://en.wikipedia.org/wiki/Resident_Evil_4>)
5. **Dota Auto Chess** · **Для першого прототипу** (`tower-lanes/dota-auto-chess`) — Candies / кур'єри — валюта топ-рангу; кур'єри комбінуються. [Джерело](<https://en.wikipedia.org/wiki/Dota_Auto_Chess>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які складники потрібні для результату».

## Сусіди
`thief` — Ворог-злодій при контакті забирає в гравця предмет з інвентаря — ключ, черевики, золото (Chip's Challenge, Gauntlet).

## Непевне
—

## Чернетка картки
```yaml
- item-combine: "🌳 Два предмети → один ✍️ — Два предмети → один."
```
