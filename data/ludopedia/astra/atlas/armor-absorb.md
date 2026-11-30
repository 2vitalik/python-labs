---
id: armor-absorb
written: template
kind: new
name_ua: "Броня поглинає урон до HP"
zone: entities/state
games: 8
coin: wood
coin_seen: {"wood": 2}
---
# Броня поглинає урон до HP

## Суть
Броня поглинає урон до HP. Один описаний варіант — «Броня поглинає шкоду до HP». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| На які сутності діє модифікатор | Броня поглинає шкоду до HP · Шолом — броня проти ударів; важкий шолом зменшує стати носія · Предмет-зброя/броня — ефективність від матеріалу й навички категорії + знайомства з цим предметом | `falling-match/dungeon-raid` · `tactics/pit-people` · `roguelike/ivan` |

Для чернетки можна взяти вісь «на які сутності діє модифікатор».

## Приклади
1. **Dungeon Raid** (`falling-match/dungeon-raid`) — ±броня, окремо від HP (поглинає шкоду першою). [Джерело](<https://www.pocketgamer.com/dungeon-raid/review/>)
2. **Pit People** (`tactics/pit-people`) — Шолом — броня проти ударів; важкий шолом зменшує стати носія. [Джерело](<https://worthplaying.com/article/2018/4/11/reviews/108196-pc-review-pit-people/>)
3. **IVAN (Iter Vehemens ad Necem)** (`roguelike/ivan`) — Предмет-зброя/броня — ефективність від матеріалу й навички категорії + знайомства з цим предметом. [Джерело](<https://www.roguebasin.com/index.php/IVAN>)
4. **Puzzle Quest: Challenge of the Warlords** (`falling-match/puzzle-quest`) — Броня поглинає урон перед HP. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>)
5. **Fallout 1–2 (покроковий бій)** · **Для першого прототипу** (`tactics/fallout-classic-combat`) — Inventory-window — рюкзак, руки, броня; custom-window бартеру (shop-window) з торговцями. [Джерело](<https://en.wikipedia.org/wiki/Fallout_(video_game)>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`mana-pool-spells` — Кольори → мана → закляття.

## Непевне
—

## Чернетка картки
```yaml
- armor-absorb: "☘️ Броня поглинає урон до HP ✍️ — Броня поглинає урон до HP."
```
