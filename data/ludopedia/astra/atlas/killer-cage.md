---
id: killer-cage
written: template
kind: new
name_ua: "Клітка з сумою"
zone: game-logic/constraints
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Клітка з сумою

## Суть
Клітка з сумою. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка властивість об’єднує групу клітин | Пунктирна рамка обмежує групу клітин · Killer-клітка · Kropki-крапка · Hitpoint Arrow · Quadruple · Antiknight · Killer-клітка — сума цифр = числу, без повторів | `pencil-logic/sudoku-variants` · `pencil-logic/sudoku-mansion` · `pencil-logic/sudoku-topology` |

Для чернетки можна взяти вісь «яка властивість об’єднує групу клітин».

## Приклади
1. **Sudoku variants (варіанти судоку, Cracking the Cryptic / SudokuPad)** (`pencil-logic/sudoku-variants`) — Пунктирна рамка обмежує групу клітин. Цифри у ній мають бути різними й у сумі дати число у верхньому лівому куті. [Джерело](<https://sudokupad.app/plzx2drps0>)
2. **Sudoku Mansion** (`pencil-logic/sudoku-mansion`) — Killer-клітка · Kropki-крапка · Hitpoint Arrow · Quadruple · Antiknight — стандартні модулі варіантного судоку. [Джерело](<https://steamdb.info/patchnotes/26494405/>)
3. **Sudoku Topology** (`pencil-logic/sudoku-topology`) — Killer-клітка — сума цифр = числу, без повторів. [Джерело](<https://store.steampowered.com/app/3051910/Sudoku_Topology/>)
4. **Sudokuvania: Digits of Despair** (`pencil-logic/sudokuvania`) — Шари клітинки: туман (над усім) · цифра/олівці/колір · елементи підказок (лінії, крапки, клітки, стрілки) · Boss Cell з емодзі-бісом. [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000MQQ>)
5. **CrossCells** · **Для першого прототипу** (`pencil-logic/crosscells`) — Рамка-регіон — сума чи кількість залишених плиток усередині. [Джерело](<https://store.steampowered.com/app/632000/CrossCells/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-constraints` — Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between).

## Непевне
—

## Чернетка картки
```yaml
- killer-cage: "🥉 Клітка з сумою ✍️ — Клітка з сумою."
```
