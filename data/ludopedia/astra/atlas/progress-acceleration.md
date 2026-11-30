---
id: progress-acceleration
written: template
kind: catalog
name_ua: "Гра пришвидшується"
zone: game-logic/waves
games: 135
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Гра пришвидшується

## Суть
Темп сам росте по ходу гри, щойно лічильник дійшов до порога: змійка швидшає з довжиною, Blinky в Pac-Man — коли точок лишилось мало; у правилі — «лічильник ТО швидкість». Рівні, що відрізняються лише числами (на кожному наступному швидше), — «Та сама мапа, інші числа».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає чергову хвилю або зміну темпу | швидкості, Elroy-пороги й коротший frightened за таблицею · швидкість і кількість ворогів зростають · 500-футові секції | `maze-arcade/pac-man` · `maze-arcade/qbert` · `dig-gravity/mr-driller` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що запускає чергову хвилю або зміну темпу».

## Приклади
1. **Pac-Man (Пекмен) і Ms. Pac-Man** (`maze-arcade/pac-man`) — Levels-sequential без вибору; progress-acceleration — швидкості, Elroy-пороги й коротший frightened за таблицею. [Джерело](<https://pacman.holenet.info/>)
2. **Q*bert** (`maze-arcade/qbert`) — Levels-sequential без вибору; progress-acceleration — швидкість і кількість ворогів зростають. [Джерело](<https://en.wikipedia.org/wiki/Q*bert>)
3. **Mr. Driller** (`dig-gravity/mr-driller`) — Шар (рядок) = 5 футів; гра ділиться на секції по 500 футів, кожна складніша (більше X-блоків, швидший темп). [Джерело](<https://en.wikipedia.org/wiki/Mr._Driller>)
4. **Yawnoc** (`build-sim/yawnoc`) — Нескінченне "фермерство" ворогів»; відповідь автора — складність росте з часом. [Джерело](<https://store.steampowered.com/app/2824730/Yawnoc/>)
5. **Lady Bug** · **Для першого прототипу** (`maze-arcade/lady-bug`) — Levels-sequential, progress-acceleration (рамка швидшає, нові комахи щорівня до 8-го). [Джерело](<https://archive.org/details/arcade_ladybug>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка.

## Сусіди
`reinforcements` — Знищив ворога — з точки появи виходить наступний, доки не скінчиться запас (Battle City).

## Непевне
—
