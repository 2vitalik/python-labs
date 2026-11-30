---
id: wrap-edges
written: template
kind: catalog
name_ua: "Замкнене поле"
zone: field/physics
games: 92
coin: wood
coin_seen: {"wood": 8, "tin": 4}
---
# Замкнене поле

## Суть
Вийшов за край — зʼявився з протилежного боку: тунель у Pac-Man, змійка крізь край екрана, Asteroids, Game of Life на торі. Тунель із краю на протилежний край — ця картка, навіть якщо в коді це два портали; портали посеред поля — «Парні портали». Смуга, що сама їде по колу з усім, що на ній, — «Конвеєрний рух ряду».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Де сутність змінює напрямок або зупиняється | Тор: вихід за край з протилежного · Обгортання країв (тор) · червоні лінії через Тихий океан | `maze-arcade/snake` · `connect-rotate/pipe-mania` · `board-digital/pandemic` |

У каталозі слотів немає. Для обговорення можна взяти вісь «де сутність змінює напрямок або зупиняється».

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Тор: вихід за край з протилежного. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Pipe Mania (Pipe Dream)** (`connect-rotate/pipe-mania`) — Обгортання країв (тор). [Джерело](<https://en.wikipedia.org/wiki/Pipe_Mania>)
3. **Pandemic** (`board-digital/pandemic`) — Поле — граф (graph): 48 міст (по 12 чотирьох кольорів), ребра — лінії сполучення; червоні лінії ведуть через край мапи (Тихий океан) на протилежний бік. [Джерело](<https://en.wikipedia.org/wiki/Pandemic_(board_game)>)
4. **Nintendo Tumbler Puzzle (Ten Billion Barrel)** (`push-slide/nintendo-tumbler-puzzle`) — Поле — циліндр: 5 стовпців по колу × 6 рядів (field: tube, ряди замкнені в кільце, стовпці — ні). [Джерело](<https://www.jaapsch.net/puzzles/nintendo.htm>)
5. **Chuckie Egg** · **Для першого прототипу** (`grid-platformer/chuckie-egg`) — Ліфт їде вгору й загортається: з верху екрана — знову знизу. [Джерело](<https://en.wikipedia.org/wiki/Chuckie_Egg>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 8 · 🌳 4. Серед оцінок є така сама монетка.

## Сусіди
`teleport-pair` — Два портали повʼязані між собою: хто зайшов в один, виходить з другого, і навпаки, а одразу назад його не кидає (портали в лабіринтах і роглайках).

## Непевне
—
