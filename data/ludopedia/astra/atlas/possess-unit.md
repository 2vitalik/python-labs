---
id: possess-unit
written: template
kind: new
name_ua: "Вселитися в істоту"
zone: interface/input
games: 6
coin: bronze
coin_seen: {"bronze": 2, "silver": 1}
---
# Вселитися в істоту

## Суть
Вселитися в істоту. Один описаний варіант — «Взяти будь-якого AI-юніта під ручне керування». Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто має право діяти цією фігурою | Взяти будь-якого AI-юніта під ручне керування · Вселитися в істоту · Вселитися в сутність (Keeper) | `tower-lanes/age-of-war-stick-war` · `roguelike/powder` · `tactics/starvaders` |

Для чернетки можна взяти вісь «хто має право діяти цією фігурою».

## Приклади
1. **Age of War / Stick War** (`tower-lanes/age-of-war-stick-war`) — Взяти будь-якого AI-юніта під ручне керування. [Джерело](<https://www.crazygames.com/game/age-of-war>)
2. **POWDER** (`roguelike/powder`) — Вселитися в істоту. [Джерело](<https://www.roguebasin.com/index.php/POWDER>)
3. **StarVaders (Star★Vaders)** (`tactics/starvaders`) — Вселитися в сутність (Keeper). [Джерело](<https://store.steampowered.com/app/2097570/StarVaders/>)
4. **SokoGhost: Unfinished Business** (`push-slide/sokoghost-unfinished-business`) — Вселитися в ящик: аватар і ящик зчеплені, правила руху ящика змінюються. [Джерело](<https://store.steampowered.com/app/4254020/SokoGhost_Unfinished_Business/>)
5. **Dungeon Keeper** · **Для першого прототипу** (`tower-lanes/dungeon-keeper`) — Вселитись у юніта: пряме керування. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Keeper>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «хто має право діяти цією фігурою».

## Сусіди
`zone-paint` — Розфарбувати клітини як зону/кімнату.

## Непевне
—

## Чернетка картки
```yaml
- possess-unit: "🥉 Вселитися в істоту ✍️ — Вселитись у юніта: пряме керування."
```
