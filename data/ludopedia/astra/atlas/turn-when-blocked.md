---
id: turn-when-blocked
written: template
kind: catalog
name_ua: "Поворот при упорі"
zone: entities/move
games: 25
coin: tin
coin_seen: {"wood": 2, "tin": 2}
---
# Поворот при упорі

## Суть
Сутність, що сама їде вперед, біля перешкоди обирає новий бік: ліворуч чи праворуч, назад або випадковий вільний; слот — який варіант (ворожі танки Battle City, мʼячик у New Ball Game). Новий випадковий бік на кожному кроці — «Випадкове блукання»; просто стоїть біля стіни — «Непрохідні клітини», не ця картка.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | розворот біля стіни · праворуч біля стіни · стіна → праворуч | `dig-gravity/lemmings` · `maze-arcade/chuchu-rocket` · `program-robots/rush-two-tribes` |

У картці вже є `turn` (Поворот).

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Climber — біля стіни лізе вгору замість розвороту; під навісом падає. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **ChuChu Rocket!** (`maze-arcade/chuchu-rocket`) — Автономні агенти «прямо, біля стіни праворуч» + стрілки на клітинах як непряме керування. [Джерело](<https://en.wikipedia.org/wiki/ChuChu_Rocket!>)
3. **RUSH (Two Tribes)** (`program-robots/rush-two-tribes`) — Стіна, блок рівня — упор: куб повертає праворуч, поворот коштує короткої затримки. [Джерело](<https://store.steampowered.com/app/38720/RUSH/>)
4. **Theta and Paralldox on Worldlines** (`thinky/theta-and-paralldox-on-worldlines`) — Тета ходить сіткою за вводом гравця, але, впершись у стіну чи нерухомий обʼєкт, не зупиняється, а повертає до наступного вільного напрямку проти годинникової стрілки. [Джерело](<https://store.steampowered.com/app/3219580/>)
5. **Mekorama** · **Для першого прототипу** (`grid-platformer/mekorama`) — R/L-бот «вперед, при упорі поворот» (класичний turn-when-blocked). [Джерело](<https://en.wikipedia.org/wiki/Mekorama>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 2 · 🌳 2. Серед оцінок є така сама монетка.

## Сусіди
`impassable-cells` — Стіна не пускає на свою клітину — хід просто не відбувається.

## Непевне
—
