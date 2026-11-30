---
id: reachable-highlight
written: template
kind: catalog
name_ua: "Досяжні клітини за хід"
zone: interface/hud
games: 47
coin: bronze
coin_seen: {}
---
# Досяжні клітини за хід

## Суть
Після вибору юніта підсвічуються всі клітини, куди він дійде за цей хід з урахуванням перешкод (тактики, Into the Breach). Це вже містить «Підсвітку легальних ходів» того самого юніта — заявляється одна з двох; шлях до однієї обраної клітини — «Превʼю шляху до цілі».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб керування | клавіатура · миша | `thinky/kickoff-league` · `tactics/civilization` |
| Що бачить або робить гравець | Клік по юніту → підсвітка досяжних клітин · для руху ATV · стрілки й кола | `tactics/civilization` · `hidden-deduction/tobago` · `thinky/kickoff-league` |

У каталозі слотів немає. Для обговорення можна взяти вісь «спосіб керування».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Клік по юніту → підсвітка досяжних клітин (з урахуванням MP), наведення на клітину → шлях і кількість ходів. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **Tobago** (`hidden-deduction/tobago`) — Позашляховик (ATV) — до 3 відрізків руху за хід. [Джерело](<https://how-to-play.s3.us-east-2.amazonaws.com/42215/rules/42215_rules.pdf>)
3. **Kickoff League** (`thinky/kickoff-league`) — Шари: розмітка поля → фішки гравців обох команд і судді → мʼяч → підсвітки (стрілки передач, зелені кола руху). [Джерело](<https://www.producthunt.com/products/kickoff-league>)
4. **Halma / Chinese checkers (Хальма / Китайські шашки)** (`chess-abstract/halma-chinese-checkers`) — Усі кінці ланцюгів. [Джерело](<https://en.wikipedia.org/wiki/Chinese_checkers>)
5. **Phoenix Point** · **Для першого прототипу** (`tactics/phoenix-point`) — Синім/жовтим, AP-панель з четвертинами, Will Points. [Джерело](<https://en.wikipedia.org/wiki/Phoenix_Point>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`highlights` — Сімʼя підсвіток на полі: виділена клітина, легальні ходи, конфлікти, останній хід, досяжні клітини, зона ураження, намір ворога, шлях.

## Непевне
—
