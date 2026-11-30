---
id: simultaneous-versus
written: template
kind: catalog
name_ua: "Два поля одночасно"
zone: game-logic/opponent
games: 77
coin: silver
coin_seen: {"tin": 1}
---
# Два поля одночасно

## Суть
Двоє грають одночасно, кожен на своєму полі на одному екрані з однаковими умовами (той самий seed); перемагає, хто швидше впорався чи довше протримався (Puyo Puyo, Tetris versus).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб керування | клавіатура · миша | `maze-arcade/snake` · `build-sim/settlers-2` |
| Умова або наслідок правила | Двоє на одній клавіатурі одночасно · Vs: два Game Boy через Link Cable, кожен проходить свою послідовність кімнат · дві дошки Abstract Play | `maze-arcade/snake` · `push-slide/kwirk` · `chess-abstract/entropy` |

У каталозі слотів немає. Для обговорення можна взяти вісь «спосіб керування».

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Двоє на одній клавіатурі одночасно. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Kwirk (Puzzle Boy)** (`push-slide/kwirk`) — Vs: два Game Boy через Link Cable, кожен проходить свою послідовність кімнат. [Джерело](<https://en.wikipedia.org/wiki/Kwirk>)
3. **Entropy (Ентропія)** (`chess-abstract/entropy`) — Одночасні дві партії зі спільним випадковим потоком (Abstract Play). [Джерело](<https://en.wikipedia.org/wiki/Entropy_(board_game)>)
4. **The Settlers II (Die Siedler II)** (`build-sim/settlers-2`) — Split-screen для двох людей на одному ПК: другий гравець — другою мишею. [Джерело](<https://en.wikipedia.org/wiki/The_Settlers_II>)
5. **Baku Baku Animal** · **Для першого прототипу** (`falling-match/baku-baku-animal`) — Versus: два гравці одночасно (кожен свій контролер) або проти CPU. [Джерело](<https://en.wikipedia.org/wiki/Baku_Baku_Animal>)

## Ціна
Каталог — 🥈. У файлах ігор — 🌳 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`simultaneous-turns` — Збери ходи учасників до застосування змін.

## Непевне
—
