---
id: mines-after-first-click
written: template
kind: catalog
name_ua: "Розкидання мін після першого кліку"
zone: levels/generation
games: 10
coin: tin
coin_seen: {}
---
# Розкидання мін після першого кліку

## Суть
Міни розкладаються не на старті, а після першого кліку — повз клітину кліку (часто й повз її сусідів, щоб одразу відкрилась область), тож перший клік ніколи не програє; сама випадкова розкладка входить сюди, не в «Випадкову розстановку на готовій мапі». Розкладка без вгадування — «Генерація без вгадування».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | безпечний перший клік · Mines — сапер; перший клік безпечний, генерація без вгадування (hidden-deduction) · тут — граничний випадок: міни після *кожного* кліку | `hidden-deduction/minesweeper` · `pencil-logic/tatham-collection` · `hidden-deduction/kaboom` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Безпечний перший клік (перенос міни) → (гарантоване відкриття: генерація після кліку з виключеною зоною 3×3). [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Simon Tatham's Portable Puzzle Collection** (`pencil-logic/tatham-collection`) — Mines — сапер; перший клік безпечний, генерація без вгадування (hidden-deduction). [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/>)
3. **Kaboom (+ LuckSweeper, Pure Skill Minesweeper, Tatham Mines — сапер, що карає або прощає вгадування)** (`hidden-deduction/kaboom`) — Тут — граничний випадок: міни після *кожного* кліку. [Джерело](<https://pwmarcz.pl/kaboom/>)
4. **Minesweeper у вимірах: 4D Minesweeper, Tilesweeper, Timesweeper** (`hidden-deduction/minesweeper-dimensions`) — Кнопка дає безпечний старт. [Джерело](<https://store.steampowered.com/app/787980/>)
5. **omegasweeper** · **Для першого прототипу** (`hidden-deduction/omegasweeper`) — Кількість мін − кількість негативних мін серед сусідів. [Джерело](<https://duncanacnud.itch.io/omegasweeper>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`no-guess-generation` — Розкладка мін, яку можна розвʼязати лише логікою (Hexcells, Kaboom, Tatham Mines): генератор перевіряє її розвʼязувачем і переробляє, доки поле не відкриється від першого кліку до кінця.

## Непевне
—
