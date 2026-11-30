---
id: time-bank
written: template
kind: new
name_ua: "Тайм-банк понад таймер ходу"
zone: game-logic/opponent
games: 5
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Тайм-банк понад таймер ходу

## Суть
Тайм-банк понад таймер ходу. Один описаний варіант — «Ліміт на хід + спільний банк перевищень». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає порядок або тривалість ходів | Кожен хід має основний час, а перевищення покриває окремий залишок remainingOverageTime. · Тайм-банк понад таймер ходу · (повтор | `program-robots/kaggle-kore-fleets` · `tactics/atlas-reactor` · `pencil-logic/cinicross` |

Для чернетки можна взяти вісь «що визначає порядок або тривалість ходів».

## Приклади
1. **Kaggle Kore 2022 (Kore Fleets)** (`program-robots/kaggle-kore-fleets`) — Кожен хід має основний час, а перевищення покриває окремий залишок remainingOverageTime. [Джерело](<https://www.kaggle.com/competitions/kore-2022/overview/kore-rules>)
2. **Atlas Reactor** (`tactics/atlas-reactor`) — Тайм-банк понад таймер ходу. [Джерело](<https://en.wikipedia.org/wiki/Atlas_Reactor>)
3. **CiniCross** (`pencil-logic/cinicross`) — Банк часу на забіг: множник швидкості, нагороди-хвилини, періодична шкода після нуля, опція «пацифіст». [Джерело](<https://store.steampowered.com/app/3933120/CiniCross/>)
4. **Lux AI Challenge** (`program-robots/lux-ai`) — Ліміт на хід + спільний банк перевищень. [Джерело](<https://github.com/Lux-AI-Challenge/Lux-Design-S1>)
5. **Kaggle Hungry Geese** · **Для першого прототипу** (`program-robots/kaggle-hungry-geese`) — З kaggle-kore-fleets. [Джерело](<https://speakerdeck.com/hoxomaxwell/kaggle-hungry-geese>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що визначає порядок або тривалість ходів».

## Сусіди
`move-timer` — Кожна сторона має свій час на хід (або на всю партію).

## Непевне
—

## Чернетка картки
```yaml
- time-bank: "☘️ Тайм-банк понад таймер ходу ✍️ — З kaggle-kore-fleets."
```
