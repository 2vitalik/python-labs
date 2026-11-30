---
id: clue-done-mark
written: template
kind: new
name_ua: "Позначити підказку опрацьованою"
zone: interface/input
games: 9
coin: wood
coin_seen: {"wood": 1}
---
# Позначити підказку опрацьованою

## Суть
Позначити підказку опрацьованою. Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | Позначити підказку опрацьованою · У цифровій версії , Puzzazz) клік по клітині, набір літер, клавіша Block з обох кінців відповіді,… · готово | `pencil-logic/skyscrapers` · `word-number/diagramless-crossword` · `pencil-logic/crossstitch` |

Для чернетки можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **Skyscrapers (Towers, Хмарочоси)** (`pencil-logic/skyscrapers`) — Game-screen: сітка з 3D-вежами (або цифрами в 2D), підказки рамки, pencil-marks, курсор, сірі підказки (+ui:clue-done-mark). [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/towers.html>)
2. **Diagramless crossword (Кросворд без сітки)** (`word-number/diagramless-crossword`) — У цифровій версії , Puzzazz) клік по клітині, набір літер, клавіша Block з обох кінців відповіді, зсув цілого рядка/стовпця, натиснути й утримати підказку → Clue Options (нотатки, Mark Clue Solved). [Джерело](<https://content.puzzazz.com/how-to/diagramless-crosswords>)
3. **Crossstitch** (`pencil-logic/crossstitch`) — Готово. [Джерело](<https://www.hempuli.com/Collection.pdf>)
4. **Futoshiki (Unequal, Нерівності)** (`pencil-logic/futoshiki`) — Згашування знаків. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/unequal.html>)
5. **Sherlock (Everett Kaser)** · **Для першого прототипу** (`pencil-logic/sherlock`) — Підказка як окрема сутність поза полем. [Джерело](<https://www.kaser.com/sherwin.html>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`dot-mark` — Прапорець, «?», крапка: позначка ставиться на клітину й знімається однією кнопкою, кілька видів перебираються по колу.

## Непевне
—

## Чернетка картки
```yaml
- clue-done-mark: "☘️ Позначити підказку опрацьованою ✍️ — Позначити підказку опрацьованою."
```
