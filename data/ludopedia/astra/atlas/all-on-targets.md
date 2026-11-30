---
id: all-on-targets
written: template
kind: catalog
name_ua: "Усі обʼєкти на цілях"
zone: game-logic/win
games: 82
coin: wood
coin_seen: {"wood": 1}
---
# Усі обʼєкти на цілях

## Суть
Рівень пройдено, щойно кожен ящик стоїть на цільовій клітині (Sokoban); гра помічає це сама одразу після ходу.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які об’єкти повинні одночасно зайняти позиції | Перемога: усі ящики на цілях · синій камінь на синій зоні · усі птахи в гніздах | `push-slide/sokoban` · `dig-gravity/flappy` · `pencil-logic/oyakodori` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які об’єкти повинні одночасно зайняти позиції».

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Перемога: усі ящики на цілях. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Flappy (フラッピー)** (`dig-gravity/flappy`) — Синя зона (Blue Area) — ціль: синій камінь на ній — перемога. [Джерело](<https://ja.wikipedia.org/wiki/フラッピー>)
3. **Oyakodori (Оякодорі, «Батьки й пташенята»)** (`pencil-logic/oyakodori`) — Перемога: кожен птах у гнізді, у кожному зайнятому гнізді — білий і чорний, правила перетину меж виконано. [Джерело](<https://www.janko.at/Raetsel/Oyakodori/index.htm>)
4. **Magicube** (`grid-platformer/magicube`) — Постамент — магічний куб, що стоїть на ньому → перемога. [Джерело](<https://store.steampowered.com/app/2216120/Magicube/>)
5. **A Directionless Cycle** · **Для першого прототипу** (`push-slide/a-directionless-cycle`) — Зелене коло — ціль; рівень пройдено, коли всі кола накриті. [Джерело](<https://store.steampowered.com/app/3417520/A_Directionless_Cycle/>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`destroy-all-enemies` — Коли не лишилось жодного ворога — ні на полі, ні серед тих, що мали ще зʼявитись (усі 20 танків етапу в Battle City), — рівень пройдено або відчиняється вихід (Bomberman.

## Непевне
—
