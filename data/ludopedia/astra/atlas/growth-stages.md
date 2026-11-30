---
id: growth-stages
written: template
kind: new
name_ua: "Стадії росту з цінами"
zone: entities/state
games: 10
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Стадії росту з цінами

## Суть
Стадії росту з цінами. Один описаний варіант — «тут стадії за рівнем героя». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | Стадії росту з цінами · тут стадії за рівнем героя · Стадії росту за днями | `board-digital/photosynthesis` · `roguelike/dragon-crystal` · `build-sim/harvest-moon` |

Для чернетки можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Photosynthesis (Фотосинтез)** (`board-digital/photosynthesis`) — Стадії росту як ланцюг трансформацій з цінами. [Джерело](<https://www.ultraboardgames.com/photosynthesis/game-rules.php>)
2. **Dragon Crystal (ドラゴンクリスタル ツラニの迷宮)** (`roguelike/dragon-crystal`) — Супутник-барʼєр: іде слідом на клітину позаду, не бʼється, змінює вигляд за рівнем героя. [Джерело](<https://shrines.rpgclassics.com/sms/dragoncrystal/manual.shtml>)
3. **Harvest Moon (SNES)** (`build-sim/harvest-moon`) — Стадії росту за днями. [Джерело](<https://en.wikipedia.org/wiki/Harvest_Moon_(video_game)>)
4. **Watch Your Step (Aaron Steed)** (`push-slide/watch-your-step-steed`) — Слід, що через N ходів стає перешкодою: стадії росту на клітинах + пауза, коли клітина зайнята. [Джерело](<https://crabscout.com/app/discovery-watch-your-step/>)
5. **Animal Crossing — New Horizons (схрещування квітів)** · **Для першого прототипу** (`build-sim/acnh-flowers`) — Нащадок — зʼявляється вранці на вільній сусідній клітині в стадії бутона. [Джерело](<https://joeyparrish.github.io/acnh-flowers/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яке значення змінюється та що запускає перехід».

## Сусіди
`blob-growth` — Амеба щотіку з деякою ймовірністю розростається на сусідню вільну клітину.

## Непевне
—

## Чернетка картки
```yaml
- growth-stages: "☘️ Стадії росту з цінами ✍️ — Стадії росту з цінами."
```
