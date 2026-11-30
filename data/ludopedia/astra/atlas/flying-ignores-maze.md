---
id: flying-ignores-maze
written: template
kind: new
name_ua: "Повітряні ігнорують перешкоди"
zone: entities/move
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Повітряні ігнорують перешкоди

## Суть
Повітряні ігнорують перешкоди. Один описаний варіант — «тут — літун оминає блокер смуги». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що дозволяє рух через клітину або над нею | тут — літун оминає блокер смуги · Повітряні ігнорують перешкоди · Літаючий (flying) — летить прямо над вежами, ігнорує лабіринт | `tower-lanes/cross-blitz` · `tower-lanes/fieldrunners` · `tower-lanes/desktop-tower-defense` |

Для чернетки можна взяти вісь «що дозволяє рух через клітину або над нею».

## Приклади
1. **Cross Blitz** (`tower-lanes/cross-blitz`) — Літун, лучник (direct) — бʼє героя в обхід блокера. [Джерело](<https://en.wikipedia.org/wiki/Cross_Blitz>)
2. **Fieldrunners** (`tower-lanes/fieldrunners`) — Повітряні ігнорують перешкоди. [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)
3. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Літаючий (flying) — летить прямо над вежами, ігнорує лабіринт. [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
4. **Gem TD (Gem Tower Defense, Gem Tower Defense 2)** (`tower-lanes/gem-td`) — Ворог летючий — повітряні рівні. [Джерело](<https://store.steampowered.com/app/1953220/Gem_Tower_Defense_2/>)
5. **Defense Grid: The Awakening** · **Для першого прототипу** (`tower-lanes/defense-grid`) — Gun — швидкі постріли по одній цілі, наземні й повітряні; добре по щитах; постріл можуть закрити інші вежі. [Джерело](<https://en.wikipedia.org/wiki/Defense_Grid:_The_Awakening>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-climb-1` — Підйом на перешкоду висотою 1.

## Непевне
—

## Чернетка картки
```yaml
- flying-ignores-maze: "☘️ Повітряні ігнорують перешкоди ✍️ — Повітряні ігнорують перешкоди."
```
