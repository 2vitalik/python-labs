---
id: sum-of-levels-clue
written: template
kind: new
name_ua: "Число = сума сил сусідів"
zone: game-logic/constraints
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Число = сума сил сусідів

## Суть
Число = сума сил сусідів. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що рахує підказка і в яких клітинах | Число = сума сил сусідів · Число-сума рівнів замість кількості (одна зміна в генераторі підказок) · Відкрита клітина — число = сума рівнів пасток серед 8 сусідів; відтінок = максимальний рівень сусіда | `hidden-deduction/dragonsweeper` · `hidden-deduction/mamono-sweeper` · `hidden-deduction/trapsweeper` |

Для чернетки можна взяти вісь «що рахує підказка і в яких клітинах».

## Приклади
1. **Dragonsweeper** (`hidden-deduction/dragonsweeper`) — Число = сума сил сусідів. [Джерело](<https://danielben.itch.io/dragonsweeper>)
2. **Mamono Sweeper** (`hidden-deduction/mamono-sweeper`) — Число-сума рівнів замість кількості (одна зміна в генераторі підказок). [Джерело](<https://www.mzrg.com/mines/mamono.shtml>)
3. **TrapSweeper** (`hidden-deduction/trapsweeper`) — Відкрита клітина — число = сума рівнів пасток серед 8 сусідів; відтінок = максимальний рівень сусіда. [Джерело](<https://celia14.itch.io/trapsweeper>)
4. **Mamono Mower** (`hidden-deduction/mamono-mower`) — Числа-суми рівнів сусідів (як у Mamono). [Джерело](<https://hempuli.itch.io/mamono-mower>)
5. **Dungeon Squire** · **Для першого прототипу** (`hidden-deduction/dungeon-squire`) — Показувати рівні відкритих монстрів (допомога памʼяті). [Джерело](<https://mvolution.itch.io/squire>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`neighbor-count-clue` — Число в клітині показує, скільки сусідніх клітин певного виду — з 4 чи 8 сусідів: мін у сапері, ламп у Light Up.

## Непевне
—

## Чернетка картки
```yaml
- sum-of-levels-clue: "🌳 Число = сума сил сусідів ✍️ — Число = сума сил сусідів."
```
