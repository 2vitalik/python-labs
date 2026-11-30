---
id: shoot-burst
written: template
kind: catalog
name_ua: "Стрільба чергою"
zone: entities/combat
games: 11
coin: tin
coin_seen: {}
---
# Стрільба чергою

## Суть
Один постріл випускає кілька снарядів поспіль, по одному за тік, а потім стрілець перезаряджається (кулемет, бос, що стріляє чергами); скільки снарядів у черзі — параметр заявки. Одиночний постріл — «Постріл».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | короткі/середні/довгі черги · черга знижує точність · два снаряди з 2-ї зірки | `tactics/blue-max` · `roguelike/cataclysm-dark-days-ahead` · `maze-arcade/battle-city` |

У картці вже є `shots` (Снарядів у черзі).

## Приклади
1. **Blue Max** (`tactics/blue-max`) — Кулемет Lewis — коротка черга — 1 бокс, середня — 2, довга — 3 на гармату; заміна магазину — маневр 2/3/4. [Джерело](<https://en.wikipedia.org/wiki/Blue_Max_(board_game)>)
2. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Кожен наступний постріл черги — нижча точність. [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
3. **Battle City (Танчики) і Tank Battalion** (`maze-arcade/battle-city`) — Рівень зірок +1: швидший снаряд → два снаряди → пробиває сталь і пів-цегли. [Джерело](<https://en.wikipedia.org/wiki/Battle_City>)
4. **Phoenix Point** (`tactics/phoenix-point`) — Кожна куля — окремий промінь з випадковим відхиленням у конусі. [Джерело](<https://en.wikipedia.org/wiki/Phoenix_Point>)
5. **Jagged Alliance 2** · **Для першого прототипу** (`tactics/jagged-alliance-2`) — Вибір частини тіла, черга / одиночний; кидок гранати по клітині; дія «повернутись лицем». [Джерело](<https://en.wikipedia.org/wiki/Jagged_Alliance_2>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`shoot-modes` — Сімʼя: черга / дріб.

## Непевне
—
