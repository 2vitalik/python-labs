---
id: cell-coloring
written: template
kind: new
name_ua: "Кольорова розмітка клітинок"
zone: interface/input
games: 18
coin: wood
coin_seen: {"wood": 1}
---
# Кольорова розмітка клітинок

## Суть
Гравець задає колір окремій клітині. Збережи значення незалежно від палітри екрана, щоб правило могло порівнювати кольори різних клітин.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що позначає колір клітини | Кольорова розмітка клітинок · Солвер: перебір 4^36 неможливий · Кольорова точка — ≥ 1 сусід цього кольору; k точок одного кольору — ≥ k сусідів | `pencil-logic/sudoku` · `word-number/the-stupefying-sweater` · `hidden-deduction/ryb` |

Для чернетки можна взяти вісь «що позначає колір клітини».

## Приклади
1. **Sudoku (Судоку, Number Place)** (`pencil-logic/sudoku`) — Кольорова розмітка клітинок. [Джерело](<https://sudoku.com/>)
2. **The Stupefying Sweater** (`word-number/the-stupefying-sweater`) — Солвер: перебір 4^36 неможливий; кандидати — підрядки рядків/стовпців зі словника кольорових слів, далі точне покриття видимих літер. [Джерело](<https://jinandangor.itch.io/the-stupefying-sweater>)
3. **RYB** (`hidden-deduction/ryb`) — Кольорова точка — ≥ 1 сусід цього кольору; k точок одного кольору — ≥ k сусідів. [Джерело](<https://fleb.itch.io/ryb>)
4. **Detektivschach (Detective Chess)** (`pencil-logic/detective-chess`) — Шари: позначені клітинки (рамка) · числові клітинки · фігури гравця · кольорові маркери. [Джерело](<https://www.janko.at/Raetsel/Detektivschach/index.htm>)
5. **Sudoku variants (варіанти судоку, Cracking the Cryptic / SudokuPad)** · **Для першого прототипу** (`pencil-logic/sudoku-variants`) — Ще одна функція перевірки над набором клітинок. [Джерело](<https://sudokupad.app/plzx2drps0>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`cell-shade-toggle` — Дія над клітиною змінює її позначку.

## Непевне
—

## Чернетка картки
```yaml
- cell-coloring: "☘️ Кольорова розмітка клітинок ✍️ — Гравець задає колір окремій клітині."
```
