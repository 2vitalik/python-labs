---
id: dot-constraints
written: template
kind: new
name_ua: "Обмеження на ребрі (Kropki, XV)"
zone: game-logic/constraints
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Обмеження на ребрі (Kropki, XV)

## Суть
Обмеження на ребрі (Kropki, XV). Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які значення треба зіставити | У варіанті Kropki біла крапка між клітинами означає послідовні цифри, а чорна задає відношення 1… · Лінії (термометр, стрілка, whisper) · Killer-клітка · Kropki-крапка · Hitpoint Arrow · Quadruple · Antiknight | `pencil-logic/sudoku-variants` · `pencil-logic/sudoku-line-dot-variants` · `pencil-logic/sudoku-mansion` |

Для чернетки можна взяти вісь «які значення треба зіставити».

## Приклади
1. **Sudoku variants (варіанти судоку, Cracking the Cryptic / SudokuPad)** (`pencil-logic/sudoku-variants`) — У варіанті Kropki біла крапка між клітинами означає послідовні цифри, а чорна задає відношення 1 до 2. [Джерело](<https://sudokupad.app/plzx2drps0>)
2. **Sudoku line & dot variants (Thermo, Arrow, Kropki, German Whispers)** (`pencil-logic/sudoku-line-dot-variants`) — Лінії (термометр, стрілка, whisper) — послідовності ортогонально чи діагонально сусідніх клітинок поверх сітки; крапка (Kropki) — на ребрі між двома ортогональними сусідами. [Джерело](<https://www.gmpuzzles.com/blog/category/sudoku/thermo-sudoku/>)
3. **Sudoku Mansion** (`pencil-logic/sudoku-mansion`) — Killer-клітка · Kropki-крапка · Hitpoint Arrow · Quadruple · Antiknight — стандартні модулі варіантного судоку. [Джерело](<https://steamdb.info/patchnotes/26494405/>)
4. **Sudokuvania: Digits of Despair** (`pencil-logic/sudokuvania`) — Елемент підказки (лінія, крапка, клітка, стрілка, ліхтар, кодекс) — обмежує цифри, але «мертвий», доки правило не вивчене. [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000MQQ>)
5. **Sudoku Topology** · **Для першого прототипу** (`pencil-logic/sudoku-topology`) — Біла / чорна крапка — різниця 1 / відношення 1:2. [Джерело](<https://store.steampowered.com/app/3051910/Sudoku_Topology/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-constraints` — Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between).

## Непевне
—

## Чернетка картки
```yaml
- dot-constraints: "🌳 Обмеження на ребрі (Kropki, XV) ✍️ — Обмеження на ребрі (Kropki, XV)."
```
