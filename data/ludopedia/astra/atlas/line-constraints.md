---
id: line-constraints
written: template
kind: new
name_ua: "Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between)"
zone: game-logic/constraints
games: 6
coin: tin
coin_seen: {}
---
# Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between)

## Суть
Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between). Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які значення треба зіставити | Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between) · Лінії (термометр, стрілка, whisper) · Region Sum» and custom: «суми відрізків лінії в різних регіонах не рівні» → ТО… | `pencil-logic/sudoku-variants` · `pencil-logic/sudoku-line-dot-variants` · `pencil-logic/sudoku-mansion` |

Для чернетки можна взяти вісь «які значення треба зіставити».

## Приклади
1. **Sudoku variants (варіанти судоку, Cracking the Cryptic / SudokuPad)** (`pencil-logic/sudoku-variants`) — Region Sum line — сегменти лінії, розрізані межами блоків, мають рівні суми. [Джерело](<https://sudokupad.app/plzx2drps0>)
2. **Sudoku line & dot variants (Thermo, Arrow, Kropki, German Whispers)** (`pencil-logic/sudoku-line-dot-variants`) — Лінії (термометр, стрілка, whisper) — послідовності ортогонально чи діагонально сусідніх клітинок поверх сітки; крапка (Kropki) — на ребрі між двома ортогональними сусідами. [Джерело](<https://www.gmpuzzles.com/blog/category/sudoku/thermo-sudoku/>)
3. **Sudoku Mansion** (`pencil-logic/sudoku-mansion`) — Region Sum» and custom: «суми відрізків лінії в різних регіонах не рівні» → ТО constraint_broken(region_sum). [Джерело](<https://steamdb.info/patchnotes/26494405/>)
4. **Sudokuvania: Digits of Despair** (`pencil-logic/sudokuvania`) — Строге зростання вздовж лінії (Thermo; повтор). [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000MQQ>)
5. **Sudoku Topology** · **Для першого прототипу** (`pencil-logic/sudoku-topology`) — Поверх — звичні модулі варіантного судоку: стрілки, термометри, клітки, X/V, білі й чорні крапки, Odd, German Whispers, Renban. [Джерело](<https://store.steampowered.com/app/3051910/Sudoku_Topology/>)

## Ціна
Запропонована ціна — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`dot-constraints` — Обмеження на ребрі (Kropki, XV).

## Непевне
—

## Чернетка картки
```yaml
- line-constraints: "🌳 Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between) ✍️ — Лінії-обмеження (thermo/whisper/renban/palindrome/region-sum/between)."
```
