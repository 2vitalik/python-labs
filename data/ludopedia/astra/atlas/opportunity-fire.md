---
id: opportunity-fire
written: template
kind: new
name_ua: "Постріл по рухомому ворогу в чужий хід"
zone: entities/combat
games: 5
coin: bronze
coin_seen: {"bronze": 2}
---
# Постріл по рухомому ворогу в чужий хід

## Суть
Постріл по рухомому ворогу в чужий хід. Один описаний варіант — «Постріл у чужий хід, якщо лишилось ≥½ AP». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка дія суперника запускає відповідь | Постріл у чужий хід, якщо лишилось ≥½ AP · Постріл по рухомому ворогу в чужий хід · опортуністична дія свіжого юніта | `tactics/laser-squad` · `tactics/steel-panthers` · `tactics/conflict-of-heroes` |

Для чернетки можна взяти вісь «яка дія суперника запускає відповідь».

## Приклади
1. **Rebelstar / Laser Squad** (`tactics/laser-squad`) — Постріл у чужий хід, якщо лишилось ≥½ AP. [Джерело](<https://en.wikipedia.org/wiki/Laser_Squad>)
2. **Steel Panthers** (`tactics/steel-panthers`) — Opportunity fire: постріл у чужий хід. [Джерело](<https://en.wikipedia.org/wiki/Steel_Panthers>)
3. **Conflict of Heroes** (`tactics/conflict-of-heroes`) — Опортуністична дія свіжого юніта. [Джерело](<https://store.steampowered.com/app/510320>)
4. **Combat Commander: Europe** (`tactics/combat-commander-europe`) — Настільна: рука карт, гравець оголошує наказ, відкриває карту й активує юніт / лідера з групою; у хід суперника — грає дії з руки як реакцію (особливо Fire у відповідь на рух). [Джерело](<https://www.gmtgames.com/p-1028-combat-commander-europemed-20th-anniversary-edition.aspx>)
5. **Squad Leader** · **Для першого прототипу** (`tactics/squad-leader`) — Маркер приховування — ховає склад стеку; вогонь по ньому — area fire (½). [Джерело](<https://en.wikipedia.org/wiki/Squad_Leader>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`telegraphed-intents` — Ворог обирає дію на хід раніше й наступного ходу виконує саме її, не переобираючи: гравець відійшов — удар падає на порожню клітину чи на того, хто там опинився (Into the Breach).

## Непевне
—

## Чернетка картки
```yaml
- opportunity-fire: "🥉 Постріл по рухомому ворогу в чужий хід ✍️ — Постріл по рухомому ворогу в чужий хід."
```
