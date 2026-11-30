---
id: wrong-mark-lose
written: template
kind: catalog
name_ua: "Помилкова розмітка"
zone: game-logic/lose
games: 6
coin: tin
coin_seen: {}
---
# Помилкова розмітка

## Суть
Гра рахує хибні цифри чи позначки — ті, що не збігаються з розвʼязком: дійшов до ліміту — поразка; лічильник видно на екрані («Помилки: 2 / 3»). Скільки можна — параметр заявки.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | 3 помилки · хибна клітина · Гра стежить, чи хід випливав із логіки: за вгадування спершу попереджає,… | `pencil-logic/sudoku` · `word-number/number-munchers` · `hidden-deduction/patterna` |

У картці вже є `mistakes` (Помилок до поразки).

## Приклади
1. **Sudoku (Судоку, Number Place)** (`pencil-logic/sudoku`) — Ліміт 3 помилки + звірка з розвʼязком + daily з календарем. [Джерело](<https://sudoku.com/>)
2. **Number Munchers / Word Munchers** (`word-number/number-munchers`) — Модал «чому хибно» з поясненням правила — але найцінніше для освітньої гри. [Джерело](<https://en.wikipedia.org/wiki/Number_Munchers>)
3. **Patterna** (`hidden-deduction/patterna`) — Гра стежить, чи хід випливав із логіки: за вгадування спершу попереджає, потім рахує помилку. [Джерело](<https://store.steampowered.com/app/503860/>)
4. **Lexilotl: Crossword Puzzle Run** (`word-number/lexilotl`) — Промахи забирають спроби. [Джерело](<https://store.steampowered.com/app/4735750/Lexilotl_Crossword_Puzzle_Run/>)
5. **Picross-варіанти (Picross 3D, Round 2, Mega, Color, Clip)** · **Для першого прототипу** (`pencil-logic/picross-variants`) — З першої помилки. Рахунок: зірки (час + помилки) / очки (Round 2). [Джерело](<https://en.wikipedia.org/wiki/Picross_3D>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`leader-death-lose` — Познач сутність, від якої залежить поразка сторони.

## Непевне
—
