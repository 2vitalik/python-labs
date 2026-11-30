---
id: unsolvable-states
written: template
kind: catalog
name_ua: "Виявлення нерозвʼязних станів"
zone: levels/solvability
games: 22
coin: gold
coin_seen: {}
---
# Виявлення нерозвʼязних станів

## Суть
Deadlock під час гри. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які стани і переходи перевіряє розв’язувач | Ворогів, часу і випадковості нема · розвʼязувачі спільноти · pagoda-відсікання | `push-slide/sokoban` · `connect-rotate/eternity-ii` · `chess-abstract/peg-solitaire` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які стани і переходи перевіряє розв’язувач».

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Ворогів, часу і випадковості нема — уся складність у тому, що необережний поштовх створює deadlock: ящик більше ніколи не дійде до цілі, і рівень стає нерозвʼязним. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Eternity II** (`connect-rotate/eternity-ii`) — Спільнота: відкриті розвʼязувачі й редактори, онлайн-візуалізатор розкладів (auto-solve, share-code розкладу). [Джерело](<https://en.wikipedia.org/wiki/Eternity_II_puzzle>)
3. **Peg solitaire (Пег-солітер)** (`chess-abstract/peg-solitaire`) — Pagoda function: ваги клітин, сума яких не зростає від стрибка, — доказ нерозвʼязності позиції, відсікання в розвʼязувачі. [Джерело](<https://en.wikipedia.org/wiki/Peg_solitaire>)
4. **Spellsy** (`word-number/spellsy`) — Поразка: нема (глухий кут лікується undo, підказка сама радить undo). [Джерело](<https://youre-a-lemon-games.itch.io/spellsy>)
5. **Ice-sliding puzzles (Inertia і жанр «ковзай до упору»)** · **Для першого прототипу** (`push-slide/ice-sliding-puzzles`) — Після ходу не за стрілкою стрілки показуються, лише якщо пазл ще розвʼязний. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/inertia.html>)

## Ціна
Каталог — 🥇. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`cycle-detection` — Виявлення циклу станів і перемотка.

## Непевне
Каталог позначає цю картку як архівну.
