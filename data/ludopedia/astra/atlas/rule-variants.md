---
id: rule-variants
written: template
kind: catalog
name_ua: "Конструктор варіантів правил"
zone: game-logic/difficulty
games: 174
coin: bronze
coin_seen: {"tin": 2, "bronze": 4, "gold": 1}
---
# Конструктор варіантів правил

## Суть
У налаштуваннях — щонайменше два перемикачі, що вмикають інше правило, а не інше число, і комбінуються між собою (варіанти шахів, правила B/S у Life, параметри головоломок Tatham). Складність числами — «Рівні складності»; один режим зі списку (класика / на час) — «Вибір режиму чи складності» і картки правил режиму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку умову або правило змінює режим | злиття фаз, мапа новачків / випадкова · національні варіанти · розширення G.E.V | `board-digital/catan` · `chess-abstract/checkers` · `tactics/ogre` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку умову або правило змінює режим».

## Приклади
1. **Catan** (`board-digital/catan`) — Custom-rules: фіксована мапа для новачків / випадкова; злиття фаз обміну й будування; розширення 5–6 гравців (1996). [Джерело](<https://en.wikipedia.org/wiki/Catan>)
2. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Варіанти як конфіг (rule-variants): один двіжок, 5+ національних правил перемикачами. [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
3. **Ogre** (`tactics/ogre`) — Custom-rules / rule-variants: розширення G.E.V. (рельєф, стекування), Shockwave (крилаті ракети, будівлі), Battlefields (ополчення, інженери). [Джерело](<https://en.wikipedia.org/wiki/Ogre_(board_game)>)
4. **Schotten Totten / Battle Line** (`tower-lanes/schotten-totten`) — Custom-rules / rule-variants: базова гра, тактичний варіант (+10 тактик, рука 7), експертний (захват лише на початку ходу); Battle Line — інша колода (1–10) і завжди з тактиками. [Джерело](<https://rulespal.com/schotten-totten/rulebook>)
5. **Gobblet (Гоблет)** · **Для першого прототипу** (`chess-abstract/gobblet`) — Rule-variants: 4×4 / 3×3, touch-move, показ стеків, виняток із запасу. [Джерело](<https://en.wikipedia.org/wiki/Gobblet>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 2 · 🥉 4 · 🥇 1. Серед оцінок є така сама монетка.

## Сусіди
`difficulty-levels` — Перед грою обираєш одну з щонайменше трьох складностей (сапер Beginner–Expert, швидкість 1–9 у Snake), і вона справді міняє гру: розмір поля, кількість мін чи ворогів, швидкість, силу AI-суперника.

## Непевне
—
