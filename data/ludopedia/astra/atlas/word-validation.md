---
id: word-validation
written: template
kind: catalog
name_ua: "Перевірка слова словником"
zone: game-logic/constraints
games: 63
coin: tin
coin_seen: {"wood": 1}
---
# Перевірка слова словником

## Суть
Гра завантажує словник і перевіряє, що складене слово в ньому є: неіснуюче слово не зараховується (Scrabble, Wordle, Boggle).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб керування | клавіатура · дотик | `hidden-deduction/jotto` · `word-number/scrabble` |
| Умова або наслідок правила | Перевірка слова за словником · Word-lookup: значення зіграного слова зі словника (тап по слову) · словник у кінці книжки | `word-number/wordle` · `word-number/scrabble` · `pencil-logic/cert` |

У каталозі слотів немає. Для обговорення можна взяти вісь «спосіб керування».

## Приклади
1. **Wordle** (`word-number/wordle`) — Перевірка слова за словником. [Джерело](<https://en.wikipedia.org/wiki/Wordle>)
2. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Word-lookup: значення зіграного слова зі словника (тап по слову). [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
3. **CERT** (`pencil-logic/cert`) — Слово шукають у словнику наприкінці книжки: правильна стаття каже «(звідки &gt; куди)» — номер наступної сторінки. [Джерело](<https://tjm35.itch.io/cert>)
4. **Jotto** (`hidden-deduction/jotto`) — У цифровій версії ввести слово клавіатурою → перевірка словником → число поруч зі спробою; клік по літері алфавіту — позначити «нема / є» (pencil-marks). [Джерело](<https://en.wikipedia.org/wiki/Jotto>)
5. **Gridogram** · **Для першого прототипу** (`word-number/gridogram`) — Словник — слово без «звичайного» значення у Wiktionary відкидається. [Джерело](<https://www.gridogram.com/>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`word-reuse-ban` — Заборона повтору слова/префікса.

## Непевне
—
