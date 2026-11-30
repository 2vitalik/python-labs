---
id: dice-roll-pool
written: template
kind: new
name_ua: "Кинутий пул кубиків"
zone: game-logic/economy
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Кинутий пул кубиків

## Суть
Кинутий пул кубиків. Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як формується набір для чергового вибору | Кинутий пул кубиків · Кидок «кубиків = значення риси» · Кинути (перекинути) кубики пулу; наявне roll означає скочування | `board-digital/sagrada` · `tactics/betrayal-at-house-on-the-hill` · `board-digital/feed-the-scorchpot` |

Для чернетки можна взяти вісь «як формується набір для чергового вибору».

## Приклади
1. **Sagrada (Саграда)** (`board-digital/sagrada`) — Кинутий пул кубиків. [Джерело](<https://www.ultraboardgames.com/sagrada/game-rules.php>)
2. **Betrayal at House on the Hill** (`tactics/betrayal-at-house-on-the-hill`) — Кидок «кубиків = значення риси». [Джерело](<https://en.wikipedia.org/wiki/Betrayal_at_House_on_the_Hill>)
3. **Feed the Scorchpot** (`board-digital/feed-the-scorchpot`) — Кинути (перекинути) кубики пулу; наявне roll означає скочування. [Джерело](<https://store.steampowered.com/app/3966510/Feed_the_Scorchpot/>)
4. **Encore! (Noch mal!)** (`board-digital/noch-mal`) — Кинути набір кубиків (6 у грі, 4 у соло). [Джерело](<https://www.ultraboardgames.com/encore/game-rules.php>)
5. **Dicevaders** · **Для першого прототипу** (`board-digital/dicevaders`) — Кинути Base Dice. [Джерело](<https://store.steampowered.com/app/3917700/Dicevaders/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shared-unit-pool` — Спільний запас юнітів, з якого добирають гравці.

## Непевне
—

## Чернетка картки
```yaml
- dice-roll-pool: "☘️ Кинутий пул кубиків ✍️ — Кинутий пул кубиків."
```
