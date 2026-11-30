---
id: pipe-connectors
written: template
kind: catalog
name_ua: "Плитка-зʼєднувач з портами"
zone: entities/state
games: 44
coin: tin
coin_seen: {"wood": 6, "tin": 2}
---
# Плитка-зʼєднувач з портами

## Суть
У плитки є виходи на 1–4 боки; дві сусідні плитки зʼєднані, коли їхні виходи дивляться один на одного — так складаються труби й дроти (Pipe Mania, Net). Чи все зʼєднано в одну мережу — «Перевірка звʼязності».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Геометрія | ряд або стовпець · зв’язна область | `roguelike/slidemaze` · `thinky/nuworm` |
| Об’єкт і його поведінка | Плитка-зʼєднувач з портами · відрізок з двома виходами · отвори-порти блоків | `connect-rotate/pipe-mania` · `board-digital/avenue` · `thinky/nuworm` |

У каталозі слотів немає. Для обговорення можна взяти вісь «геометрія».

## Приклади
1. **Pipe Mania (Pipe Dream)** (`connect-rotate/pipe-mania`) — Плитка-зʼєднувач з портами. [Джерело](<https://en.wikipedia.org/wiki/Pipe_Mania>)
2. **Avenue** (`board-digital/avenue`) — Відрізок як «плитка з двома портами» без повороту + BFS по клітинах від ферми з перевіркою, що порти сусідніх клітин збігаються. [Джерело](<https://www.ultraboardgames.com/avenue/game-rules.php>)
3. **nuworm** (`thinky/nuworm`) — Блок із портами (4 біти) і злиття «отвір до отвору» з перерахунком компонент звʼязності. [Джерело](<https://cubestudio.itch.io/nuworm>)
4. **SlideMaze** (`roguelike/slidemaze`) — Плитка-коридор — зсувається разом зі своїм рядом / стовпцем. [Джерело](<https://squaredev.itch.io/slidemaze>)
5. **Railway Islands - Puzzle (+ Railway Islands 2)** · **Для першого прототипу** (`connect-rotate/railway-islands`) — Гекс з колією — міняється місцями з іншим гексом; повертається колесом миші. [Джерело](<https://store.playstation.com/en-us/concept/10005585>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 6 · 🌳 2. Серед оцінок є така сама монетка.

## Сусіди
`connectivity-check` — Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Непевне
—
