---
id: elemental-resistance
written: template
kind: new
name_ua: "Стихії атак і опір (÷2)"
zone: entities/combat
games: 8
coin: tin
coin_seen: {"tin": 2}
---
# Стихії атак і опір (÷2)

## Суть
Стихії атак і опір (÷2). Один описаний варіант — «Стихії атак, опори й слабкості». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості беруть для вибору наслідку | Стихії атак, опори й слабкості · Ціль має опір цій стихії · Стихії атак і опір (÷2) | `tactics/telepath-tactics` · `tower-lanes/legend-of-keepers` · `tactics/mage-knight` |

Для чернетки можна взяти вісь «які властивості беруть для вибору наслідку».

## Приклади
1. **Telepath Tactics** (`tactics/telepath-tactics`) — Інформація: поле видно; клік по ворогу показує дальність руху, характеристики, опори, предмети й атаки. [Джерело](<https://store.steampowered.com/app/357940>)
2. **Legend of Keepers** (`tower-lanes/legend-of-keepers`) — Ціль має опір цій стихії. [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)
3. **Mage Knight Board Game** (`tactics/mage-knight`) — Стихії атак і опір (÷2). [Джерело](<https://www.ultraboardgames.com/mage-knight/game-rules.php>)
4. **King's Bounty: The Legend (King's Bounty. Легенда о рыцаре)** (`tactics/kings-bounty-the-legend`) — Загін (стек) гравця — ходить, атакує, застосовує талант; гине, коли вбито останню істоту. [Джерело](<https://en.wikipedia.org/wiki/King%27s_Bounty:_The_Legend>)
5. **Dofus (бойова система)** · **Для першого прототипу** (`tactics/dofus`) — Опором цілі до стихії закляття. [Джерело](<https://en.wikipedia.org/wiki/Dofus>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`melee-vs-ranged` — Сутність бʼє ціль на сусідній клітині й знімає їй HP, а не вбиває з першого дотику: ворог — гравця, зомбі — рослину перед собою (PvZ), гравець — ворога, в якого вперся (роглайки).

## Непевне
—

## Чернетка картки
```yaml
- elemental-resistance: "🌳 Стихії атак і опір (÷2) ✍️ — Стихії атак і опір (÷2)."
```
