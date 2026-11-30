---
id: console-render
written: template
kind: catalog
name_ua: "Консольний рендер"
zone: interface/render
games: 44
coin: bronze
coin_seen: {}
---
# Консольний рендер

## Суть
Поле в терміналі перемальовується на місці: після будь-якої кількості ходів на екрані одне поле без прокрутки й миготіння — курсор вертається на початок (curses, rich, ANSI), екран щокадру не очищається. Кожен тип клітини — свій колір чи емодзі, стовпці рівні; рядок стану — «Панель стану». Поверх «Поле на екрані» з лаби 1 (просто print після кожного ходу): рахуються обидві.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка частина поля видима і в якому масштабі | рядок за рядком — природно в консолі · друк сітки для налагодження · текстовий інтерфейс | `build-sim/elementary-cellular-automata` · `push-slide/aoc-2023-parabolic-reflector-dish` · `hidden-deduction/hurkle` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка частина поля видима і в якому масштабі».

## Приклади
1. **Елементарні клітинні автомати (Rule 110, Rule 30, Rule 90)** (`build-sim/elementary-cellular-automata`) — Рядок за рядком — природно в консолі. [Джерело](<https://en.wikipedia.org/wiki/Rule_110>)
2. **Advent of Code 2023, день 14: Parabolic Reflector Dish** (`push-slide/aoc-2023-parabolic-reflector-dish`) — Друк сітки для налагодження. [Джерело](<https://adventofcode.com/2023/day/14>)
3. **Hurkle** (`hidden-deduction/hurkle`) — Текстовий інтерфейс. [Джерело](<https://people.cs.umass.edu/~verts/cmpsci119/classes/spr_2018/Lab01.pdf>)
4. **Duskers** (`program-robots/duskers`) — Консоль. [Джерело](<https://en.wikipedia.org/wiki/Duskers>)
5. **Ancient Domains of Mystery (ADOM)** · **Для першого прототипу** (`roguelike/adom`) — Рівні підземель не більші за екран — прокрутки нема (RogueBasin). [Джерело](<https://en.wikipedia.org/wiki/Ancient_Domains_of_Mystery>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`status-panel` — Смуга чи бічна панель на ігровому екрані показує разом щонайменше два показники — життя, очки, час, рівень, запас бомб — і оновлюється, щойно вони змінились.

## Непевне
—
