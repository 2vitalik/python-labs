---
id: drop-on-death
written: template
kind: catalog
name_ua: "Знищений ворог лишає предмет"
zone: entities/spawn
games: 29
coin: wood
coin_seen: {}
---
# Знищений ворог лишає предмет

## Суть
Знищений ворог лишає по собі предмет — завжди чи з шансом (бонус з «червоного» танка в Battle City, лут у роглайках); що лишає зруйнований блок — слот «Руйнованих блоків».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | поранений губить скарб · усе лишається на тілі · носій кидає ядро | `hidden-deduction/labyrinth-paper-and-pencil` · `build-sim/tarkov-inventory` · `tower-lanes/defense-grid` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **Лабіринт (паперова гра з ведучим; цифрова Labirinth)** (`hidden-deduction/labyrinth-paper-and-pencil`) — Стан «поранений»: не стріляє, губить скарб, госпіталь лікує. [Джерело](<https://en.wikipedia.org/wiki/Labyrinth_(paper-and-pencil_game)>)
2. **Escape from Tarkov (inventory)** (`build-sim/tarkov-inventory`) — Усе, крім контейнера, спецслотів, пов'язки й ножа, лишається на тілі. [Джерело](<https://en.wikipedia.org/wiki/Escape_from_Tarkov>)
3. **Defense Grid: The Awakening** (`tower-lanes/defense-grid`) — Убитий носій кидає ядро, і воно саме повільно пливе додому — по дорозі його може підхопити наступний прибулець. [Джерело](<https://en.wikipedia.org/wiki/Defense_Grid:_The_Awakening>)
4. **Super Puzzle Platformer Deluxe** (`falling-match/super-puzzle-platformer-deluxe`) — Рахунок: n² за групу, уламки, самоцвіти, множник рівня. [Джерело](<https://store.steampowered.com/app/238530/Super_Puzzle_Platformer_Deluxe/>)
5. **Slither.io** · **Для першого прототипу** (`maze-arcade/slither-io`) — Асиметрична колізія «голова × чуже тіло» з розсипанням тіла в гранули. [Джерело](<https://en.wikipedia.org/wiki/Slither.io>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`split-on-death` — Розпад при смерті.

## Непевне
—
