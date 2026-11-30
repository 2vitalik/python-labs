---
id: clue-greying
written: template
kind: new
name_ua: "Виконані підказки сіріють"
zone: interface/hud
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Виконані підказки сіріють

## Суть
Виконані підказки сіріють. Один описаний варіант — «виконані числа сіріють». Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини або фігури позначає індикатор | виконані числа сіріють · Виконані числа підказки сіріють поодинці · Виконані підказки сіріють | `pencil-logic/shinro` · `pencil-logic/squarecells` · `pencil-logic/nonogram` |

Для чернетки можна взяти вісь «які клітини або фігури позначає індикатор».

## Приклади
1. **Shinro (しんろ)** (`pencil-logic/shinro`) — Game-screen (plays.org): поле з числами зверху й ліворуч, timer-elapsed ліворуч, кнопки Pause / Reset / Query, перемикачі звуку й музики, повний екран; виконані числа сіріють. [Джерело](<https://en.wikipedia.org/wiki/Shinro>)
2. **SquareCells** (`pencil-logic/squarecells`) — Серія-підказка «a b c» — групи візерунка в лінії по порядку; кожне число сіріє, коли його серію виконано. [Джерело](<https://store.steampowered.com/app/416770/SquareCells/>)
3. **Nonogram (Японський кросворд, Picross, Griddlers, Hanjie)** (`pencil-logic/nonogram`) — Виконані підказки сіріють. [Джерело](<https://en.wikipedia.org/wiki/Nonogram>)
4. **CrossCells** (`pencil-logic/crosscells`) — Підказку виконано. [Джерело](<https://store.steampowered.com/app/632000/CrossCells/>)
5. **Homgard** · **Для першого прототипу** (`pencil-logic/homgard`) — Перемога: усі підказки й кольорові правила виконано. [Джерело](<https://store.steampowered.com/app/4287570/Homgard/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-sum-clue` — Підказка збоку ряду чи стовпця задає суму або кількість у ньому, і гра перевіряє її після ходу (Kakuro, Skyscrapers, Hexcells).

## Непевне
—

## Чернетка картки
```yaml
- clue-greying: "🌳 Виконані підказки сіріють ✍️ — Виконані підказки сіріють."
```
