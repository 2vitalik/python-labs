---
id: no-reverse-turn
written: template
kind: catalog
name_ua: "Заборона розвороту на 180°"
zone: entities/move
games: 16
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Заборона розвороту на 180°

## Суть
Сутність не може розвернутись на 180° за один тік: поворот назад ігнорується, а другий поворот, натиснутий у тому ж тіку, чекає в буфері — змійка не вʼїжджає сама в себе.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку дію забороняє стан фігури | Заборона розвороту назад · маршрут не повертає назад · не назад у шию | `maze-arcade/snake` · `tactics/rondo-of-swords` · `thinky/woodworm` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку дію забороняє стан фігури».

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Заборона розвороту назад. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Rondo of Swords** (`tactics/rondo-of-swords`) — Маршрут ніде не повертає назад. [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)
3. **Woodworm** (`thinky/woodworm`) — Личинка (шашіль) — крок у 4 напрямки, але не назад у шию; крок у дерево з'їдає клітину; хвіст підтягується. [Джерело](<https://spratt.itch.io/woodworm-classic>)
4. **Room to Grow** (`push-slide/room-to-grow`) — Кактус гравця — голова росте на 1 у 3 напрямки; тіло не перетинає себе; упор → зсув усього тіла назад. [Джерело](<https://store.steampowered.com/app/1471960/>)
5. **Tron Light Cycles (Світлові мотоцикли) і нащадки** · **Для першого прототипу** (`maze-arcade/tron-light-cycles`) — Розворот на 180° неможливий (тільки два повороти). [Джерело](<https://en.wikipedia.org/wiki/Tron_(video_game)>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка.

## Сусіди
`descend-and-reverse` — Група ворогів іде строєм убік.

## Непевне
—
