---
id: single-loop-check
written: template
kind: catalog
name_ua: "Перевірка однієї петлі"
zone: game-logic/constraints
games: 22
coin: bronze
coin_seen: {"tin": 1, "bronze": 3}
---
# Перевірка однієї петлі

## Суть
Гра перевіряє, що проведені лінії складають рівно одну замкнену петлю без розгалужень і перетинів (Slitherlink, Masyu). Одна петля — це вже одна звʼязна мережа: «Перевірка звʼязності» на тому самому пазлі входить сюди, заявляється одна з двох.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Геометрія | зв’язна область · контур | `pencil-logic/slitherlink` · `falling-match/dots-two-dots` |
| Умова або наслідок правила | Одна петля: ступені вершин і звʼязність · замкнений контур · пазли | `pencil-logic/slitherlink` · `falling-match/dots-two-dots` · `connect-rotate/tantrix` |

У каталозі слотів немає. Для обговорення можна взяти вісь «геометрія».

## Приклади
1. **Slitherlink (Слізерлінк, Loopy, Fences)** (`pencil-logic/slitherlink`) — Одна петля: ступені вершин і звʼязність. [Джерело](<https://en.wikipedia.org/wiki/Slitherlink>)
2. **Dots / Two Dots** (`falling-match/dots-two-dots`) — Ядро — замкнений контур: якщо лінія повернулась у свою точку (квадрат 2×2 чи більший контур), зникають усі точки цього кольору на полі. [Джерело](<https://en.wikipedia.org/wiki/Dots_(video_game)>)
3. **Tantrix** (`connect-rotate/tantrix`) — Пазли. [Джерело](<https://en.wikipedia.org/wiki/Tantrix>)
4. **Scrin (スクリン, «Екран»)** (`pencil-logic/scrin`) — Кільце (цикл на графі дотиків, а не на ребрах сітки). [Джерело](<https://www.janko.at/Raetsel/Scrin/index.htm>)
5. **Simon Tatham's Portable Puzzle Collection** · **Для першого прототипу** (`pencil-logic/tatham-collection`) — Є в slitherlink. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 1 · 🥉 3. Серед оцінок є така сама монетка.

## Сусіди
`connectivity-check` — Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Непевне
—
