---
id: loop-detection
written: template
kind: new
name_ua: "Виявлення циклу"
zone: game-logic/constraints
games: 10
coin: tin
coin_seen: {"tin": 4}
---
# Виявлення циклу

## Суть
Виявлення циклу. Один описаний варіант — «Петля: слово закінчилось на клітині старту іншого слова». Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які частини поля повинні бути з’єднані | Петля: слово закінчилось на клітині старту іншого слова · заборона петель · Зациклення актора за (клітина, напрямок) | `word-number/pool-letter` · `pencil-logic/slant` · `program-robots/advent-of-code-grids` |

Для чернетки можна взяти вісь «які частини поля повинні бути з’єднані».

## Приклади
1. **Pool Letter** (`word-number/pool-letter`) — Петля: слово закінчилось на клітині старту іншого слова. [Джерело](<https://cisuthen.itch.io/pool-letter>)
2. **Slant (Gokigen Naname)** (`pencil-logic/slant`) — Заборона петель. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/slant.html>)
3. **Advent of Code — сіткові пазли (збірка)** (`program-robots/advent-of-code-grids`) — Зациклення актора за (клітина, напрямок). [Джерело](<https://adventofcode.com/2024/day/15>)
4. **Trax** (`connect-rotate/trax`) — Виявлення циклу. [Джерело](<https://en.wikipedia.org/wiki/Trax_(board_game)>)
5. **Cadence (Made With Monster Love)** · **Для першого прототипу** (`program-robots/cadence`) — Виявлення нескінченної петлі в графі вузлів (мета альфи). [Джерело](<https://store.steampowered.com/app/362800/Cadence/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`deadlock-detection` — Гра під час гри помічає ящик чи групу ящиків, що вже не дійдуть до цілей, і одразу каже про це.

## Непевне
—

## Чернетка картки
```yaml
- loop-detection: "🌳 Виявлення циклу ✍️ — Виявлення циклу."
```
