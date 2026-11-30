---
id: chord-click
written: template
kind: catalog
name_ua: "Акорд-клік"
zone: interface/input
games: 14
coin: tin
coin_seen: {}
---
# Акорд-клік

## Суть
Клік (обома кнопками чи середньою) по відкритому числу, біля якого вже стоїть стільки ж прапорців, відкриває решту його сусідів; прапорців менше — нічого не стається (Minesweeper).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | акорд · авто-акорд · клік по числу | `hidden-deduction/minesweeper` · `hidden-deduction/sudo-sweep` · `hidden-deduction/endless-mines` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Акорд. [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Sudo Sweep** (`hidden-deduction/sudo-sweep`) — Авто-акорд після кожного кліку (flags == number). [Джерело](<https://gamesforcrows.itch.io/sudo-sweep>)
3. **endless mines** (`hidden-deduction/endless-mines`) — Число — підказка; клік по числу відкриває незапрапорених сусідів. [Джерело](<https://ruin.itch.io/endless-mines>)
4. **mine1k** (`hidden-deduction/mine1k`) — Лівий клік — відкрити; правий — прапорець; обидві кнопки разом — акорд (затиснути → підсвітка 3×3, відпустити на числі → відкриття сусідів). [Джерело](<https://pancelor.itch.io/mine1k>)
5. **Minesweeper Infinite** · **Для першого прототипу** (`hidden-deduction/minesweeper-infinite`) — Миша: відкрити, прапорець, акорд; кнопки миші можна поміняти місцями. [Джерело](<https://store.steampowered.com/app/2842090/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`cell-click` — Базова курсорна дія.

## Непевне
—
