---
id: facing-hit-bonus
written: template
kind: new
name_ua: "Удар у фланг/тил"
zone: entities/combat
games: 10
coin: tin
coin_seen: {"tin": 3}
---
# Удар у фланг/тил

## Суть
Удар у фланг/тил. Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| З якого боку атака змінює результат | Поки агент не рухається, ворог не повертається, тому агент може завдати удару ззаду. · Атака прийшла з боку (фронт / бік / тил) · Положення за спиною монстра дає нападнику бонус до удару. | `tactics/fights-in-tight-spaces` · `tower-lanes/eye-of-judgment` · `tactics/kingdom-death-monster` |

Для чернетки можна взяти вісь «з якого боку атака змінює результат».

## Приклади
1. **Fights in Tight Spaces** (`tactics/fights-in-tight-spaces`) — Поки агент не рухається, ворог не повертається, тому агент може завдати удару ззаду. [Джерело](<https://steamah.com/fights-in-tight-spaces-tips-tricks-core-mechanics/>)
2. **The Eye of Judgment** (`tower-lanes/eye-of-judgment`) — Атака прийшла з боку (фронт / бік / тил). [Джерело](<https://en.wikipedia.org/wiki/The_Eye_of_Judgment>)
3. **Kingdom Death: Monster** (`tactics/kingdom-death-monster`) — Положення за спиною монстра дає нападнику бонус до удару. [Джерело](<https://en.wikipedia.org/wiki/Kingdom_Death:_Monster>)
4. **Final Fantasy Tactics** (`tactics/final-fantasy-tactics`) — Напрямок погляду + бонус за удар у фланг/тил. [Джерело](<https://en.wikipedia.org/wiki/Final_Fantasy_Tactics>)
5. **Rondo of Swords** · **Для першого прототипу** (`tactics/rondo-of-swords`) — Бонус за кут атаки (спереду / збоку / ззаду) і «юніт дивиться туди, куди йшов». [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`armor-by-facing` — Броня за стороною удару.

## Непевне
—

## Чернетка картки
```yaml
- facing-hit-bonus: "🌳 Удар у фланг/тил ✍️ — Удар у фланг/тил."
```
