---
id: last-move-highlight
written: template
kind: catalog
name_ua: "Останній хід суперника"
zone: interface/hud
games: 58
coin: wood
coin_seen: {}
---
# Останній хід суперника

## Суть
Звідки й куди щойно сходив суперник — обидві клітини підсвічені, щоб його хід було видно (шахи, шашки, реверсі).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини або фігури позначає індикатор | маркер останнього каменя · останньої появи · останнє ребро суперника | `chess-abstract/atari-go` · `hidden-deduction/scotland-yard` · `connect-rotate/sim-pencil-game` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які клітини або фігури позначає індикатор».

## Приклади
1. **Atari Go (Capture Go, го до першого взяття)** (`chess-abstract/atari-go`) — Клік по перетину — камінь; hover-highlight — привид каменя; last-move-highlight — маркер останнього каменя. [Джерело](<https://en.wikipedia.org/wiki/Capture_Go>)
2. **Scotland Yard (Скотланд-Ярд)** (`hidden-deduction/scotland-yard`) — X бачить усе, детективи — лише записи квитків і точку останньої появи. [Джерело](<https://en.wikipedia.org/wiki/Scotland_Yard_(board_game)>)
3. **Sim (гра олівцем на K6)** (`connect-rotate/sim-pencil-game`) — Останнє ребро суперника. [Джерело](<https://en.wikipedia.org/wiki/Sim_(game)>)
4. **Sequence** (`board-digital/sequence`) — Одноокий валет — анти-дикий: зняти одну фішку суперника; хід на цьому закінчено. [Джерело](<https://www.ultraboardgames.com/sequence/game-rules.php>)
5. **L game (L-гра)** · **Для першого прототипу** (`chess-abstract/l-game`) — Перемога: суперник не може покласти L у нове положення. [Джерело](<https://en.wikipedia.org/wiki/L_game>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`highlights` — Сімʼя підсвіток на полі: виділена клітина, легальні ходи, конфлікти, останній хід, досяжні клітини, зона ураження, намір ворога, шлях.

## Непевне
—
