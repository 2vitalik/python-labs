---
id: shared-unit-pool
written: template
kind: new
name_ua: "Спільний запас юнітів, з якого добирають гравці"
zone: game-logic/economy
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Спільний запас юнітів, з якого добирають гравці

## Суть
Спільний запас юнітів, з якого добирають гравці. Один описаний варіант — «Спільний скінченний пул копій». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як формується набір для чергового вибору | Спільний скінченний пул копій · Спільний пул — вичерпується для всіх гравців разом · Спільний скінченний пул копій і шанси магазину за рівнем | `tower-lanes/teamfight-tactics` · `tower-lanes/merge-tactics` · `tower-lanes/dota-auto-chess` |

Для чернетки можна взяти вісь «як формується набір для чергового вибору».

## Приклади
1. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Спільний скінченний пул копій. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
2. **Merge Tactics (Clash Royale)** (`tower-lanes/merge-tactics`) — Спільний пул — вичерпується для всіх гравців разом. [Джерело](<https://supercell.com/en/games/clashroyale/blog/release-notes/merge-tactics-season-11-november-changes/>)
3. **Dota Auto Chess** (`tower-lanes/dota-auto-chess`) — Спільний скінченний пул копій і шанси магазину за рівнем. [Джерело](<https://en.wikipedia.org/wiki/Dota_Auto_Chess>)
4. **Dota Underlords** (`tower-lanes/dota-underlords`) — Duos: два гравці з одним HP і XP (спільний стан, два вводи). [Джерело](<https://en.wikipedia.org/wiki/Dota_Underlords>)
5. **Hearthstone Battlegrounds** · **Для першого прототипу** (`tower-lanes/hearthstone-battlegrounds`) — Спільний обмежений пул копій (купив ти — менше в інших). [Джерело](<https://hearthstone.blizzard.com/en-us/news/23156373/introducing-hearthstone-battlegrounds>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`hand-of-tiles` — Кожен учасник має власний набір доступних плиток.

## Непевне
—

## Чернетка картки
```yaml
- shared-unit-pool: "🥉 Спільний запас юнітів, з якого добирають гравці ✍️ — Спільний запас юнітів, з якого добирають гравці."
```
