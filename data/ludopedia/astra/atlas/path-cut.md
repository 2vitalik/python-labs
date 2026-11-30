---
id: path-cut
written: template
kind: catalog
name_ua: "Відкат шляху до клітини"
zone: interface/input
games: 42
coin: tin
coin_seen: {"tin": 3}
---
# Відкат шляху до клітини

## Суть
Намальований шлях можна вкоротити: повернення по ньому стирає хвіст, а перетин чужої лінії обриває її (Flow Free).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | drag по банках з обрізанням · крок назад згортає хвіст · протягування й стирання | `word-number/can-of-words` · `roguelike/fidel-dungeon-rescue` · `connect-rotate/crossing-chains` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **Can of Words** (`word-number/can-of-words`) — Поточний шлях — лінія й кружки між банками; повернення на вже взяту банку обрізає хвіст. [Джерело](<https://werxzy.itch.io/can-of-words>)
2. **Fidel Dungeon Rescue** (`roguelike/fidel-dungeon-rescue`) — Попередня на повідці» → ТО undo(1) (крок назад згортає повідець). [Джерело](<https://store.steampowered.com/app/573170/Fidel_Dungeon_Rescue/>)
3. **Crossing Chains** (`connect-rotate/crossing-chains`) — Протягування ланцюга від голови зі стиранням хвоста при поверненні (картки path-drawing, path-cut). [Джерело](<https://store.steampowered.com/app/3565250/Crossing_Chains/>)
4. **Libble Rabble** (`maze-arcade/libble-rabble`) — Changer міняє місцями два аватари — ; Shears ріже лінію → нова пряма. [Джерело](<https://en.wikipedia.org/wiki/Libble_Rabble>)
5. **Pepper II** · **Для першого прототипу** (`maze-arcade/pepper-ii`) — Стерти незавершений слід (повернення назад, Whippersnapper). [Джерело](<https://en.wikipedia.org/wiki/Pepper_II>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`path-drawing` — Flow Free, Cosmic Express, LYNE, Puzzle & Dragons: шлях по сусідніх клітинах.

## Непевне
—
