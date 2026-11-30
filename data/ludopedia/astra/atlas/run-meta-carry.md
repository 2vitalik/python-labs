---
id: run-meta-carry
written: template
kind: new
name_ua: "Перенесення частини стану між забігами"
zone: levels/progression
games: 23
coin: tin
coin_seen: {"tin": 2}
---
# Перенесення частини стану між забігами

## Суть
Познач, які дані переживають кінець спроби. На старті нового забігу віднови ці значення, а решту ігрового стану створи заново.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що переноситься до наступного забігу | Перенесення юніта між забігами · Досвід ранів відкриває контент · Meta-progression: виплата після кожного забігу на постійні апгрейди й відкриття | `tactics/into-the-breach` · `maze-arcade/maze-mice` · `build-sim/atomicrops` |

Для чернетки можна взяти вісь «що переноситься до наступного забігу».

## Приклади
1. **Into the Breach** (`tactics/into-the-breach`) — Перенесення юніта між забігами. [Джерело](<https://www.ludo.guide/guide/into-the-breach/game-mechanics>)
2. **Maze Mice** (`maze-arcade/maze-mice`) — Досвід ранів відкриває контент. [Джерело](<https://store.steampowered.com/app/3385370/Maze_Mice/>)
3. **Atomicrops** (`build-sim/atomicrops`) — Meta-progression: виплата після кожного забігу на постійні апгрейди й відкриття (+run-meta-carry); роки 1–10 — щаблі складності (difficulty-presets), з роками менше HP і нові загрози. [Джерело](<https://store.steampowered.com/app/757320/Atomicrops/>)
4. **BroomSweeper** (`hidden-deduction/broomsweeper`) — Meta-progression: очки між забігами на стартові бонуси; персонажі й ключі відкриваються. [Джерело](<https://store.steampowered.com/app/3473250/BroomSweeper/>)
5. **Requiem of Reuinis (列乌尼斯的挽歌)** · **Для першого прототипу** (`roguelike/requiem-of-reuinis`) — День як забіг: тимчасові апгрейди скидаються, постійні лишаються (два шари стану). [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`meta-unlocks` — Після забігу онови набір доступних елементів і збережи його окремо від поточного поля.

## Непевне
—

## Чернетка картки
```yaml
- run-meta-carry: "🌳 Перенесення частини стану між забігами ✍️ — Познач, які дані переживають кінець спроби."
```
