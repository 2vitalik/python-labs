---
id: cycle-detection
written: template
kind: new
name_ua: "Виявлення циклу станів і перемотка"
zone: levels/solvability
games: 5
coin: bronze
coin_seen: {"bronze": 1, "gold": 1}
---
# Виявлення циклу станів і перемотка

## Суть
Виявлення циклу станів і перемотка. Один описаний варіант — «Виявлення циклу стану для великих N». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які стани і переходи перевіряє розв’язувач | Виявлення циклу стану для великих N · Виявлення циклу станів і перемотка · на рухомий патерн | `program-robots/advent-of-code-grids` · `push-slide/aoc-2023-parabolic-reflector-dish` · `build-sim/langtons-ant` |

Для чернетки можна взяти вісь «які стани і переходи перевіряє розв’язувач».

## Приклади
1. **Advent of Code — сіткові пазли (збірка)** (`program-robots/advent-of-code-grids`) — 2022 D17: тетріс із вітром + виявлення циклу для 10¹² каменів. [Джерело](<https://adventofcode.com/2024/day/15>)
2. **Advent of Code 2023, день 14: Parabolic Reflector Dish** (`push-slide/aoc-2023-parabolic-reflector-dish`) — Це 2048-подібний «свайп усього поля» без злиття, а друга частина перетворює симуляцію на пошук циклу станів. [Джерело](<https://adventofcode.com/2023/day/14>)
3. **Langton's Ant (Мураха Ленгтона) і турміти** (`build-sim/langtons-ant`) — Детектор шосе/циклу — фіча аналізу (не в кожній реалізації). [Джерело](<https://en.wikipedia.org/wiki/Langton%27s_ant>)
4. **Cyclic cellular automaton (циклічний клітинний автомат Гріффіта)** (`build-sim/cyclic-cellular-automaton`) — Детектор демона: знайти цикл сусідніх клітин з усіма κ кольорами по порядку. [Джерело](<https://en.wikipedia.org/wiki/Cyclic_cellular_automaton>)
5. **Greenberg–Hastings cellular automaton (модель Ґрінберга — Гастінгса)** · **Для першого прототипу** (`build-sim/greenberg-hastings`) — Кожна клітина вічно циклить 0 → 1 → 2 → 0. [Джерело](<https://en.wikipedia.org/wiki/Greenberg%E2%80%93Hastings_cellular_automaton>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1 · 🥇 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які стани і переходи перевіряє розв’язувач».

## Сусіди
`unsolvable-states` — Deadlock під час гри.

## Непевне
—

## Чернетка картки
```yaml
- cycle-detection: "🥉 Виявлення циклу станів і перемотка ✍️ — Виявлення циклу станів і перемотка."
```
