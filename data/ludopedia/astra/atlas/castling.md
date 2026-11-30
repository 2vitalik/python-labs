---
id: castling
written: template
kind: catalog
name_ua: "Рокіровка"
zone: entities/legality
games: 15
coin: tin
coin_seen: {"bronze": 1}
---
# Рокіровка

## Суть
Король іде на дві клітини до тури, а тура перестрибує через нього — одним ходом; можна, лише якщо обидва ще не ходили, між ними пусто, а король не під шахом і не проходить через бите поле.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Звідки і куди можна пересунути фігуру | Рокіровка · шахове ядро · три домовленості (Cylinder) | `chess-abstract/chess` · `hidden-deduction/reconnaissance-blind-chess` · `chess-abstract/wraparound-chess` |

У каталозі слотів немає. Для обговорення можна взяти вісь «звідки і куди можна пересунути фігуру».

## Приклади
1. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Рокіровка. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
2. **Reconnaissance Blind Chess (RBC)** (`hidden-deduction/reconnaissance-blind-chess`) — Шахове ядро. [Джерело](<https://rbc.jhuapl.edu/gameRules>)
3. **Шахи без країв — циліндричні (Cylinder) і кругові (Circular / Byzantine)** (`chess-abstract/wraparound-chess`) — Три домовленості: (1) звичайна, але не з турою через шов; (2) заборонена — на циліндрі всі вертикалі однаково відкриті; (3) звичайна плюс через шов, король іде на 2 у бік тури. [Джерело](<https://en.wikipedia.org/wiki/Circular_chess>)
4. **Circe chess (шахи «Цирцея»)** (`chess-abstract/circe-chess`) — Відроджена тура — може рокірувати (якщо король не ходив). [Джерело](<https://en.wikipedia.org/wiki/Circe_chess>)
5. **Chess 2: The Sequel (Sirlin's Chess)** · **Для першого прототипу** (`chess-abstract/chess-2-sequel`) — Класична армія — звичайні шахи; єдина армія з рокіровкою. [Джерело](<https://en.wikipedia.org/wiki/Chess_2:_The_Sequel>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`pawn-promotion` — Пішак, що дійшов до останнього ряду, перетворюється на сильнішу фігуру — у шахах гравець обирає яку (дамка в шашках, зона перетворення в сьоґі).

## Непевне
—
