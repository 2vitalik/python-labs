---
id: swipe-all-shift
written: template
kind: catalog
name_ua: "Один хід зсуває всі плитки"
zone: entities/legality
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Один хід зсуває всі плитки

## Суть
Увесь ряд/стовпець до упору за один ввід. Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відбувається з двома позиціями після дії | Хід зсуває всі плитки поля · один ввід зсуває всі · свайп рухає все | `falling-match/2048` · `push-slide/sumoo` · `falling-match/threes` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що відбувається з двома позиціями після дії».

## Приклади
1. **2048 (+ Threes як предок)** (`falling-match/2048`) — Хід зсуває всі плитки поля. [Джерело](<https://play2048.co>)
2. **SUMOO** (`push-slide/sumoo`) — Один ввід зсуває всі. [Джерело](<https://store.steampowered.com/app/5108270/>)
3. **Threes!** (`falling-match/threes`) — Ввід один на хід, вісь control: swipe-all (одна дія рухає все поле). [Джерело](<https://en.wikipedia.org/wiki/Threes>)
4. **Advent of Code 2023, день 14: Parabolic Reflector Dish** (`push-slide/aoc-2023-parabolic-reflector-dish`) — Один нахил рухає всі O. [Джерело](<https://adventofcode.com/2023/day/14>)
5. **Tetromino Slide / Tetromino-Rutsch** · **Для першого прототипу** (`falling-match/tetromino-slide`) — Нахил поля. [Джерело](<https://www.increpare.com/game/tetromino-slide-tetromino-rutsch.html>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`merge-once-per-move` — Щойно злита не зливається вдруге в тому ж ході.

## Непевне
Каталог позначає цю картку як архівну.
