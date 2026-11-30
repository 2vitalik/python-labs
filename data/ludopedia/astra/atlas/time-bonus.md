---
id: time-bonus
written: template
kind: catalog
name_ua: "Бонус за час"
zone: game-logic/score
games: 92
coin: wood
coin_seen: {"wood": 1}
---
# Бонус за час

## Суть
Наприкінці рівня залишок часу перетворюється на очки — що швидше пройшов, то більше; бонус видно в підсумку рівня. Сам відлік — «Вичерпано час» чи «Секундомір партії», окремі картки; тут — лише перетворення на очки.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За яку подію і скільки очок нараховують | margin time — бонус за час навпаки · спадний бонус Heading Out? · кадри за всі слова / +1 с у Soupagon | `falling-match/puyo-puyo` · `push-slide/kwirk` · `word-number/can-of-words` |

У каталозі слотів немає. Для обговорення можна взяти вісь «за яку подію і скільки очок нараховують».

## Приклади
1. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Margin time — бонус за час навпаки. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
2. **Kwirk (Puzzle Boy)** (`push-slide/kwirk`) — Difficulty-presets (Easy/Average/Hard), levels-sequential (Going Up?: 3×10 поверхів) + mode-time-attack (Heading Out?: обрана кількість з 99 кімнат на час). [Джерело](<https://en.wikipedia.org/wiki/Kwirk>)
3. **Can of Words** (`word-number/can-of-words`) — Кадри за всі слова / +1 с у Soupagon. [Джерело](<https://werxzy.itch.io/can-of-words>)
4. **Heiankyo Alien (Digger)** (`maze-arcade/heiankyo-alien`) — Очки, що падають з часом між падінням і засипанням (time-bonus на рівні однієї події). [Джерело](<https://en.wikipedia.org/wiki/Heiankyo_Alien>)
5. **Rally-X** · **Для першого прототипу** (`maze-arcade/rally-x`) — Пальне як таймер і водночас ціна дії (дим) з бонусом за залишок. [Джерело](<https://en.wikipedia.org/wiki/Rally-X>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`time-out` — Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash).

## Непевне
—
