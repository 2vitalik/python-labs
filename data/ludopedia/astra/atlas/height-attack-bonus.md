---
id: height-attack-bonus
written: template
kind: new
name_ua: "Бонус атаки згори"
zone: entities/combat
games: 5
coin: wood
coin_seen: {"wood": 2, "tin": 1}
---
# Бонус атаки згори

## Суть
Бонус атаки згори. Один описаний варіант — «Вища позиція дає кубик». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| З якого боку атака змінює результат | Удар згори сильніший · Вища позиція дає кубик · Бонус атаки згори | `roguelike/azure-dreams` · `tactics/heroscape` · `tactics/triangle-strategy` |

Для чернетки можна взяти вісь «з якого боку атака змінює результат».

## Приклади
1. **Azure Dreams** (`roguelike/azure-dreams`) — Висота клітини як бонус до удару згори. [Джерело](<https://en.wikipedia.org/wiki/Azure_Dreams>)
2. **Heroscape** (`tactics/heroscape`) — Вища позиція дає кубик. [Джерело](<https://en.wikipedia.org/wiki/Heroscape>)
3. **Triangle Strategy** (`tactics/triangle-strategy`) — Бонус атаки згори. [Джерело](<https://en.wikipedia.org/wiki/Triangle_Strategy>)
4. **Mario + Rabbids Kingdom Battle** (`tactics/mario-rabbids-kingdom-battle`) — Квадратна сітка-арена з висотами (платформи, сходи, труби-телепорти); з висоти — бонус до шкоди. [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)
5. **Conflict of Heroes** · **Для першого прототипу** (`tactics/conflict-of-heroes`) — ±1 за висоту. [Джерело](<https://store.steampowered.com/app/510320>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «з якого боку атака змінює результат».

## Сусіди
`line-of-sight-attack` — Ворог стріляє чи бʼє, щойно ціль опинилась з ним на одному ряду чи стовпці і між ними нема перешкод (лучник у Hoplite, Медуза в Lolo, горохострел у PvZ).

## Непевне
—

## Чернетка картки
```yaml
- height-attack-bonus: "☘️ Бонус атаки згори ✍️ — ±1 за висоту."
```
