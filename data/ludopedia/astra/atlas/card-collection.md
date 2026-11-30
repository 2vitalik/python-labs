---
id: card-collection
written: template
kind: new
name_ua: "Колекція карт гравця"
zone: interface/menus
games: 16
coin: tin
coin_seen: {}
---
# Колекція карт гравця

## Суть
Колекція карт гравця. Визнач, з якого стану відкривається екран, які дії на ньому доступні та куди вони повертають гравця.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | колода з колекції · Story Mode з прогресією й паками карт · Колекція карток персонажів за швидке проходження, галерея й дуель з анте | `tower-lanes/marvel-snap` · `board-digital/culdcept` · `falling-match/puzzle-link` |

Для чернетки можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Marvel Snap** (`tower-lanes/marvel-snap`) — Колода з колекції. [Джерело](<https://en.wikipedia.org/wiki/Marvel_Snap>)
2. **Culdcept** (`board-digital/culdcept`) — Story Mode з прогресією й паками карт; card-collection (~500 карт у Saga, 300+ видів у The First, 180 істот). [Джерело](<https://ja.wikipedia.org/wiki/カルドセプト>)
3. **Puzzle Link (Renketsu Puzzle Tsunagete Pon!)** (`falling-match/puzzle-link`) — Колекція карток персонажів за швидке проходження, галерея й дуель з анте. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Link>)
4. **Triple Triad** (`board-digital/triple-triad`) — Колекція карт між партіями, поповнюється виграшами. [Джерело](<https://na.finalfantasyxiv.com/lodestone/playguide/contentsguide/goldsaucer/tripletriad/>)
5. **Plants vs. Zombies Heroes** · **Для першого прототипу** (`tower-lanes/plants-vs-zombies-heroes`) — Колекція карт з рідкістю й сетами; щоденний виклик — наявний mode-daily. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_Heroes>)

## Ціна
Запропонована ціна — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`mode-select` — Екран-список варіантів перед грою: класика / на час / нескінченний / versus, легко–важко.

## Непевне
—

## Чернетка картки
```yaml
- card-collection: "🌳 Колекція карт гравця ✍️ — Колекція карт гравця."
```
