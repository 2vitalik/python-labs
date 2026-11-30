---
id: pre-level-boosters
written: template
kind: new
name_ua: "Бустери перед рівнем"
zone: game-logic/economy
games: 5
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Бустери перед рівнем

## Суть
Бустери перед рівнем. Один описаний варіант — «Бустери на старті рівня». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які поліпшення доступні в момент вибору | На початку рівня гравець може вибрати тимчасову надсилу, якщо має Doom Points. · Бустери на старті рівня · Бустери перед забігом (повтор) | `tower-lanes/castle-doombad` · `falling-match/triple-match-3d` · `dig-gravity/pocket-mine` |

Для чернетки можна взяти вісь «які поліпшення доступні в момент вибору».

## Приклади
1. **Castle Doombad** (`tower-lanes/castle-doombad`) — На початку рівня гравець може вибрати тимчасову надсилу, якщо має Doom Points. [Джерело](<https://store.steampowered.com/app/2888470/Castle_Doombad_Classic/>)
2. **Triple Match 3D / Tile Explorer** (`falling-match/triple-match-3d`) — Бустери: купуються або заробляються за рівні; +feature:pre-level-boosters. [Джерело](<https://en.wikipedia.org/wiki/Triple_Match_3D>)
3. **Pocket Mine** (`dig-gravity/pocket-mine`) — Бустери перед забігом (повтор). [Джерело](<https://www.148apps.com/reviews/pocket-review/>)
4. **Candy Crush Saga** (`falling-match/candy-crush`) — Custom: «level-intro» — вікно рівня: номер, ціль словами й іконками, рекорд друзів, вибір pre-level бустерів, кнопка Play (знімає життя лише при програші). [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
5. **Homescapes / Gardenscapes / Royal Match (мета-шар ремонту)** · **Для першого прототипу** (`falling-match/match3-meta-renovation`) — Custom: «level-intro» — номер рівня, цілі, pre-game бустери, Play. [Джерело](<https://en.wikipedia.org/wiki/Royal_Match>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які поліпшення доступні в момент вибору».

## Сусіди
`loadout-select` — Лоадаут перед рівнем.

## Непевне
—

## Чернетка картки
```yaml
- pre-level-boosters: "☘️ Бустери перед рівнем ✍️ — Бустери перед рівнем."
```
