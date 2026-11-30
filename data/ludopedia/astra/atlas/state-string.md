---
id: state-string
written: template
kind: catalog
name_ua: "Стан гри як рядок-код"
zone: game-logic/history
games: 29
coin: tin
coin_seen: {"wood": 1, "tin": 2}
---
# Стан гри як рядок-код

## Суть
Поточну позицію можна скопіювати рядком (Sokoban RLE, 36 символів Rush Hour) і вставити назад — гра відновлюється; паролі рівнів — вікно «Вхід на рівень за паролем».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані потрібні для відтворення позиції | ), копіювання між дизайнами, коментарі й кольори · пазл у base64-рядку · розвʼязок як рядок | `program-robots/infinite-turtles` · `word-number/xordle` · `connect-rotate/chromatron` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані потрібні для відтворення позиції».

## Приклади
1. **Infinite Turtles** (`program-robots/infinite-turtles`) — Обмін дизайнами рядками (state-string), копіювання між дизайнами, коментарі й кольори. [Джерело](<https://store.steampowered.com/app/1952740/Infinite_Turtles/>)
2. **Xordle** (`word-number/xordle`) — Mode-daily (тематичні щоденні, часто від користувачів — з підписом автора), mode-endless (Unlimited), Custom за посиланням (challenge-link, стан пазла в base64-рядку URL). [Джерело](<https://xordle.org/>)
3. **Chromatron (1–5)** (`connect-rotate/chromatron`) — Ctrl-C / Ctrl-V (Cmd на Mac, або меню Edit) — скопіювати/вставити розвʼязок рівня як текстовий рядок. [Джерело](<https://silverspaceship.com/chromatron/>)
4. **Advent of Code 2023, день 14: Parabolic Reflector Dish** (`push-slide/aoc-2023-parabolic-reflector-dish`) — Стан як рядок-ключ для пошуку циклу. [Джерело](<https://adventofcode.com/2023/day/14>)
5. **Prelogate** · **Для першого прототипу** (`connect-rotate/prelogate`) — Solution-slots (custom-window): 5 додаткових слотів розвʼязків на рівень плюс останній. [Джерело](<https://store.steampowered.com/app/332830/Prelogate/>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 1 · 🌳 2. Серед оцінок є така сама монетка.

## Сусіди
`level-password` — Вікно, де вводиш код рівня, — і гра починається з цього рівня.

## Непевне
—
