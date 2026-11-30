---
id: undo-unlimited
written: template
kind: catalog
name_ua: "Скасування ходів без ліміту"
zone: game-logic/history
games: 175
coin: bronze
coin_seen: {}
---
# Скасування ходів без ліміту

## Суть
Скасувати можна скільки завгодно ходів, аж до старту рівня: гра зберігає стан після кожного ходу (стек) і відкочує по одному. Це вже містить «Один крок назад» — заявляється одна з двох.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| До якого стану можна повернутися | rewind у ході · перемотування таймлайну · Undo й рестарт без ліміту на стеку станів | `tactics/tactical-breach-wizards` · `thinky/meet-me-at-noon` · `push-slide/barrelbots` |

У каталозі слотів немає. Для обговорення можна взяти вісь «до якого стану можна повернутися».

## Приклади
1. **Tactical Breach Wizards** (`tactics/tactical-breach-wizards`) — Rewind у ході. [Джерело](<https://en.wikipedia.org/wiki/Tactical_Breach_Wizards>)
2. **Meet me at NooN** (`thinky/meet-me-at-noon`) — Перемотування таймлайну. [Джерело](<https://store.steampowered.com/app/1880490/Meet_me_at_NooN/>)
3. **BarrelBots** (`push-slide/barrelbots`) — Undo й рестарт без ліміту на стеку станів. [Джерело](<https://store.steampowered.com/app/3851470/BarrelBots/>)
4. **A Short Bike** (`grid-platformer/a-short-bike`) — Undo без ліміту (стек станів після кожного ходу) з автоповтором; restart-level, що сам потрапляє в undo (v1.1). [Джерело](<https://werxzy.itch.io/a-short-bike>)
5. **You Are The Code** · **Для першого прототипу** (`program-robots/you-are-the-code`) — Undo, що відкочує і стан програми, і поле жуків (стек знімків). [Джерело](<https://store.steampowered.com/app/3333330/You_Are_The_Code/>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`undo-redo` — Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу».

## Непевне
—
