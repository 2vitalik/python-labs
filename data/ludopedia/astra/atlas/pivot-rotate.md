---
id: pivot-rotate
written: template
kind: new
name_ua: "Обертання навколо півота"
zone: entities/move
games: 6
coin: silver
coin_seen: {"silver": 1, "gold": 1}
---
# Обертання навколо півота

## Суть
Обертання навколо півота. Один описаний варіант — «поворот усієї групи навколо півота». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини займає дія при обертанні | поворот усієї групи навколо півота · Обертання навколо півота · Поворот довгого тіла навколо кінця, що має опору | `push-slide/prickle` · `thinky/sokobond` · `grid-platformer/a-short-bike` |

Для чернетки можна взяти вісь «які клітини займає дія при обертанні».

## Приклади
1. **Prickle (Sunbird Studio)** (`push-slide/prickle`) — Поворот усієї групи навколо півота. [Джерело](<https://store.steampowered.com/app/2759760/>)
2. **Sokobond** (`thinky/sokobond`) — Півот, навколо якого частина молекули повертається (обертання підграфа з перевіркою колізій). [Джерело](<https://en.wikipedia.org/wiki/Sokobond>)
3. **A Short Bike** (`grid-platformer/a-short-bike`) — Поворот довгого тіла навколо кінця, що має опору. [Джерело](<https://werxzy.itch.io/a-short-bike>)
4. **Couch Installation Service** (`push-slide/couch-installation-service`) — Тут з кроком 45°. [Джерело](<https://store.steampowered.com/app/1412610/Couch_Installation_Service/>)
5. **Yankai's Peak** · **Для першого прототипу** (`push-slide/yankais-peak`) — Тут слот {pivot: обрана вершина}. [Джерело](<https://www.pocketgamer.com/yankais-peak/review/>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1 · 🥇 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які клітини займає дія при обертанні».

## Сусіди
`rotate-as-move` — Поворот як хід.

## Непевне
—

## Чернетка картки
```yaml
- pivot-rotate: "🥈 Обертання навколо півота ✍️ — Тут слот {pivot: обрана вершина}."
```
