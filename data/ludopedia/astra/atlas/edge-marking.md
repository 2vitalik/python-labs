---
id: edge-marking
written: template
kind: catalog
name_ua: "Розмітка ребер"
zone: interface/input
games: 46
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Розмітка ребер

## Суть
Клік ставить чи прибирає лінію на ребрі між клітинами, а ще один — хрестик «тут лінії нема» (Slitherlink, Masyu).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · підсвітка | `board-digital/agricola-farm-grid` · `chess-abstract/dots-and-boxes` |
| Що бачить або робить гравець | Розмітка ребер (лінія / хрестик) · ), лічильник парканів і дерева, підсвітка замкнених областей і помилки… · хід = провести ребро | `pencil-logic/slitherlink` · `board-digital/agricola-farm-grid` · `chess-abstract/dots-and-boxes` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Slitherlink (Слізерлінк, Loopy, Fences)** (`pencil-logic/slitherlink`) — Ліва/права кнопка по ребру (лінія/хрестик) з вибором найближчого ребра до курсора. [Джерело](<https://en.wikipedia.org/wiki/Slitherlink>)
2. **Agricola — сітка ферми (Агрікола)** (`board-digital/agricola-farm-grid`) — ), лічильник парканів і дерева, підсвітка замкнених областей і помилки «контур відкритий». [Джерело](<https://www.ultraboardgames.com/agricola/actions.php>)
3. **Dots and Boxes (Крапки й квадрати)** (`chess-abstract/dots-and-boxes`) — У цифровій версії Наведення на проміжок між двома крапками підсвічує ребро-кандидат (edge-hover); клік — провести. [Джерело](<https://en.wikipedia.org/wiki/Dots_and_boxes>)
4. **Molekularis (Молекуляріс)** (`pencil-logic/molekularis`) — У цифровій версії клік по пунктирному ребру — кратність по колу, правий клік — назад; перевірка за кнопкою; undo. [Джерело](<https://www.janko.at/Raetsel/Molekularis/index.htm>)
5. **Tiny Islands** · **Для першого прототипу** (`board-digital/tiny-islands`) — Контур берега — замкнена лінія по ребрах; пробіл чи ПКМ стирають поточний контур. [Джерело](<https://dr-d-king.itch.io/tiny-islands>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка.

## Сусіди
`cell-coloring` — Гравець задає колір окремій клітині.

## Непевне
—
