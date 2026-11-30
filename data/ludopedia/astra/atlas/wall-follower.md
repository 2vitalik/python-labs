---
id: wall-follower
written: template
kind: catalog
name_ua: "Ворог тримається стіни"
zone: entities/move
games: 10
coin: bronze
coin_seen: {"bronze": 2}
---
# Ворог тримається стіни

## Суть
Ворог іде вздовж стіни, тримаючись її лівим чи правим боком, і так обходить лабіринт (світлячки Boulder Dash, жуки Chip's Challenge); слот — який бік.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Бік · слот `side` | left／right | `dig-gravity/boulder-dash` |
| Об’єкт і його поведінка | Ворог тримається стіни · правило лівої руки — тут для героя, не ворога · ведмеді | `dig-gravity/boulder-dash` · `thinky/echochrome` · `push-slide/robbo` |

У картці вже є `side` (Бік).

## Приклади
1. **Boulder Dash** (`dig-gravity/boulder-dash`) — Ворог тримається стіни. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
2. **Echochrome** (`thinky/echochrome`) — Правило лівої руки — тут для героя, не ворога. [Джерело](<https://en.wikipedia.org/wiki/Echochrome>)
3. **Robbo** (`push-slide/robbo`) — Ведмеді. [Джерело](<https://en.wikipedia.org/wiki/Robbo_(video_game)>)
4. **Bone Cruncher** (`dig-gravity/bone-cruncher`) — Павук — тримається лівої стіни; Fozzy — правої. [Джерело](<https://en.wikipedia.org/wiki/Bone_Cruncher>)
5. **Emerald Mine** · **Для першого прототипу** (`dig-gravity/emerald-mine`) — Космічний корабель — тримається лівої сторони; смерть від дотику; вибух у порожнечу. [Джерело](<https://en.wikipedia.org/wiki/Emerald_Mine>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`trail-wall` — Після переміщення лиши позаду непрохідну клітину.

## Непевне
—
