---
id: import-open-formats
written: template
kind: catalog
name_ua: "Імпорт відкритих форматів"
zone: levels/format
games: 89
coin: bronze
coin_seen: {}
---
# Імпорт відкритих форматів

## Суть
Гра відкриває рівні в чужому відкритому форматі, як вони лежать в інтернеті, — колекції Sokoban у .xsb, судоку рядком із 81 цифри, шахові позиції у FEN — і грає їх без ручної переробки. Мінімум — справжній файл з інтернету (посилання в заявці) читається весь, з усіма полями формату (у FEN — і черга ходу, і рокіровки). Свій формат — «Рівні з файлів».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані задають рівень і як їх перевіряють | рядок з 81 символу, Tatham Game ID · Колекції/Імпорт · RLE, файли правил | `pencil-logic/sudoku` · `push-slide/sokoban` · `build-sim/langtons-loops` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані задають рівень і як їх перевіряють».

## Приклади
1. **Sudoku (Судоку, Number Place)** (`pencil-logic/sudoku`) — Рядок з 81 символу, Tatham Game ID. [Джерело](<https://sudoku.com/>)
2. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Колекції/Імпорт. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
3. **Langton's loops (петлі Ленгтона) і Byl's loop** (`build-sim/langtons-loops`) — Golly: відкрити Patterns/Loops/Langtons-Loops.rle (правило підвантажується з файла &lt;rulename&gt;.rule у теці правил); Run/Pause, Step, швидкість, зум. [Джерело](<https://en.wikipedia.org/wiki/Langton%27s_loops>)
4. **Hexcells / Hexcells Plus / Hexcells Infinite** (`hidden-deduction/hexcells`) — Рівень як текстовий формат (SixCells .hexcells) і обмін. [Джерело](<https://en.wikipedia.org/wiki/Hexcells>)
5. **Ripple Effect (Hakyuu Kouka)** · **Для першого прототипу** (`pencil-logic/ripple-effect`) — Puzz.link (pzpr): редактор і перевірка відповіді, URL-код пазла (import-open-formats), undo. [Джерело](<https://www.nikoli.co.jp/en/puzzles/ripple_effect/>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`level-from-txt` — Обовʼязкове в лабі 2.

## Непевне
—
