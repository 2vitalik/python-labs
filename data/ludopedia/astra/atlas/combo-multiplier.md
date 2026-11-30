---
id: combo-multiplier
written: template
kind: catalog
name_ua: "Комбо-серії"
zone: game-logic/score
games: 77
coin: tin
coin_seen: {"wood": 1}
---
# Комбо-серії

## Суть
Серія подій без перерви множить очки: кожен наступний привид за один енерджайзер дає вдвічі більше (200 → 400 → 800 → 1600 у Pac-Man), вишні поспіль у Mr. Do!; серія обірвалась — множник скинувся. Збіги, що самі тривають після ходу, — «Каскад і ланцюг».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За яку подію і скільки очок нараховують | комбо, B2B · серія проходів · 10→200 за Mushlin в одній петлі | `falling-match/tetris` · `falling-match/lumines` · `maze-arcade/libble-rabble` |

У каталозі слотів немає. Для обговорення можна взяти вісь «за яку подію і скільки очок нараховують».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Детектор T-spin за трьома кутами + mini/proper + B2B/комбо (історія останнього руху, підрахунок кутів, стан серії). [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Lumines (Люмінес)** (`falling-match/lumines`) — Серія проходів. [Джерело](<https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion>)
3. **Libble Rabble** (`maze-arcade/libble-rabble`) — Mushlin — нешкідливий гриб; петля → очки + енергія. [Джерело](<https://en.wikipedia.org/wiki/Libble_Rabble>)
4. **Pengo** (`push-slide/pengo`) — Sno-Bee несеться блоком і гине при зупинці. [Джерело](<https://en.wikipedia.org/wiki/Pengo_(video_game)>)
5. **Rally-X** · **Для першого прототипу** (`maze-arcade/rally-x`) — Серія очок прапорців зі спец-множником ×2 і скиданням при смерті. [Джерело](<https://en.wikipedia.org/wiki/Rally-X>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`chain-reaction` — Після того як поле осіло, нові збіги зникають самі, без ходу гравця, і так доки є що прибрати.

## Непевне
—
