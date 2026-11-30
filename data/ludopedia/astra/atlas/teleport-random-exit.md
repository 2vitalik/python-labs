---
id: teleport-random-exit
written: template
kind: catalog
name_ua: "Портал з випадковим виходом"
zone: entities/interact
games: 13
coin: tin
coin_seen: {}
---
# Портал з випадковим виходом

## Суть
Портал викидає щоразу в інше місце — в один із кількох виходів чи в будь-яку вільну клітину навмання (телепорт-пастка в роглайках); видно, що з того самого входу виходиш у різних місцях.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| У яке місце переноситься сутність | Main-menu — Play · Play levels · телепорт у випадкову клітину · кажани | `thinky/baba-is-you` · `roguelike/robots` · `hidden-deduction/hunt-the-wumpus` |

У каталозі слотів немає. Для обговорення можна взяти вісь «у яке місце переноситься сутність».

## Приклади
1. **Baba Is You** (`thinky/baba-is-you`) — Main-menu — Play · Play levels (рівні спільноти, після оновлення 2021) · Level editor · Settings · Credits · Exit. [Джерело](<https://en.wikipedia.org/wiki/Baba_Is_You>)
2. **Robots (BSD) / Chase / Daleks** (`roguelike/robots`) — Усе видно (info: full); випадковість — лише в розстановці на старті рівня і в точці телепорту (random: setup + runtime-телепорт, див. «Непевне»). [Джерело](<https://en.wikipedia.org/wiki/Robots_(1984_video_game)>)
3. **Hunt the Wumpus («Полювання на Вампуса»)** (`hidden-deduction/hunt-the-wumpus`) — Кажани. [Джерело](<https://en.wikipedia.org/wiki/Hunt_the_Wumpus>)
4. **Kroz** (`maze-arcade/kroz`) — Пастка-телепорт — переносить у випадкову клітину. [Джерело](<https://en.wikipedia.org/wiki/Kroz>)
5. **Wizardry: Proving Grounds of the Mad Overlord** · **Для першого прототипу** (`roguelike/wizardry`) — Пастка-телепорт (клітина) — переносить загін; в оригіналі без повідомлення. [Джерело](<https://en.wikipedia.org/wiki/Wizardry:_Proving_Grounds_of_the_Mad_Overlord>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`teleport` — Сімʼя: парні / односторонні / випадковий вихід.

## Непевне
—
