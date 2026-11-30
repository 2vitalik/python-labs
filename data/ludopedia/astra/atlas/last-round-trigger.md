---
id: last-round-trigger
written: template
kind: new
name_ua: "Хтось закінчив — решта мають ще хід"
zone: game-logic/opponent
games: 8
coin: wood
coin_seen: {"wood": 1}
---
# Хтось закінчив — решта мають ще хід

## Суть
Хтось закінчив — решта мають ще хід. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає порядок або тривалість ходів | Хтось закінчив — решта мають ще хід · Кінець: перший, хто заповнить полицю, запускає останнє коло · Хід = кидок активного гравця | `board-digital/barenpark` · `board-digital/my-shelfie` · `board-digital/noch-mal` |

Для чернетки можна взяти вісь «що визначає порядок або тривалість ходів».

## Приклади
1. **Bärenpark** (`board-digital/barenpark`) — Хтось закінчив — решта мають ще хід. [Джерело](<https://en.wikipedia.org/wiki/B%C3%A4renpark>)
2. **My Shelfie** (`board-digital/my-shelfie`) — Кінець: перший, хто заповнить полицю, запускає останнє коло — грають, доки не походить гравець праворуч від першого (усі мають порівну ходів). [Джерело](<https://en.boardgamearena.com/gamepanel?game=myshelfie>)
3. **Encore! (Noch mal!)** (`board-digital/noch-mal`) — Хід = кидок активного гравця; усі інші одночасно обирають свою пару з решти кубиків — time: turn з паралельними діями. [Джерело](<https://www.ultraboardgames.com/encore/game-rules.php>)
4. **Ticket to Ride** (`board-digital/ticket-to-ride`) — Тригер кінця «ще одне коло всім». [Джерело](<https://en.wikipedia.org/wiki/Ticket_to_Ride_(board_game)>)
5. **Kingdom Builder** · **Для першого прототипу** (`board-digital/kingdom-builder`) — Гравець добрав карту (визначає наступний хід). [Джерело](<https://en.wikipedia.org/wiki/Kingdom_Builder>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`async-multiplayer` — Letterpress, Words With Friends: партія триває днями, нотифікації про хід.

## Непевне
—

## Чернетка картки
```yaml
- last-round-trigger: "☘️ Хтось закінчив — решта мають ще хід ✍️ — Хтось закінчив — решта мають ще хід."
```
