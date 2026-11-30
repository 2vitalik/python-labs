---
id: irregular-regions
written: template
kind: new
name_ua: "Нерегулярні регіони (Jigsaw)"
zone: levels/format
games: 24
coin: tin
coin_seen: {"tin": 1}
---
# Нерегулярні регіони (Jigsaw)

## Суть
Запиши для кожної клітини ідентифікатор її області. Перевірка збере клітини однієї області навіть тоді, коли вони утворюють непрямокутну фігуру.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як визначають межу регіону | Поле — сітка 9×9 (іноді 6×6, 8×8) з доменами судоку · Прямокутна сітка · Прямокутна сітка W×H, повністю розбита на кімнати довільної форми (поліоміно) | `pencil-logic/sudoku-variants` · `pencil-logic/usowan` · `pencil-logic/ripple-effect` |

Для чернетки можна взяти вісь «як визначають межу регіону».

## Приклади
1. **Sudoku variants (варіанти судоку, Cracking the Cryptic / SudokuPad)** (`pencil-logic/sudoku-variants`) — Поле — сітка 9×9 (іноді 6×6, 8×8) з доменами судоку; Jigsaw замінює блоки нерегулярними регіонами. [Джерело](<https://sudokupad.app/plzx2drps0>)
2. **Usowan (ウソワン)** (`pencil-logic/usowan`) — Прямокутна сітка; кімнати — у Nikoli прямокутники в товстих рамках, puzz.link дозволяє будь-яку форму. [Джерело](<https://www.nikoli.co.jp/en/puzzles/usowan/>)
3. **Ripple Effect (Hakyuu Kouka)** (`pencil-logic/ripple-effect`) — Прямокутна сітка W×H, повністю розбита на кімнати довільної форми (поліоміно). [Джерело](<https://www.nikoli.co.jp/en/puzzles/ripple_effect/>)
4. **Remembered Length** (`pencil-logic/remembered-length`) — Прямокутна сітка, розбита на нерегулярні регіони; можуть бути зафарбовані клітинки (петля їх оминає). [Джерело](<https://arxiv.org/html/2510.21938v2>)
5. **Tilepaint (タイルペイント, Tairupeinto)** · **Для першого прототипу** (`pencil-logic/tilepaint`) — Поле розрізане жирними лініями на «плитки» (області довільної форми). [Джерело](<https://www.nikoli.co.jp/en/puzzles/tilepaint/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`region-quota` — Рівно N обʼєктів у кожній зоні.

## Непевне
—

## Чернетка картки
```yaml
- irregular-regions: "🌳 Нерегулярні регіони (Jigsaw) ✍️ — Запиши для кожної клітини ідентифікатор її області."
```
