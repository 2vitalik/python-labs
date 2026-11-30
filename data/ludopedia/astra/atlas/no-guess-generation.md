---
id: no-guess-generation
written: template
kind: catalog
name_ua: "Генерація без вгадування"
zone: levels/generation
games: 22
coin: gold
coin_seen: {"gold": 2}
---
# Генерація без вгадування

## Суть
Розкладка мін, яку можна розвʼязати лише логікою (Hexcells, Kaboom, Tatham Mines): генератор перевіряє її розвʼязувачем і переробляє, доки поле не відкриється від першого кліку до кінця. Мінімум — у розвʼязувача два правила (число = закриті сусіди; порівняння двох сусідніх чисел), поле 16×16 з 40 мінами — за кілька секунд. Безпечний перший клік — «Розкидання мін після першого кліку».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку властивість згенерованої задачі перевіряють | Генерація без вгадувань · Генератор з єдиним розвʼязком · Генерація без вгадувань: генеруй і перевіряй розвʼязувачем, перестав міни до успіху | `hidden-deduction/minesweeper` · `pencil-logic/tents` · `hidden-deduction/kaboom` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку властивість згенерованої задачі перевіряють».

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Генерація без вгадувань (згенерувати → прогнати солвер → перегенерувати/підправити). [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Tents (Tatham)** (`pencil-logic/tents`) — Генератор з єдиним розвʼязком; складність визначає глибину дедукцій, жоден рівень не вимагає вгадування (no-guess-generation). [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/tents.html>)
3. **Kaboom (+ LuckSweeper, Pure Skill Minesweeper, Tatham Mines — сапер, що карає або прощає вгадування)** (`hidden-deduction/kaboom`) — Генерація без вгадувань: генеруй і перевіряй розвʼязувачем, перестав міни до успіху. [Джерело](<https://pwmarcz.pl/kaboom/>)
4. **Minesweeper у вимірах: 4D Minesweeper, Tilesweeper, Timesweeper** (`hidden-deduction/minesweeper-dimensions`) — 4D: генерація no-guess-generation для 80+ готових пазлів. [Джерело](<https://store.steampowered.com/app/787980/>)
5. **BoomBoomBattle** · **Для першого прототипу** (`hidden-deduction/boomboombattle`) — Генерація полів без вгадування однакової складності. [Джерело](<https://unitendded.itch.io/boomboombattle>)

## Ціна
Каталог — 🥇. У файлах ігор — 🥇 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`mines-after-first-click` — Міни розкладаються не на старті, а після першого кліку — повз клітину кліку (часто й повз її сусідів, щоб одразу відкрилась область), тож перший клік ніколи не програє.

## Непевне
—
