---
id: liar-clue
written: template
kind: new
name_ua: "Підказка-брехун ±1"
zone: game-logic/constraints
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Підказка-брехун ±1

## Суть
Підказка-брехун ±1. Один описаний варіант — «атоми-привиди, квота дана». Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку інформацію дає відповідь на хід | атоми-привиди, квота дана · Підказка-брехун ±1 · Частина підказок хибна за правилом-квотою | `pencil-logic/molekularis` · `hidden-deduction/14-minesweeper-variants` · `pencil-logic/usowan` |

Для чернетки можна взяти вісь «яку інформацію дає відповідь на хід».

## Приклади
1. **Molekularis (Молекуляріс)** (`pencil-logic/molekularis`) — Атом-привид (варіант) — насправді інший атом; кількість привидів дана. [Джерело](<https://www.janko.at/Raetsel/Molekularis/index.htm>)
2. **14 Minesweeper Variants** (`hidden-deduction/14-minesweeper-variants`) — Підказка-брехун ±1. [Джерело](<https://store.steampowered.com/app/1865060/>)
3. **Usowan (ウソワン)** (`pencil-logic/usowan`) — Частина підказок хибна за правилом-квотою. [Джерело](<https://www.nikoli.co.jp/en/puzzles/usowan/>)
4. **Yajisan-Kazusan (やじさんかずさん)** (`pencil-logic/yajisan-kazusan`) — Головне: клітинку з підказкою теж можна зафарбувати — тоді її число не діє (може бути і правдою, і брехнею). [Джерело](<https://en.wikipedia.org/wiki/Yajisan-Kazusan>)
5. **Liquidum** · **Для першого прототипу** (`pencil-logic/liquidum`) — Підказка акваріумів — скільки басейнів кожного обʼєму на полі. [Джерело](<https://store.steampowered.com/app/2716690/Liquidum/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-sum-clue` — Підказка збоку ряду чи стовпця задає суму або кількість у ньому, і гра перевіряє її після ходу (Kakuro, Skyscrapers, Hexcells).

## Непевне
—

## Чернетка картки
```yaml
- liar-clue: "🌳 Підказка-брехун ±1 ✍️ — Підказка-брехун ±1."
```
