---
id: telegraphed-intents
written: template
kind: catalog
name_ua: "Ворог оголошує хід наперед"
zone: entities/combat
games: 37
coin: bronze
coin_seen: {"bronze": 1}
---
# Ворог оголошує хід наперед

## Суть
Ворог обирає дію на хід раніше й наступного ходу виконує саме її, не переобираючи: гравець відійшов — удар падає на порожню клітину чи на того, хто там опинився (Into the Breach). Позначка на полі — «Куди вдарить ворог наступного ходу».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · підсвітка · шкала | `falling-match/puzzle-and-dragons` · `tactics/into-the-breach` · `roguelike/ringfall` |
| Об’єкт і його поведінка | оголошені атаки · слоти Build/Ravage показують наступні дії · лічильник ходів ворога | `tactics/into-the-breach` · `tower-lanes/spirit-island` · `falling-match/puzzle-and-dragons` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Into the Breach** (`tactics/into-the-breach`) — На початку ходу гравця всі атаки ворогів уже оголошені (стрілки й підсвітки на клітинах) — гравець бачить майбутнє і має так зсунути ворогів, щоб удари пішли в порожнечу, в інших ворогів чи у воду. [Джерело](<https://www.ludo.guide/guide/into-the-breach/game-mechanics>)
2. **Spirit Island** (`tower-lanes/spirit-island`) — Слоти Build/Ravage показують наступні дії. [Джерело](<https://en.wikipedia.org/wiki/Spirit_Island_(board_game)>)
3. **Puzzle & Dragons (PAD, Пазли і Дракони)** (`falling-match/puzzle-and-dragons`) — Інформація часткова: майбутні кулі skyfall невідомі; лічильник ходів до атаки ворога видно (telegraphed-intents), а що саме він зробить — частково. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_%26_Dragons>)
4. **Devil World** (`maze-arcade/devil-world`) — Видимий намір зміни поля (жест Деві) як підказка гравцю. [Джерело](<https://en.wikipedia.org/wiki/Devil_World>)
5. **Ringfall** · **Для першого прототипу** (`roguelike/ringfall`) — Вогняна смуга — позначена за хід до спалаху; зникає, якщо вбити дракона. [Джерело](<https://helmworkshop.itch.io/ringfall/devlog/1748626/020-released>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`telegraph-marker` — Перед ходом ворога на полі позначено, куди він вдарить чи піде наступного ходу, — гравець встигає відійти (Into the Breach).

## Непевне
—
