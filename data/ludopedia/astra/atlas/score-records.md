---
id: score-records
written: template
kind: catalog
name_ua: "Рекорд"
zone: game-logic/score
games: 243
coin: tin
coin_seen: {}
---
# Рекорд

## Суть
Гра памʼятає найкращий результат (очки, час, ходи) — на всю гру чи на кожен рівень, це одна картка, — показує поруч із поточним і каже, коли побито. Після перезапуску — «Збереження рекордів і прогресу», запис результату у файл — «Результат партії у текстовий файл» (лаба 2), таблиця з іменами — «Таблиця рекордів», зірки — «Зірки за рівень».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані порівнюють наприкінці спроби | один hi-score · топ-4 · найкращий рахунок, кількість Qwirkle за партію | `maze-arcade/space-invaders` · `push-slide/kwirk` · `board-digital/qwirkle-ingenious` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані порівнюють наприкінці спроби».

## Приклади
1. **Space Invaders (Космічні загарбники)** (`maze-arcade/space-invaders`) — Hotseat — 2 гравці по черзі; score-records — один hi-score. [Джерело](<https://www.computerarcheology.com/Arcade/SpaceInvaders/>)
2. **Kwirk (Puzzle Boy)** (`push-slide/kwirk`) — Топ-4. [Джерело](<https://en.wikipedia.org/wiki/Kwirk>)
3. **Qwirkle + Ingenious (Квіркл, Genial)** (`board-digital/qwirkle-ingenious`) — Stats / score-records — найкращий рахунок, кількість Qwirkle за партію. [Джерело](<https://en.wikipedia.org/wiki/Qwirkle>)
4. **Kula World (Roll Away, KulaQuest)** (`grid-platformer/kula-world`) — Save-progress + score-records на memory card. [Джерело](<https://en.wikipedia.org/wiki/Kula_World>)
5. **Ghost Stories** · **Для першого прототипу** (`tower-lanes/ghost-stories`) — Stats — бланк рахунку в коробці (таблиця очок за партію). [Джерело](<https://www.ultraboardgames.com/ghost-stories/game-rules.php>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`save-progress` — Рекорди, відкриті й пройдені рівні, зірки, налаштування лишаються після перезапуску (файл): викладач закриває гру, відкриває знову — усе на місці.

## Непевне
—
