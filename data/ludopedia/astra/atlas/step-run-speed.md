---
id: step-run-speed
written: template
kind: new
name_ua: "Запуск, пауза й покрокова симуляція"
zone: interface/input
games: 30
coin: wood
coin_seen: {"wood": 1}
---
# Запуск, пауза й покрокова симуляція

## Суть
Дай симуляції одну функцію кроку. Кнопка кроку викликає її один раз, а автоматичний запуск повторює з обраним інтервалом.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як задають темп наступних кроків | Speed-control (масштаб часу) і pause · Темп задає гравець: пауза, крок на 1, запуск із fps-лімітом, «суперкрок» на 2ⁿ поколінь · Складна покрокова Sokoban-гра Dom Camus | `program-robots/elevator-saga` · `build-sim/game-of-life` · `push-slide/the-golem` |

Для чернетки можна взяти вісь «як задають темп наступних кроків».

## Приклади
1. **Elevator Saga** (`program-robots/elevator-saga`) — Speed-control (масштаб часу) і pause. [Джерело](<https://play.elevatorsaga.com/>)
2. **Conway's Game of Life (Гра «Життя»)** (`build-sim/game-of-life`) — Темп задає гравець: пауза, крок на 1, запуск із fps-лімітом, «суперкрок» на 2ⁿ поколінь (copy.sh/life, HashLife), rewind. [Джерело](<https://copy.sh/life/>)
3. **The Golem** (`push-slide/the-golem`) — Складна покрокова Sokoban-гра Dom Camus (FastRam Design): маленький голем штовхає кольорові блоки з кількох клітин, а плитки підлоги «+» і «−» змінюють їхню форму. [Джерело](<https://bateleur.itch.io/the-golem-level-of-the-day-january-1st-2019>)
4. **SOKOBOT** (`program-robots/sokobot`) — Спільна для сімʼї. [Джерело](<https://store.steampowered.com/app/1714050/>)
5. **Ulam–Warburton automaton (автомат Улама — Варбертона)** · **Для першого прототипу** (`build-sim/ulam-warburton-automaton`) — Run / Pause / Step, швидкість, «перейти до покоління n»; зум. [Джерело](<https://en.wikipedia.org/wiki/Ulam–Warburton_automaton>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-execution` — Програму можна виконувати по кроку, ставити на паузу й міняти швидкість.

## Непевне
—

## Чернетка картки
```yaml
- step-run-speed: "☘️ Запуск, пауза й покрокова симуляція ✍️ — Дай симуляції одну функцію кроку."
```
