---
id: crossing-detection
written: template
kind: new
name_ua: "Перетини відрізків"
zone: game-logic/constraints
games: 17
coin: tin
coin_seen: {"tin": 1}
---
# Перетини відрізків

## Суть
Порівняй новий відрізок з уже прокладеними. Уточни окремо, чи спільний кінець вважається перетином.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які частини поля повинні бути з’єднані | Перетини відрізків · Перетин і накладання відрізків (орієнтації трійок точок, колінеарний випадок) · Самоперетин потоку від 15 панелей + «усе всередині петлі» (детекція перетину + заливка області) | `connect-rotate/shannon-switching` · `pencil-logic/angle-loop` · `tactics/la-pucelle-tactics` |

Для чернетки можна взяти вісь «які частини поля повинні бути з’єднані».

## Приклади
1. **Shannon switching game / Bridg-It (+ Untangle)** (`connect-rotate/shannon-switching`) — Untangle: перевірка перетину двох відрізків (векторний добуток) і підрахунок усіх перетинів — ; підсвітка ребер, що перетинаються. [Джерело](<https://en.wikipedia.org/wiki/Shannon_switching_game>)
2. **Angle Loop (鋭直鈍ループ)** (`pencil-logic/angle-loop`) — Перетин і накладання відрізків (орієнтації трійок точок, колінеарний випадок). [Джерело](<https://mathequalslove.net/angle-loop-puzzles/>)
3. **La Pucelle: Tactics** (`tactics/la-pucelle-tactics`) — Самоперетин потоку від 15 панелей + «усе всередині петлі» (детекція перетину + заливка області). [Джерело](<https://en.wikipedia.org/wiki/La_Pucelle:_Tactics>)
4. **Coffee Milk (コーヒー牛乳, Milchkaffee)** (`pencil-logic/coffee-milk`) — Перетини горизонтальних і вертикальних відрізків. [Джерело](<https://www.janko.at/Raetsel/Milchkaffee/index.htm>)
5. **Yajisan-Sokoban (Yajisoko)** · **Для першого прототипу** (`pencil-logic/yajisan-sokoban`) — Перевірка ліній: пряма, без гілок, без перетинів, з ящика. [Джерело](<https://deceptivepuzzles.wordpress.com/rules/yajisan-sokoban-rules/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`connectivity-check` — Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Непевне
—

## Чернетка картки
```yaml
- crossing-detection: "🌳 Перетини відрізків ✍️ — Порівняй новий відрізок з уже прокладеними."
```
