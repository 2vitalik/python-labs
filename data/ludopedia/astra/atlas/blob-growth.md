---
id: blob-growth
written: template
kind: catalog
name_ua: "Аміба росте"
zone: entities/state
games: 8
coin: bronze
coin_seen: {"bronze": 1, "silver": 1}
---
# Аміба росте

## Суть
Амеба щотіку з деякою ймовірністю розростається на сусідню вільну клітину; завелика — стає камінням, замкнена так, що рости нікуди, — алмазами (Boulder Dash). Ці перетворення входять сюди, «Перетворення на інший тип» за них не заявляється.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | Амеба: ріст і перетворення групи · випадковий ріст рослини · цвіль | `dig-gravity/boulder-dash` · `thinky/starseed-pilgrim` · `hidden-deduction/broomsweeper` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Boulder Dash** (`dig-gravity/boulder-dash`) — Амеба: ріст і перетворення групи. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
2. **Starseed Pilgrim** (`thinky/starseed-pilgrim`) — Ріст рослини за правилом кольору: клітинний автомат на одну рослину з чергою росту. [Джерело](<https://en.wikipedia.org/wiki/Starseed_Pilgrim>)
3. **BroomSweeper** (`hidden-deduction/broomsweeper`) — Цвіль. [Джерело](<https://store.steampowered.com/app/3473250/BroomSweeper/>)
4. **ZZT** (`maze-arcade/zzt`) — Слиз. [Джерело](<https://en.wikipedia.org/wiki/ZZT>)
5. **Repton 1–3** · **Для першого прототипу** (`dig-gravity/repton`) — Грибок — без фіналу-перетворення. [Джерело](<https://en.wikipedia.org/wiki/Repton_(video_game)>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 1 · 🥈 1. Серед оцінок є така сама монетка.

## Сусіди
`cell-transform` — Подія міняє тип сутності, і далі вона поводиться за правилами нового типу, а не лише виглядає інакше: заморожений ворог стає крижаним блоком, який можна штовхати (Kickle Cubicle).

## Непевне
—
