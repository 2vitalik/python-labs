---
id: backstab-facing
written: template
kind: new
name_ua: "Удар ззаду за орієнтацією"
zone: entities/combat
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Удар ззаду за орієнтацією

## Суть
Удар ззаду за орієнтацією. Один описаний варіант — «Удар у спину за орієнтацією цілі». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| З якого боку атака змінює результат | Удар у спину за орієнтацією цілі · Атака лише вперед і вбивство збоку/ззаду через напрям погляду (порівняння векторів напрямку) · A стоїть за спиною B (з урахуванням facing) | `tactics/telepath-tactics` · `thinky/euclidean-skies` · `roguelike/deep-rune` |

Для чернетки можна взяти вісь «з якого боку атака змінює результат».

## Приклади
1. **Telepath Tactics** (`tactics/telepath-tactics`) — Backstab +50 % множником за орієнтацією наприкінці ходу і стан «awareness». [Джерело](<https://store.steampowered.com/app/357940>)
2. **Euclidean Skies** (`thinky/euclidean-skies`) — Атака лише вперед і вбивство збоку/ззаду через напрям погляду (порівняння векторів напрямку). [Джерело](<https://store.steampowered.com/app/983980/Euclidean_Skies/>)
3. **Deep Rune** (`roguelike/deep-rune`) — A стоїть за спиною B (з урахуванням facing). [Джерело](<https://store.steampowered.com/app/1631780/Deep_Rune/>)
4. **Mewgenics** (`tactics/mewgenics`) — Атака ззаду відносно орієнтації. [Джерело](<https://mewgenicswiki.org/articles/combat-positioning-terrain-guide>)
5. **Fidel Dungeon Rescue** · **Для першого прототипу** (`roguelike/fidel-dungeon-rescue`) — Слабкі місця ворогів (ззаду, після гавкоту, сплячий, трійка підряд) як таблиця умов «укус безкоштовний». [Джерело](<https://store.steampowered.com/app/573170/Fidel_Dungeon_Rescue/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`facing-hit-bonus` — Удар у фланг/тил.

## Непевне
—

## Чернетка картки
```yaml
- backstab-facing: "🌳 Удар ззаду за орієнтацією ✍️ — Удар ззаду за орієнтацією."
```
