---
id: shop-reroll
written: template
kind: new
name_ua: "Оновити вітрину за ціну"
zone: game-logic/economy
games: 13
coin: wood
coin_seen: {"wood": 2, "tin": 1}
---
# Оновити вітрину за ціну

## Суть
Оновити вітрину за ціну. Один описаний варіант — «Перекинути вітрину за плату». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як формується набір для чергового вибору | Перекинути вітрину за плату · Оновити вітрину за ціну · Магазин: купити, продати, reroll вітрини; розхідну плитку — накласти на клітину сітки | `hidden-deduction/minato` · `tower-lanes/teamfight-tactics` · `word-number/cursed-words` |

Для чернетки можна взяти вісь «як формується набір для чергового вибору».

## Приклади
1. **Minato** (`hidden-deduction/minato`) — Перекинути вітрину за плату. [Джерело](<https://noshuio.itch.io/minato>)
2. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Оновити вітрину за ціну. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
3. **Cursed Words** (`word-number/cursed-words`) — Магазин: купити, продати, reroll вітрини; розхідну плитку — накласти на клітину сітки. [Джерело](<https://store.steampowered.com/app/3856460/>)
4. **Backpack Battles** (`build-sim/backpack-battles`) — Рерол вітрини. [Джерело](<https://store.steampowered.com/app/2427700>)
5. **Beyond Words** · **Для першого прототипу** (`word-number/beyond-words`) — Shop-window між раундами: випадкова вітрина, reroll, mystery packs. [Джерело](<https://store.steampowered.com/app/3823370/Beyond_Words/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як формується набір для чергового вибору».

## Сусіди
`shop-buyback` — Куплене можна продати назад за частину ціни (скажімо, половину): предмет зникає, його дія знімається, валюта повертається.

## Непевне
—

## Чернетка картки
```yaml
- shop-reroll: "☘️ Оновити вітрину за ціну ✍️ — Оновити вітрину за ціну."
```
