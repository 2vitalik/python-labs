---
id: flood-reveal
written: template
kind: catalog
name_ua: "Каскадне відкриття нулів"
zone: interface/input
games: 20
coin: bronze
coin_seen: {"wood": 1, "tin": 1}
---
# Каскадне відкриття нулів

## Суть
Клік по клітині без сусідніх мін відкриває всіх сусідів, а від кожного нового нуля — далі, доки не впреться в числа (Minesweeper). Слот — 4 чи 8 сусідів.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Сусідство · слот `neighborhood` | 4／8 | `hidden-deduction/minesweeper` |
| Що бачить або робить гравець | Каскадне відкриття нулів · каскад нулів · каскад | `hidden-deduction/minesweeper` · `hidden-deduction/mamono-sweeper` · `hidden-deduction/venom-sweep` |

У картці вже є `neighborhood` (Сусідство).

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Каскадне відкриття нулів. [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Mamono Sweeper** (`hidden-deduction/mamono-sweeper`) — Каскад нулів. [Джерело](<https://www.mzrg.com/mines/mamono.shtml>)
3. **Venom Sweep** (`hidden-deduction/venom-sweep`) — Каскад. [Джерело](<https://houjousxnnyside.itch.io/venom-sweep>)
4. **Kaboom (+ LuckSweeper, Pure Skill Minesweeper, Tatham Mines — сапер, що карає або прощає вгадування)** (`hidden-deduction/kaboom`) — Відкрита клітина-число — кількість мін серед 8 сусідів; 0 — каскадне відкриття. [Джерело](<https://pwmarcz.pl/kaboom/>)
5. **Globesweeper** · **Для першого прототипу** (`hidden-deduction/globesweeper`) — Рекурсивне відкриття (повтор з minesweeper, для правила трьох). [Джерело](<https://store.steampowered.com/app/982220/>)

## Ціна
Каталог — 🥉. У файлах ігор — ☘️ 1 · 🌳 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`chord-click` — Клік (обома кнопками чи середньою) по відкритому числу, біля якого вже стоїть стільки ж прапорців, відкриває решту його сусідів.

## Непевне
—
