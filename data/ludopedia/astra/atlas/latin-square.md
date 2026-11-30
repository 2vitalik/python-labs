---
id: latin-square
written: template
kind: new
name_ua: "Кожна цифра раз у рядку й стовпці"
zone: game-logic/constraints
games: 12
coin: wood
coin_seen: {"wood": 2}
---
# Кожна цифра раз у рядку й стовпці

## Суть
Кожна цифра раз у рядку й стовпці. Один описаний варіант — «Латинський квадрат N×N без блоків». Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка властивість об’єднує групу клітин | Кожна цифра раз у рядку й стовпці · Латинський квадрат N×N без блоків · кожне число рівно раз | `pencil-logic/kenken` · `pencil-logic/sudoku-line-dot-variants` · `pencil-logic/karakiri` |

Для чернетки можна взяти вісь «яка властивість об’єднує групу клітин».

## Приклади
1. **KenKen (Keen, CalcuDoku, Кенкен)** (`pencil-logic/kenken`) — Гравець вписує цифри 1…n так, щоб у кожному рядку й стовпці кожна цифра була рівно раз (латинський квадрат), а цифри кожної клітки давали ціль своєю операцією. [Джерело](<https://en.wikipedia.org/wiki/KenKen>)
2. **Sudoku line & dot variants (Thermo, Arrow, Kropki, German Whispers)** (`pencil-logic/sudoku-line-dot-variants`) — Сітка 9×9 з рядками, стовпцями й блоками 3×3 (GM Puzzles); puzz.link Kropki — латинський квадрат N×N без блоків, цифри 1…N. [Джерело](<https://www.gmpuzzles.com/blog/category/sudoku/thermo-sudoku/>)
3. **Karakiri** (`pencil-logic/karakiri`) — Гравець вписує в кожну порожню клітинку число з діапазону 1…N так, щоб на кожному колі й кожній прямій кожне число було рівно раз. [Джерело](<https://www.janko.at/Raetsel/Karakiri/index.htm>)
4. **Suraido (スライド)** (`pencil-logic/suraido`) — Решту поля заповнити так, щоб у кожному рядку, стовпці й блоці кожна цифра 1–9 була рівно раз. [Джерело](<https://www.janko.at/Raetsel/Suraido/index.htm>)
5. **Magic and Latin squares (Магічний і латинський квадрати)** · **Для першого прототипу** (`pencil-logic/magic-latin-squares`) — Символ (латинський) — кожен рівно раз у рядку й стовпці. [Джерело](<https://en.wikipedia.org/wiki/Magic_square>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`square-detection` — Пошук повного квадрата k×k.

## Непевне
—

## Чернетка картки
```yaml
- latin-square: "☘️ Кожна цифра раз у рядку й стовпці ✍️ — Кожна цифра раз у рядку й стовпці."
```
