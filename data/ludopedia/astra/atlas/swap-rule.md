---
id: swap-rule
written: template
kind: new
name_ua: "Правило swap (pie)"
zone: game-logic/opponent
games: 7
coin: tin
coin_seen: {"tin": 1}
---
# Правило swap (pie)

## Суть
Правило swap (pie). Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка позиція чи дія змінює права учасників | тут swap/swap2 · Swap-rule (pie rule) як баланс першого ходу · Правило swap (pie) | `chess-abstract/line-games` · `chess-abstract/trike` · `chess-abstract/hex` |

Для чернетки можна взяти вісь «яка позиція чи дія змінює права учасників».

## Приклади
1. **N-in-a-row (Хрестики-нулики, Gomoku, Connect Four, Pentago…)** (`chess-abstract/line-games`) — Swap-dialog (gomoku swap/swap2): вибір кольору або додаткових каменів. [Джерело](<https://en.wikipedia.org/wiki/Tic-tac-toe>)
2. **Trike** (`chess-abstract/trike`) — Swap-rule (pie rule) як баланс першого ходу. [Джерело](<https://www.boardspace.net/english/about_trike.html>)
3. **Hex (Гекс)** (`chess-abstract/hex`) — Правило swap (pie). [Джерело](<https://en.wikipedia.org/wiki/Hex_(board_game)>)
4. **Tumbleweed** (`chess-abstract/tumbleweed`) — Swap / pie rule і кінець двома пасами. [Джерело](<https://www.boardspace.net/english/about_tumbleweed.html>)
5. **TwixT (Твікст)** · **Для першого прототипу** (`chess-abstract/twixt`) — У цифровій версії Pie: після першого ходу другий бачить «Swap / Play». [Джерело](<https://en.wikipedia.org/wiki/TwixT>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`rule-variants` — У налаштуваннях — щонайменше два перемикачі, що вмикають інше правило, а не інше число, і комбінуються між собою (варіанти шахів, правила B/S у Life, параметри головоломок Tatham).

## Непевне
—

## Чернетка картки
```yaml
- swap-rule: "🌳 Правило swap (pie) ✍️ — Правило swap (pie)."
```
