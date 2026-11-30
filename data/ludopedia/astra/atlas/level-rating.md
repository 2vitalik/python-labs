---
id: level-rating
written: template
kind: catalog
name_ua: "Позначка складності рівнів"
zone: levels/bank
games: 31
coin: tin
coin_seen: {}
---
# Позначка складності рівнів

## Суть
Кожен рівень банку має позначку складності («легкий / середній / важкий» чи 1–5), і список рівнів сортується й фільтрується за нею. Позначку можна поставити вручну в заголовку файла («Метадані рівня»), обчислити програмою — «Оцінка складності пазла»; вибір складності всієї гри перед партією — «Рівні складності».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як обирається та коли змінюється завдання | галерея без акаунтів: API дозволяє лише читати, вставляти й голосувати · пазли гравців, голос складності 1–5 і лайк/дизлайк · оцінка рівня гравцем 0–10 | `dig-gravity/sandspiel` · `program-robots/robozzle` · `connect-rotate/oxyd` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як обирається та коли змінюється завдання».

## Приклади
1. **Sandspiel** (`dig-gravity/sandspiel`) — Level-sharing + user-levels-browser + level-rating — галерея без акаунтів: API дозволяє лише читати, вставляти й голосувати; голоси дедуплікуються за IP; чужі пости не редагуються. [Джерело](<https://maxbittker.com/making-sandspiel>)
2. **RoboZZle** (`program-robots/robozzle`) — Puzzle-bank + user-levels-browser + level-rating: пазли гравців, голос складності 1–5 і лайк/дизлайк; пазл з популярністю ≤ −5 ховається. [Джерело](<https://github.com/lostmsu/RoboZZle-Droid>)
3. **Oxyd (+ Enigma)** (`connect-rotate/oxyd`) — Level-rating — оцінка рівня гравцем 0–10; stats розвʼязань. [Джерело](<https://en.wikipedia.org/wiki/Oxyd>)
4. **Easy as ABC (ABC End View)** (`pencil-logic/easy-as-abc`) — Puzzle-select — архів Janko (630 пазлів), сортування за датою/розміром/складністю. [Джерело](<https://www.janko.at/Raetsel/Abc-End-View/index.htm>)
5. **Sandspiel Studio** · **Для першого прототипу** (`dig-gravity/sandspiel-studio`) — Level-sharing, user-levels-browser, level-rating (зірки, featured), перегляди. [Джерело](<https://github.com/MaxBittker/sandspiel-studio>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`difficulty-levels` — Перед грою обираєш одну з щонайменше трьох складностей (сапер Beginner–Expert, швидкість 1–9 у Snake), і вона справді міняє гру: розмір поля, кількість мін чи ворогів, швидкість, силу AI-суперника.

## Непевне
—
