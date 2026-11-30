---
id: step-execution
written: template
kind: catalog
name_ua: "Покрокове виконання з підсвіткою команди"
zone: game-logic/program
games: 52
coin: tin
coin_seen: {"bronze": 5}
---
# Покрокове виконання з підсвіткою команди

## Суть
Програму можна виконувати по кроку, ставити на паузу й міняти швидкість; поточна команда підсвічена (Lightbot, Karel).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає наступний крок гри | Run / Step / Pause / Reload з підсвіткою рядка · Lightbot — виконує команди зі слотів по черзі · кнопка Next Step | `program-robots/karel` · `program-robots/lightbot` · `push-slide/automaticbox` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що запускає наступний крок гри».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Run / Step / Pause / Reload з підсвіткою рядка. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Lightbot (Light-Bot)** (`program-robots/lightbot`) — Lightbot — виконує команди зі слотів по черзі. [Джерело](<https://en.wikipedia.org/wiki/Lightbot>)
3. **AutomaticBox** (`push-slide/automaticbox`) — Кнопка Next Step зсуває всі ящики на одну клітину в їхньому напрямку — по черзі, за номерами; ящик, що наїхав на інший, штовхає його. [Джерело](<https://store.steampowered.com/app/5257240/>)
4. **Another Clone** (`thinky/another-clone`) — Гортання ходів із підсвіткою клітин стрічки. [Джерело](<https://knexator.itch.io/another-clone>)
5. **Robot Odyssey** · **Для першого прототипу** (`program-robots/robot-odyssey`) — Пауза/повільна швидкість як покрокове виконання. [Джерело](<https://robotodyssey.online/>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 5. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`command-program` — Karel, Lightbot: список команд виконується після запуску.

## Непевне
—
