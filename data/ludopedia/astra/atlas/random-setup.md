---
id: random-setup
written: template
kind: new
name_ua: "Випадкова стартова позиція з обмеженнями"
zone: levels/generation
games: 8
coin: bronze
coin_seen: {"bronze": 1}
---
# Випадкова стартова позиція з обмеженнями

## Суть
Випадкова стартова позиція з обмеженнями. Один описаний варіант — «перемішати фігури по стартових точках». Відокрем побудову початкового поля від подальших ходів. Кожен створений приклад має пройти ту саму перевірку допустимості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | перемішати фігури по стартових точках · Рандомізація стартового розкладу предметів і набору потрібних частин — random-setup · онлайн-розстановка | `chess-abstract/jieqi` · `grid-platformer/starquake` · `chess-abstract/einstein-wurfelt-nicht` |

Для чернетки можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **Jieqi (揭棋)** (`chess-abstract/jieqi`) — Перемішати фігури по стартових точках. [Джерело](<https://zh.wikipedia.org/wiki/%E6%8F%AD%E6%A3%8B>)
2. **Starquake** (`grid-platformer/starquake`) — Рандомізація стартового розкладу предметів і набору потрібних частин — random-setup. [Джерело](<https://en.wikipedia.org/wiki/Starquake_(video_game)>)
3. **EinStein würfelt nicht!** (`chess-abstract/einstein-wurfelt-nicht`) — Online-multiplayer / гра поштою (Little Golem, MasterMoves, inetplay 2005–2008); random-setup онлайн. [Джерело](<https://en.wikipedia.org/wiki/EinStein_w%C3%BCrfelt_nicht!>)
4. **Lichess variants (варіанти шахів Lichess)** (`chess-abstract/lichess-variants`) — Відмінності поля: у Crazyhouse зʼявляються дві «кишені» (зона поза дошкою з взятими фігурами); у Three-check — лічильник шахів у стані; у Chess960 — стартова позиція з 960 варіантів (випадкова на старті партії). [Джерело](<https://lichess.org/variant>)
5. **Banqi (Half Chess, Dark Chess)** · **Для першого прототипу** (`chess-abstract/banqi`) — Info: hidden — закриті фігури невідомі обом гравцям; random: setup — випадковість лише в розкладі. [Джерело](<https://en.wikipedia.org/wiki/Banqi>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`random-soup` — Випадковий початковий стан клітинного автомата.

## Непевне
—

## Чернетка картки
```yaml
- random-setup: "🥉 Випадкова стартова позиція з обмеженнями ✍️ — Випадкова стартова позиція з обмеженнями."
```
