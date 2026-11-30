---
id: morale-states
written: template
kind: new
name_ua: "Мораль і втеча"
zone: entities/state
games: 11
coin: bronze
coin_seen: {"bronze": 1}
---
# Мораль і втеча

## Суть
Мораль і втеча. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | Мораль і втеча · Дві шкали в героя (HP і мораль) і дві різні нагороди за «вбити» та «налякати» · Крафт: рецепт + інструменти + компоненти + навичка ≈ 1.5 × складність, штрафи за світло й мораль | `tactics/battle-brothers` · `tower-lanes/legend-of-keepers` · `roguelike/cataclysm-dark-days-ahead` |

Для чернетки можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Battle Brothers** (`tactics/battle-brothers`) — Мораль як автомат станів (впевнений → вагається → тікає) з тригерами від подій поруч і ланцюговою панікою. [Джерело](<https://en.wikipedia.org/wiki/Battle_Brothers>)
2. **Legend of Keepers** (`tower-lanes/legend-of-keepers`) — Дві шкали в героя (HP і мораль) і дві різні нагороди за «вбити» та «налякати». [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)
3. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Крафт: рецепт + інструменти + компоненти + навичка ≈ 1.5 × складність, штрафи за світло й мораль (таблиця рецептів, перевірка вимог). [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
4. **Squad Leader** (`tactics/squad-leader`) — Morale −4»; немодифіковані 12 → disappear(unit). [Джерело](<https://en.wikipedia.org/wiki/Squad_Leader>)
5. **Heroes of Might and Magic III (Герої меча і магії III)** · **Для першого прототипу** (`tactics/heroes-of-might-and-magic-3`) — Мораль і удача: ймовірнісні зайва дія / паніка / подвійна шкода. [Джерело](<https://en.wikipedia.org/wiki/Heroes_of_Might_and_Magic_III>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`mana-pool-spells` — Кольори → мана → закляття.

## Непевне
—

## Чернетка картки
```yaml
- morale-states: "🥉 Мораль і втеча ✍️ — Мораль і втеча."
```
