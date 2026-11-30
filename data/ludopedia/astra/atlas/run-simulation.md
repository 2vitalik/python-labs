---
id: run-simulation
written: template
kind: new
name_ua: "План → запуск симуляції"
zone: game-logic/program
games: 12
coin: bronze
coin_seen: {"bronze": 5}
---
# План → запуск симуляції

## Суть
План → запуск симуляції. Запиши найменший приклад програми та її очікуваний результат. Після одного кроку має бути видно, яка команда або яке значення змінилися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає наступний крок гри | План → запуск симуляції · Запуск симуляції на макеті · Запустити симуляцію / скинути рівень до планування | `connect-rotate/trackastrophe` · `program-robots/upalu-mundi` · `build-sim/sleeper-cells` |

Для чернетки можна взяти вісь «що запускає наступний крок гри».

## Приклади
1. **Trackastrophe!** (`connect-rotate/trackastrophe`) — План → запуск симуляції → повернення в план при аварії (стан як дані). [Джерело](<https://store.steampowered.com/app/3419850/Trackastrophe/>)
2. **Upalu Mundi** (`program-robots/upalu-mundi`) — Запуск симуляції на макеті. [Джерело](<https://store.steampowered.com/app/3623200/Upalu_Mundi/>)
3. **Sleeper Cells** (`build-sim/sleeper-cells`) — Запустити симуляцію / скинути рівень до планування. [Джерело](<https://thesquaregroot.itch.io/sleeper-cells>)
4. **Electrogical (エレクトロジカル)** (`board-digital/electrogical`) — Подієві фігури під час прогону (ковзна, магніт, ракета, повторна активація) — порядок спрацювань у симуляції. [Джерело](<https://store.steampowered.com/app/2501650/Electrogical/>)
5. **Railway Islands - Puzzle (+ Railway Islands 2)** · **Для першого прототипу** (`connect-rotate/railway-islands`) — Кнопка запуску симуляції (підтвердження: Trainyard, Railbound). [Джерело](<https://store.playstation.com/en-us/concept/10005585>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 5. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-execution` — Програму можна виконувати по кроку, ставити на паузу й міняти швидкість.

## Непевне
—

## Чернетка картки
```yaml
- run-simulation: "🥉 План → запуск симуляції ✍️ — План → запуск симуляції."
```
