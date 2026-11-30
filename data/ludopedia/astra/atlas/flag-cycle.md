---
id: flag-cycle
written: template
kind: catalog
name_ua: "Правий клік по колу"
zone: interface/input
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Правий клік по колу

## Суть
Прапорець → знак питання → порожньо. Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб керування | клавіатура · миша | `hidden-deduction/mamono-sweeper` · `pencil-logic/sukoro` |
| Що бачить або робить гравець | Цикл позначок клітини (прапорець/?/порожньо) · цикл ○ / × кнопками · 1 → 2 → 3 → порожньо | `hidden-deduction/minesweeper` · `pencil-logic/sukoro` · `hidden-deduction/trapsweeper` |

У каталозі слотів немає. Для обговорення можна взяти вісь «спосіб керування».

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Цикл позначок клітини (прапорець/?/порожньо). [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Sukoro (数コロ)** (`pencil-logic/sukoro`) — Цикл вводу з 7 станів уперед / назад двома кнопками миші. [Джерело](<https://www.janko.at/Raetsel/Sukoro/index.htm>)
3. **TrapSweeper** (`hidden-deduction/trapsweeper`) — ПКМ або Shift+ЛКМ — маркер пастки; кожен наступний клік підвищує число 1 → 2 → 3, далі маркер знімається (flag-cycle). [Джерело](<https://celia14.itch.io/trapsweeper>)
4. **Mamono Sweeper** (`hidden-deduction/mamono-sweeper`) — Мітки-рівні по колу клавішами (не лише прапорець). [Джерело](<https://www.mzrg.com/mines/mamono.shtml>)
5. **mine1k** · **Для першого прототипу** (`hidden-deduction/mine1k`) — Лише вкл/викл. [Джерело](<https://pancelor.itch.io/mine1k>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`chord-click` — Клік (обома кнопками чи середньою) по відкритому числу, біля якого вже стоїть стільки ж прапорців, відкриває решту його сусідів.

## Непевне
Каталог позначає цю картку як архівну.
