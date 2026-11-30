---
id: level-metadata
written: template
kind: catalog
name_ua: "Метадані рівня"
zone: levels/format
games: 6
coin: wood
coin_seen: {}
---
# Метадані рівня

## Суть
У файлі рівня, крім мапи, є заголовок — назва, автор, складність, — і гра показує їх у списку рівнів чи перед рівнем.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані задають рівень і як їх перевіряють | XSB/RLE з назвою й автором · У файлі RLE коментарі з префіксами #N, #O та #C зберігають відповідно назву конфігурації, автора… · назва, опис, теги | `push-slide/sokoban` · `build-sim/game-of-life` · `grid-platformer/super-mario-maker` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані задають рівень і як їх перевіряють».

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — XSB/RLE з назвою й автором. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Conway's Game of Life (Гра «Життя»)** (`build-sim/game-of-life`) — У файлі RLE коментарі з префіксами #N, #O та #C зберігають відповідно назву конфігурації, автора й опис. [Джерело](<https://copy.sh/life/>)
3. **Super Mario Maker 2** (`grid-platformer/super-mario-maker`) — Назва, опис, теги. [Джерело](<https://www.mariowiki.com/Super_Mario_Maker_2>)
4. **Achronal Dungeon** (`roguelike/achronal-dungeon`) — Level-editor (v1.5, після проходження) з метаданими рівня; кастомний рівень дає CUSTOM ENDING і не рахує таємних кінцівок. [Джерело](<https://patashu.itch.io/achronal-dungeon>)
5. **MazezaM** · **Для першого прототипу** (`push-slide/mazezam`) — Парсер .mzm з метаданими й валідатором рівня (периметр, один вхід/вихід, вільна клітина за входом). [Джерело](<https://sites.google.com/site/malcolmsprojects/mazezam-home-page>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`level-from-txt` — Обовʼязкове в лабі 2.

## Непевне
—
