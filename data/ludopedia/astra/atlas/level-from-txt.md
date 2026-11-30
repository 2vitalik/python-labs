---
id: level-from-txt
written: template
kind: catalog
name_ua: "Рівні з файлів"
zone: levels/format
games: 84
coin: tin
coin_seen: {}
---
# Рівні з файлів

## Суть
Обовʼязкове в лабі 2. Рівень лежить окремим файлом (символьна мапа txt, JSON), і гра читає його парсером — поле більше не в коді. Мінімум — один рівень із файла. Кілька рівнів, кожен своїм файлом чи списком у файлі-індексі, — ще й «Кілька рівнів по черзі». Параметри сутностей у файлі — «Рівень з обʼєктами й параметрами», чужий формат — «Імпорт відкритих форматів».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані задають рівень і як їх перевіряють | Level-editor, level-sharing (копіювати рівень у буфер як XSB) · ), вбудована довідка F1, автозапис replay при зіткненні, новий тип «квантове» доміно · прихований тестер і текстові рівні | `push-slide/sokoban` · `grid-platformer/pushover` · `thinky/pattern-counter` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані задають рівень і як їх перевіряють».

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Level-editor, level-sharing (копіювати рівень у буфер як XSB). [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Pushover (Push-Over)** (`grid-platformer/pushover`) — Domino-Chain: рівні — текстові файли (level-from-txt), вбудована довідка F1, автозапис replay при зіткненні, новий тип «квантове» доміно. [Джерело](<https://en.wikipedia.org/wiki/Pushover_(video_game)>)
3. **Pattern Counter** (`thinky/pattern-counter`) — Прихований тестер і текстові рівні. [Джерело](<https://pulleybun.itch.io/pattern-counter-jam>)
4. **Befunge (Befunge-93)** (`program-robots/befunge`) — Export-import: програма — звичайний текстовий файл (level-from-txt). [Джерело](<https://esolangs.org/wiki/Befunge>)
5. **Core War** · **Для першого прототипу** (`program-robots/core-war`) — Export-import: воїн — текстовий файл .red; архіви воїнів спільноти. [Джерело](<https://en.wikipedia.org/wiki/Core_War>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`import-open-formats` — Гра відкриває рівні в чужому відкритому форматі, як вони лежать в інтернеті, — колекції Sokoban у .xsb, судоку рядком із 81 цифри, шахові позиції у FEN — і грає їх без ручної переробки.

## Непевне
—
