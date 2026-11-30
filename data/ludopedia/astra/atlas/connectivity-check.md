---
id: connectivity-check
written: template
kind: catalog
name_ua: "Перевірка звʼязності"
zone: game-logic/constraints
games: 117
coin: bronze
coin_seen: {"tin": 3, "bronze": 4}
---
# Перевірка звʼязності

## Суть
Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які частини поля повинні бути з’єднані | групи поселень (Hermits, Citizens, Merchants) · тайл/станція досяжні від своєї станції · одноколірна звʼязна область | `board-digital/kingdom-builder` · `connect-rotate/18xx` · `falling-match/sandtrix` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які частини поля повинні бути з’єднані».

## Приклади
1. **Kingdom Builder** (`board-digital/kingdom-builder`) — Групи поселень (Hermits, Citizens, Merchants). [Джерело](<https://en.wikipedia.org/wiki/Kingdom_Builder>)
2. **18XX (1830: Railways & Robber Barons та родина)** (`connect-rotate/18xx`) — Тайл/станція досяжні від своєї станції. [Джерело](<https://en.wikipedia.org/wiki/18XX>)
3. **Sandtrix (Sandtrix+)** (`falling-match/sandtrix`) — Перевірка «одноколірна область торкається обох стінок»: BFS/flood fill від пікселів лівої стінки по кольору, щокадру (варто union-find або перевірка лише після змін). [Джерело](<https://msky-dev.itch.io/sandtrix>)
4. **Stackrobats** (`grid-platformer/stackrobats`) — Активація flood fill від лідера щотіку з «вимиканням» відірваних (BFS по сусідах + стани). [Джерело](<https://beepyeah.itch.io/stackrobats>)
5. **Islands of Insight** · **Для першого прототипу** (`thinky/islands-of-insight`) — «Море» — мають бути звʼязні й без квадрата 2×2 (Nurikabe-правило). [Джерело](<https://freethoughtblogs.com/atrivialknot/2024/03/18/islands-of-insight-teaches-logic-puzzles>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 3 · 🥉 4. Серед оцінок є така сама монетка.

## Сусіди
`single-loop-check` — Гра перевіряє, що проведені лінії складають рівно одну замкнену петлю без розгалужень і перетинів (Slitherlink, Masyu).

## Непевне
—
