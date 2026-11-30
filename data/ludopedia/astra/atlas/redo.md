---
id: redo
written: template
kind: catalog
name_ua: "Повернути скасоване"
zone: game-logic/history
games: 35
coin: wood
coin_seen: {}
---
# Повернути скасоване

## Суть
Скасований хід можна повернути (Y, Ctrl+Shift+Z), доки не зроблено новий. Збережи стан до дії та перевір, які значення повертаються після відновлення. До прикладу варто включити хід, що змінює кілька клітин.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| До якого стану можна повернутися | у редакторі, кольори, вільне малювання · зокрема скасування рестарту й ширяння · без ліміту за стеком знімків | `pencil-logic/loopmaker` · `thinky/toroban` · `connect-rotate/shareflakes` |

У каталозі слотів немає. Для обговорення можна взяти вісь «до якого стану можна повернутися».

## Приклади
1. **loopmaker** (`pencil-logic/loopmaker`) — Undo / redo у редакторі, кольори, вільне малювання. [Джерело](<https://torcado.itch.io/loopmaker>)
2. **Toroban** (`thinky/toroban`) — Undo, redo (зокрема скасування рестарту й ширяння), restart-level у трьох масштабах. [Джерело](<https://store.steampowered.com/app/1961850/>)
3. **Shareflakes** (`connect-rotate/shareflakes`) — Undo / redo без ліміту за стеком знімків; restart-level. [Джерело](<https://irregularhex.itch.io/shareflakes>)
4. **Gentoo Rescue** (`push-slide/gentoo-rescue`) — Undo / redo без ліміту, крізь restart-level. [Джерело](<https://store.steampowered.com/app/2830480/>)
5. **Another Clone** · **Для першого прототипу** (`thinky/another-clone`) — Undo / redo як рух курсором по стрічці; restart-level. [Джерело](<https://knexator.itch.io/another-clone>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`undo-redo` — Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу».

## Непевне
—
