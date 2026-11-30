---
id: damage-type-wheel
written: template
kind: new
name_ua: "Коло типів шкоди"
zone: entities/combat
games: 6
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Коло типів шкоди

## Суть
Коло типів шкоди. Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості беруть для вибору наслідку | тріада · сила / магія · Cond damage_type: тип шкоди підходить цілі | `tower-lanes/my-life-as-a-darklord` · `roguelike/sol-cesto` · `tower-lanes/unstoppable-gorg` |

Для чернетки можна взяти вісь «які властивості беруть для вибору наслідку».

## Приклади
1. **Final Fantasy Crystal Chronicles: My Life as a Darklord** (`tower-lanes/my-life-as-a-darklord`) — Тріада. [Джерело](<https://en.wikipedia.org/wiki/Final_Fantasy_Crystal_Chronicles:_My_Life_as_a_Darklord>)
2. **Sol Cesto** (`roguelike/sol-cesto`) — Порівняння стату героя з атакою ворога певного типу (сила / магія). [Джерело](<https://store.steampowered.com/app/2738490/Sol_Cesto/>)
3. **Unstoppable Gorg** (`tower-lanes/unstoppable-gorg`) — Cond damage_type: тип шкоди підходить цілі. [Джерело](<https://en.wikipedia.org/wiki/Unstoppable_Gorg>)
4. **Element TD 2** (`tower-lanes/element-td-2`) — Коло типів шкоди. [Джерело](<https://store.steampowered.com/app/1018830>)
5. **Mega Man Battle Network (Rockman.EXE)** · **Для першого прототипу** (`tower-lanes/mega-man-battle-network`) — Коло елементів ×2. [Джерело](<https://en.wikipedia.org/wiki/Mega_Man_Battle_Network>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які властивості беруть для вибору наслідку».

## Сусіди
`word-as-attack` — Слово як удар: шкода з літер.

## Непевне
—

## Чернетка картки
```yaml
- damage-type-wheel: "☘️ Коло типів шкоди ✍️ — Коло елементів ×2."
```
