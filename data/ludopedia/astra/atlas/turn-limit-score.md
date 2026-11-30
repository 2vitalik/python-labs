---
id: turn-limit-score
written: template
kind: new
name_ua: "Очки за обмежену кількість ходів"
zone: game-logic/win
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Очки за обмежену кількість ходів

## Суть
Очки за обмежену кількість ходів. Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обмежує дію | час · кількість ходів | `tactics/dragon-quest-wars` · `tactics/mario-rabbids-kingdom-battle` |
| Умова або наслідок правила | Очки за обмежену кількість ходів · 🟩 Трава — дає очки 🦌 і прокладає шлях 🏰; сама очок не має · 3 раунди × 4 ходи | `tactics/polytopia` · `board-digital/teenyshire` · `tactics/warhammer-underworlds` |

Для чернетки можна взяти вісь «що обмежує дію».

## Приклади
1. **The Battle of Polytopia** (`tactics/polytopia`) — Perfection: обмежено 30 ходів, мета — очки, а не знищення. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_of_Polytopia>)
2. **TeenyShire** (`board-digital/teenyshire`) — 🟩 Трава — дає очки 🦌 і прокладає шлях 🏰; сама очок не має. [Джерело](<https://dr-d-king.itch.io/teenyshire>)
3. **Warhammer Underworlds** (`tactics/warhammer-underworlds`) — Гра — рівно 3 раунди, у кожному гравці по черзі роблять по 4 ходи: один боєць — одна дія (рух, атака, ривок, захист, фокус), після кожної дії — крок сили, де обидва по черзі грають картки. [Джерело](<https://rulespal.com/warhammer-underworlds/rulebook>)
4. **Dragon Quest Wars** (`tactics/dragon-quest-wars`) — Turn-timer — 60 с на планування онлайн; ліміт часу в Survival. [Джерело](<https://en.wikipedia.org/wiki/Dragon_Quest_Wars>)
5. **Mario + Rabbids Kingdom Battle** · **Для першого прототипу** (`tactics/mario-rabbids-kingdom-battle`) — Зона цілі — дійти героєм за ліміт ходів. [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`target-score-rounds` — Раунд: набрати ціль за N ходів.

## Непевне
—

## Чернетка картки
```yaml
- turn-limit-score: "☘️ Очки за обмежену кількість ходів ✍️ — Очки за обмежену кількість ходів."
```
