---
id: timed-despawn
written: template
kind: catalog
name_ua: "Зникнення за часом"
zone: entities/death
games: 36
coin: wood
coin_seen: {}
---
# Зникнення за часом

## Суть
Тимчасові предмети і платформи. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | бонус-жук · міст на лаві, яйце тоне · солодощі, бомби | `maze-arcade/snake` · `push-slide/adventures-of-lolo` · `grid-platformer/door-door` |

У картці вже є `lifetime` (Живе).

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Бонус-жук. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Adventures of Lolo (Eggerland)** (`push-slide/adventures-of-lolo`) — Лава — як вода, але яйце не заходить; міст на лаві згорає за час. [Джерело](<https://en.wikipedia.org/wiki/Adventures_of_Lolo>)
3. **Door Door** (`grid-platformer/door-door`) — Real-time; прибульці рухаються за власними правилами; бомби, цвяхи й солодощі зʼявляються й зникають з часом. [Джерело](<https://en.wikipedia.org/wiki/Door_Door>)
4. **Plants vs. Zombies: Vasebreaker і I, Zombie (режим Puzzle)** (`tower-lanes/pvz-puzzle-modes`) — Пакет зникає за часом (timed-despawn). [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
5. **The Fury of Dracula** · **Для першого прототипу** (`hidden-deduction/fury-of-dracula`) — Стрічка (trail) — схованки зсуваються вправо щоходу Дракули. [Джерело](<https://en.wikipedia.org/wiki/The_Fury_of_Dracula>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`touch-death` — Гравця торкнувся ворог — гравець у нього вʼїхав чи ворог сам наступив: мінус життя, а в грі без життів — одразу поразка.

## Непевне
Каталог позначає цю картку як архівну.
