---
id: path-drawing
written: template
kind: catalog
name_ua: "Малювання шляху drag-ом"
zone: interface/input
games: 86
coin: tin
coin_seen: {"tin": 4}
---
# Малювання шляху drag-ом

## Суть
Flow Free, Cosmic Express, LYNE, Puzzle & Dragons: шлях по сусідніх клітинах. Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · підсвітка | `pencil-logic/counterfill` · `board-digital/bosk` |
| Що бачить або робить гравець | протягнути від дерева, допустимі наступні клітини підсвічені, ціна перекриття… · Малювання шляху drag-ом по клітинах · лінія по сусідніх клітинах | `board-digital/bosk` · `connect-rotate/cosmic-express` · `pencil-logic/counterfill` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Bosk** (`board-digital/bosk`) — У цифровій версії Шлях — path-drawing: протягнути від дерева, допустимі наступні клітини підсвічені, ціна перекриття показана над купкою; path-preview рахує, скільки листків лишиться. [Джерело](<https://www.ultraboardgames.com/bosk/game-rules.php>)
2. **Cosmic Express** (`connect-rotate/cosmic-express`) — Малювання шляху drag-ом по клітинах. [Джерело](<https://store.steampowered.com/app/583270/Cosmic_Express/>)
3. **Counterfill** (`pencil-logic/counterfill`) — У цифровій версії Drag по сусідніх клітинах — лінія; лічильник ходів поруч із номером. [Джерело](<https://permatemp.itch.io/counterfill>)
4. **The Settlers II (Die Siedler II)** (`build-sim/settlers-2`) — Дорога: від прапорця крок за кроком по сусідніх вузлах до іншого прапорця або авто-маршрут між двома прапорцями. [Джерело](<https://en.wikipedia.org/wiki/The_Settlers_II>)
5. **Katti** · **Для першого прототипу** (`push-slide/katti`) — ЛКМ: провести шлях кота по плитках, клікнути плитку й місце для переїзду. [Джерело](<https://kultisti.itch.io/katti>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`path-cut` — Намальований шлях можна вкоротити: повернення по ньому стирає хвіст, а перетин чужої лінії обриває її (Flow Free).

## Непевне
Каталог позначає цю картку як архівну.
