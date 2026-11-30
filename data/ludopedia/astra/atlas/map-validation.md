---
id: map-validation
written: template
kind: catalog
name_ua: "Валідація мапи"
zone: levels/format
games: 5
coin: tin
coin_seen: {}
---
# Валідація мапи

## Суть
Битий файл рівня не валить гру: замість трасування Python — зрозуміле повідомлення, що не так і де («рядок 3: невідомий символ Q», «ящиків 4, цілей 3»), і гра повертається в меню. Те саме в редакторі перед збереженням — «Перевірка мапи редактором».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані задають рівень і як їх перевіряють | gravi перевіряє, що рейки й плитки сходяться · річка не перетинає себе, моноліт має вихід · повідомлення про битий файл | `connect-rotate/gravitrax` · `hidden-deduction/labyrinth-paper-and-pencil` · `dig-gravity/heartlight` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані задають рівень і як їх перевіряють».

## Приклади
1. **GraviTrax (+ THE GAME)** (`connect-rotate/gravitrax`) — Gravi перевіряє, що рейки й плитки сходяться. [Джерело](<https://de.wikipedia.org/wiki/GraviTrax>)
2. **Лабіринт (паперова гра з ведучим; цифрова Labirinth)** (`hidden-deduction/labyrinth-paper-and-pencil`) — Річка не перетинає себе, моноліт має вихід. [Джерело](<https://en.wikipedia.org/wiki/Labyrinth_(paper-and-pencil_game)>)
3. **Heartlight** (`dig-gravity/heartlight`) — Рівень як txt-файл з легендою символів і валідацією («нема героя / виходу / невідомий символ») — парсер + зрозумілі помилки. [Джерело](<https://en.wikipedia.org/wiki/Heartlight_(video_game)>)
4. **Conway's Game of Life (Гра «Життя»)** (`build-sim/game-of-life`) — Парсер/експорт RLE з бібліотекою патернів (формат з повторами, коментарями, перевіркою розміру). [Джерело](<https://copy.sh/life/>)
5. **Google AI Challenge — Ants** · **Для першого прототипу** (`program-robots/ai-challenge-ants`) — Local-referee — рушій і playgame відкриті, test_bot-скрипти й submission_test для перевірки бота перед здачею. [Джерело](<https://www.csee.umbc.edu/news-events/recent-news/post/9649/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`editor-map-check` — Редактор не зберігає рівень із помилкою й каже, що не так: нема гравця, ящиків більше, ніж цілей, вихід недосяжний — проблемні клітини підсвічено.

## Непевне
—
