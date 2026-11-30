---
id: multiple-endings
written: template
kind: new
name_ua: "Кілька кінцівок епізоду"
zone: levels/progression
games: 25
coin: wood
coin_seen: {"wood": 4, "bronze": 1}
---
# Кілька кінцівок епізоду

## Суть
Після завершальної події вибери кінцівку за збереженими результатами дій гравця. Почати можна з однієї ознаки та двох фіналів.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Від якої дії залежить кінцівка | Різні кінцівки за зібраними предметами · Levels-sequential, collectibles-подібні секретні рівні, друга кінцівка (multiple-endings) · Кілька кінцівок епізоду | `grid-platformer/elechead` · `thinky/one-more-button` · `tactics/la-pucelle-tactics` |

Для чернетки можна взяти вісь «від якої дії залежить кінцівка».

## Приклади
1. **ElecHead** (`grid-platformer/elechead`) — Різні кінцівки за зібраними предметами. [Джерело](<https://en.wikipedia.org/wiki/ElecHead>)
2. **One More Button** (`thinky/one-more-button`) — Levels-sequential, collectibles-подібні секретні рівні, друга кінцівка (multiple-endings). [Джерело](<https://store.steampowered.com/app/3623490/>)
3. **La Pucelle: Tactics** (`tactics/la-pucelle-tactics`) — Кілька кінцівок епізоду. [Джерело](<https://en.wikipedia.org/wiki/La_Pucelle:_Tactics>)
4. **Hermitage** (`push-slide/hermitage`) — Кінцівка залежить від того, хто на цілі. [Джерело](<https://hazzen.itch.io/hermitage>)
5. **Omega** · **Для першого прототипу** (`roguelike/omega`) — Кілька кінцівок (multiple-endings): пенсія, Adept, рекорди лідерства. [Джерело](<https://setsideb.com/?p=1306>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 4 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «від якої дії залежить кінцівка».

## Сусіди
`end-screen` — Після перемоги чи поразки — що сталось, підсумок партії (очки, час, ходи) і куди далі: «Ще раз», «Наступний рівень», «Меню».

## Непевне
—

## Чернетка картки
```yaml
- multiple-endings: "☘️ Кілька кінцівок епізоду ✍️ — Після завершальної події вибери кінцівку за збереженими результатами дій гравця."
```
