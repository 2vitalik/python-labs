---
id: level-solver
written: template
kind: catalog
name_ua: "Розвʼязувач"
zone: levels/solvability
games: 150
coin: gold
coin_seen: {}
---
# Розвʼязувач

## Суть
Гра сама знаходить розвʼязок рівня — ходи від старту до перемоги — і показує його чи підказує наступний хід; перебирає стани поля (BFS, A*, бектрекінг — у параметрі заявки). Мінімум — у стані все змінне (ящики, цифри, відкриті клітини), а не лише клітина гравця, і розвʼязано три рівні гри, зокрема найбільший. Шлях до клітини на незмінному полі — «Пошук шляху BFS / A*».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінюється на рівні | солвери · пазл · Гаус над GF(2) / Solve у Flip | `push-slide/sokoban` · `hidden-deduction/battleship` · `connect-rotate/lights-out` |

У картці вже є `algo` (Алгоритм).

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Level-solver (Rolling Stone, Festival/FESS, JSoko), оптимізатор розвʼязків, deadlock-detection з підсвіткою dead squares. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Battleship (Морський бій)** (`hidden-deduction/battleship`) — Пазл. [Джерело](<https://en.wikipedia.org/wiki/Battleship_(game)>)
3. **Lights Out** (`connect-rotate/lights-out`) — Show-solution (Tatham Flip Solve), custom-difficulty через розмір. [Джерело](<https://en.wikipedia.org/wiki/Lights_Out_(game)>)
4. **Countdown — numbers round / Countle** (`word-number/countdown-numbers`) — Асистент показує розвʼязок. [Джерело](<https://en.wikipedia.org/wiki/Countdown_(game_show)>)
5. **Three Musketeers (Три мушкетери)** · **Для першого прототипу** (`chess-abstract/three-musketeers`) — Undo, replay, розвʼязувач позицій (level-solver) як режим «задачі». [Джерело](<https://en.wikipedia.org/wiki/Three_Musketeers_(game)>)

## Ціна
Каталог — 🥇. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`chase-bfs` — Сутність іде до цілі найкоротшим шляхом в обхід стін — пошуком у ширину (BFS), A* чи Дейкстрою: ворог женеться за гравцем, аватар іде до клікнутої клітини.

## Непевне
—
