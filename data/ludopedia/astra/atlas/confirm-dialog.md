---
id: confirm-dialog
written: template
kind: catalog
name_ua: "Діалог підтвердження"
zone: interface/menus
games: 17
coin: wood
coin_seen: {}
---
# Діалог підтвердження

## Суть
Перед незворотною дією — вийти без збереження, почати заново, стерти збереження — питання «Ви впевнені?» з «Так» і «Ні»; «Ні» повертає все як було.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | продовжити збережену гру? Так / Ні (кнопка «No» з 1.3.0) · Confirm з кимось не на своєму місці · Ви впевнені? Помилка — вибування | `tactics/enyo` · `pencil-logic/is-this-seat-taken` · `hidden-deduction/cluedo` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **ENYO** (`tactics/enyo`) — Confirm-dialog: продовжити збережену гру? [Джерело](<https://apps.apple.com/us/app/enyo/id1118353232>)
2. **Is This Seat Taken?** (`pencil-logic/is-this-seat-taken`) — Confirm-dialog: Confirm з кимось не на своєму місці; Restart. [Джерело](<https://store.steampowered.com/app/3035120/Is_This_Seat_Taken/>)
3. **Cluedo (Clue; «Клуедо»)** (`hidden-deduction/cluedo`) — Confirm-dialog перед обвинуваченням («Ви впевнені? [Джерело](<https://store.steampowered.com/app/794800/ClueCluedo_Classic_Edition/>)
4. **Elevator Saga** (`program-robots/elevator-saga`) — Confirm-dialog — перед Reset і Undo reset. [Джерело](<https://play.elevatorsaga.com/>)
5. **Blind Sweeper** · **Для першого прототипу** (`hidden-deduction/blind-sweeper`) — Confirm-dialog — повторне R для рестарту під час партії (голосом, не модалом). [Джерело](<https://cubenape.itch.io/blind-sweeper>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`stats-window` — Екран з лічильниками за всі партії: зіграно, виграно, серії, середній час.

## Непевне
—
