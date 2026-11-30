---
id: unit-tests
written: template
kind: catalog
name_ua: "Юніт-тести логіки"
zone: code/tests
games: 76
coin: tin
coin_seen: {}
---
# Юніт-тести логіки

## Суть
Обовʼязкове в лабі 4. pytest-тести двіжка без консолі й графіки: щонайменше три окремі тести — на рух, зіткнення (стіна, приз) і виграш чи програш, усі зелені. Показати: теку tests/ і вивід pytest; один тест — «Перший тест на правило гри», рівень із файла до кінця — «Тест на рівнях-фікстурах», прийом parametrize — «Тести з parametrize і фікстурою».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан перевіряють і як отримують очікуваний результат | позиції-фікстури серій · частка сусідів, ігнор порожніх · приклад з умови | `chess-abstract/checkers` · `build-sim/schelling-segregation` · `push-slide/aoc-2023-parabolic-reflector-dish` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан перевіряють і як отримують очікуваний результат».

## Приклади
1. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Позиції-фікстури серій. [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
2. **Schelling's model of segregation (модель сегрегації Шеллінга)** (`build-sim/schelling-segregation`) — Модель Шеллінга з порогом і переїздом у випадкову вільну клітину (частка сусідів + список порожніх). [Джерело](<https://ncase.me/polygons/>)
3. **Advent of Code 2023, день 14: Parabolic Reflector Dish** (`push-slide/aoc-2023-parabolic-reflector-dish`) — Тест на прикладі умови (136 і 64) до запуску на справжньому вводі. [Джерело](<https://adventofcode.com/2023/day/14>)
4. **puzz.link (pzprjs / pzprv3)** (`pencil-logic/puzz-link`) — Checklist як список функцій із кодами помилок + тест-дошка на кожен код (прямо переноситься на юніт-тести лабораторної). [Джерело](<https://puzz.link/list.html>)
5. **ZÈRTZ** · **Для першого прототипу** (`chess-abstract/zertz`) — Обовʼязкові стрибки з продовженням серії і вибором. [Джерело](<https://www.gipf.com/zertz/rules/rules.html>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`fixture-level-tests` — Додаткове в лабі 4.

## Непевне
—
