---
id: terrain-defense
written: template
kind: new
name_ua: "Захист від місцевості"
zone: entities/combat
games: 7
coin: tin
coin_seen: {"tin": 1}
---
# Захист від місцевості

## Суть
Захист від місцевості. Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості беруть для вибору наслідку | DRM терену · Захист від місцевості · Rugged defense: захисник стріляє першим, атакувальник воює close defense | `tactics/squad-leader` · `tactics/battle-for-wesnoth` · `tactics/panzer-general` |

Для чернетки можна взяти вісь «які властивості беруть для вибору наслідку».

## Приклади
1. **Squad Leader** (`tactics/squad-leader`) — IFT: сума FP → колонка «не більше суми», множники ×2/×½ з накопиченням, DRM терену й лідера → результат. [Джерело](<https://en.wikipedia.org/wiki/Squad_Leader>)
2. **The Battle for Wesnoth (Битва за Веснот)** (`tactics/battle-for-wesnoth`) — Захист від місцевості. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_for_Wesnoth>)
3. **Panzer General** (`tactics/panzer-general`) — Rugged defense: захисник стріляє першим, атакувальник воює close defense. [Джерело](<https://en.wikipedia.org/wiki/Panzer_General>)
4. **Master of Monsters** (`tactics/master-of-monsters`) — Літаючий монстр — не отримує бонусу захисту від місцевості. [Джерело](<https://en.wikipedia.org/wiki/Master_of_Monsters>)
5. **Battle Isle** · **Для першого прототипу** (`tactics/battle-isle`) — Захист від копіювання: код (CONRA) для гри проти компʼютера — confirm-dialog з кодом. [Джерело](<https://en.wikipedia.org/wiki/Battle_Isle>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`terrain-bonus` — Бонус від клітини.

## Непевне
—

## Чернетка картки
```yaml
- terrain-defense: "🌳 Захист від місцевості ✍️ — Захист від місцевості."
```
