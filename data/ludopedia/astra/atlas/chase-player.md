---
id: chase-player
written: template
kind: catalog
name_ua: "Погоня за гравцем"
zone: entities/move
games: 119
coin: bronze
coin_seen: {}
---
# Погоня за гравцем

## Суть
Сутність щотіку наближається до цілі — ворог до гравця, пес до господаря. Крок у бік цілі без пошуку шляху — «Жадібна погоня (крок у бік цілі)», найкоротший шлях в обхід стін — «Пошук шляху BFS / A*»; свою евристику (вартові Lode Runner) заявляй цією карткою.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що вказує напрямок наступного кроку | самонавідні ракети · Ebira (джерела розходяться) · Tracer, особливий варіант | `falling-match/super-puzzle-platformer-deluxe` · `dig-gravity/flappy` · `maze-arcade/amidar` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що вказує напрямок наступного кроку». Серед тегів є кандидати у слоти: «Пріоритет цілі за типом» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Super Puzzle Platformer Deluxe** (`falling-match/super-puzzle-platformer-deluxe`) — Ракетна установка — випускає самонавідні ракети. [Джерело](<https://store.steampowered.com/app/238530/Super_Puzzle_Platformer_Deluxe/>)
2. **Flappy (フラッピー)** (`dig-gravity/flappy`) — Випадковий крок або повтор рухів Флаппі (джерела розходяться). [Джерело](<https://ja.wikipedia.org/wiki/フラッピー>)
3. **Amidar** (`maze-arcade/amidar`) — Tracer, особливий варіант. [Джерело](<https://en.wikipedia.org/wiki/Amidar>)
4. **King's Bounty: The Legend (King's Bounty. Легенда о рыцаре)** (`tactics/kings-bounty-the-legend`) — Мапа пригод — у реальному часі з паузою (Space), день і ніч; ворожі армії стоять або йдуть до героя; контакт → бій. [Джерело](<https://en.wikipedia.org/wiki/King%27s_Bounty:_The_Legend>)
5. **Hopping Mappy** · **Для першого прототипу** (`maze-arcade/hopping-mappy`) — Госендзо. [Джерело](<https://en.wikipedia.org/wiki/Hopping_Mappy>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`chase-greedy` — Ворог щотіку робить крок у той дозволений бік, звідки до цілі найближче, — без пошуку шляху, тож за стіною може застрягти (привиди Pac-Man на перехресті).

## Непевне
—
