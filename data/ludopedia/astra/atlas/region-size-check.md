---
id: region-size-check
written: template
kind: new
name_ua: "Число = розмір компоненти"
zone: game-logic/constraints
games: 15
coin: tin
coin_seen: {"tin": 4}
---
# Число = розмір компоненти

## Суть
Число = розмір компоненти. Один описаний варіант — «Розмір компонент і одна підказка на компоненту». Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що рахує підказка і в яких клітинах | Число = розмір компоненти · Біла точка: розмір компоненти одного кольору (flood fill) · Розмір компонент і одна підказка на компоненту | `pencil-logic/nodes-of-a-feather` · `hidden-deduction/ryb` · `pencil-logic/nurikabe` |

Для чернетки можна взяти вісь «що рахує підказка і в яких клітинах».

## Приклади
1. **Nodes of a Feather** (`pencil-logic/nodes-of-a-feather`) — Перевірка розміру компоненти BFS для кожного числа. [Джерело](<https://sharkwithlasers.itch.io/nodes-of-a-feather>)
2. **RYB** (`hidden-deduction/ryb`) — Біла точка: розмір компоненти одного кольору (flood fill). [Джерело](<https://fleb.itch.io/ryb>)
3. **Nurikabe (Нурікабе, Islands in the Stream)** (`pencil-logic/nurikabe`) — Число (підказка) — завжди біле; = розмір свого острова. [Джерело](<https://www.nikoli.co.jp/en/puzzles/nurikabe/>)
4. **Shikaku (Шікаку, Rectangles, Divide by Box)** (`pencil-logic/shikaku`) — Області з ребер через flood fill + «одне число, площа = N» (є пропозиція +region-size-check). [Джерело](<https://www.nikoli.co.jp/en/puzzles/shikaku/>)
5. **Fields (Inkwell Games)** · **Для першого прототипу** (`pencil-logic/inkwell-fields`) — Обмеження: region_size(field_of_clue, n) — розмір поля дорівнює числу. [Джерело](<https://daverupert.com/2025/11/inkwell-games/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shape-identity-check` — Звʼязна група = форма з набору з точністю до поворотів/дзеркал.

## Непевне
—

## Чернетка картки
```yaml
- region-size-check: "🌳 Число = розмір компоненти ✍️ — Число = розмір компоненти."
```
