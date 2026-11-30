---
id: remaining-counter
written: template
kind: catalog
name_ua: "Лишилось: мін/точок/ворогів"
zone: interface/hud
games: 51
coin: wood
coin_seen: {}
---
# Лишилось: мін/точок/ворогів

## Суть
Лишилось: мін/точок/ворогів. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку величину показують і коли вона змінюється | раундів (біла цифра ліворуч унизу) · скільки слів лишилось · монстрів, здоровʼя | `maze-arcade/snafu` · `word-number/quartiles` · `hidden-deduction/cavern-sweeper` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку величину показують і коли вона змінюється».

## Приклади
1. **Snafu (Intellivision)** (`maze-arcade/snafu`) — Game-screen: поле; HUD — score кожної лінії в її кольорі вздовж низу, remaining-counter раундів (біла цифра ліворуч унизу). [Джерело](<https://en.wikipedia.org/wiki/Snafu_(video_game)>)
2. **Apple News+ Quartiles** (`word-number/quartiles`) — Words Found — після Expert показує, скільки слів лишилось. [Джерело](<https://www.cultofmac.com/how-to/quartiles>)
3. **Cavern Sweeper** (`hidden-deduction/cavern-sweeper`) — Game-screen: поле, таймер, remaining-counter монстрів, здоровʼя. [Джерело](<https://hempuli.itch.io/cavern-sweeper>)
4. **Peg solitaire (Пег-солітер)** (`chess-abstract/peg-solitaire`) — Рахунок — remaining-counter кілочків (менше — краще). [Джерело](<https://en.wikipedia.org/wiki/Peg_solitaire>)
5. **Non-Euclidean Minesweeper** · **Для першого прототипу** (`hidden-deduction/non-euclidean-minesweeper`) — Лишилось безпечних клітин (на відміну від remaining-counter мін). [Джерело](<https://store.steampowered.com/app/3380320/NonEuclidean_Minesweeper/>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`goal-counter` — Скільки лишилось зібрати, знищити чи знайти: точок, ворогів, мін (міни − прапорці).

## Непевне
Каталог позначає цю картку як архівну.
