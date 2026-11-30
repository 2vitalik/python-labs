---
id: orientation-goal
written: template
kind: new
name_ua: "Мета — орієнтація обʼєкта"
zone: game-logic/win
games: 5
coin: wood
coin_seen: {"wood": 2, "tin": 1}
---
# Мета — орієнтація обʼєкта

## Суть
Мета — орієнтація обʼєкта. Один описаний варіант — «ціль вимагає лицевого боку». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку кінцеву конфігурацію перевіряють | ціль вимагає лицевого боку · Мета/поразка — орієнтація обʼєкта · Орієнтація плитки як частина цілі | `push-slide/couch-installation-service` · `thinky/tome-tumble-tournament` · `push-slide/sliding-tile-permutation` |

Для чернетки можна взяти вісь «яку кінцеву конфігурацію перевіряють».

## Приклади
1. **Couch Installation Service** (`push-slide/couch-installation-service`) — Ціль з орієнтацією (форма + лицевий бік за стрілками). [Джерело](<https://store.steampowered.com/app/1412610/Couch_Installation_Service/>)
2. **Tome Tumble Tournament** (`thinky/tome-tumble-tournament`) — «Стан-мета і стан-поразка» на одному обʼєкті (корінець / обкладинка). [Джерело](<https://terzalo.itch.io/tome-tumble-tournament>)
3. **Sliding-tile permutation puzzles (пʼятнашки й родичі)** (`push-slide/sliding-tile-permutation`) — Орієнтація плитки як частина цілі. [Джерело](<https://en.wikipedia.org/wiki/15_puzzle>)
4. **Billy Bumbum: A Cheeky Puzzler** (`push-slide/billy-bumbum`) — Мета — орієнтація обʼєкта. [Джерело](<https://store.steampowered.com/app/1752730/Billy_Bumbum_A_Cheeky_Puzzler/>)
5. **Park It!** · **Для першого прототипу** (`push-slide/park-it`) — Мета з орієнтацією: клітина + стрілка. [Джерело](<https://store.steampowered.com/app/2989830/Park_It/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яку кінцеву конфігурацію перевіряють».

## Сусіди
`orientation-state` — Сутність перекочується, і з кожним кроком міняється, яким боком вона лежить: кубик з різними гранями, брусок у Bloxorz (стоїть чи лежить), сосиска в Sausage Roll.

## Непевне
—

## Чернетка картки
```yaml
- orientation-goal: "☘️ Мета — орієнтація обʼєкта ✍️ — Мета — орієнтація обʼєкта."
```
