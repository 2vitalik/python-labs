---
id: first-to-achieve-bonus
written: template
kind: new
name_ua: "Бонус першому, хто досяг"
zone: game-logic/score
games: 8
coin: wood
coin_seen: {"wood": 1}
---
# Бонус першому, хто досяг

## Суть
Бонус першому, хто досяг. Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За яку подію і скільки очок нараховують | Бонус першому, хто досяг · 5 сусідів) → ЯКЩО not occupied(bonus_cell) → ТО give(player, bonus_good) щораунду (фаза бонусів) · Бонус колонки — перший, хто закрив колонку, бере більше, інші його закреслюють | `board-digital/patchwork` · `board-digital/a-feast-for-odin-polyomino` · `board-digital/noch-mal` |

Для чернетки можна взяти вісь «за яку подію і скільки очок нараховують».

## Приклади
1. **Patchwork (Печворк)** (`board-digital/patchwork`) — Бонус першому, хто досяг. [Джерело](<https://www.ultraboardgames.com/patchwork/game-rules.php>)
2. **A Feast for Odin (Бенкет для Одіна) і поліоміно-заповнення** (`board-digital/a-feast-for-odin-polyomino`) — 5 сусідів) → ЯКЩО not occupied(bonus_cell) → ТО give(player, bonus_good) щораунду (фаза бонусів). [Джерело](<https://rulespal.com/a-feast-for-odin/rulebook>)
3. **Encore! (Noch mal!)** (`board-digital/noch-mal`) — Бонус колонки — перший, хто закрив колонку, бере більше, інші його закреслюють. [Джерело](<https://www.ultraboardgames.com/encore/game-rules.php>)
4. **The Castles of Burgundy (Замки Бургундії)** (`board-digital/the-castles-of-burgundy`) — Бонус кольору — перший / другий, хто заповнив усі клітини кольору. [Джерело](<https://rulespal.com/the-castles-of-burgundy/rulebook>)
5. **Trails of Tucana** · **Для першого прототипу** (`board-digital/trails-of-tucana`) — Червона бонус-карта — перший, хто зʼєднав дві показані памʼятки. [Джерело](<https://www.ultraboardgames.com/trails-of-tucana/game-rules.php>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`time-bonus` — Наприкінці рівня залишок часу перетворюється на очки — що швидше пройшов, то більше.

## Непевне
—

## Чернетка картки
```yaml
- first-to-achieve-bonus: "☘️ Бонус першому, хто досяг ✍️ — Бонус першому, хто досяг."
```
