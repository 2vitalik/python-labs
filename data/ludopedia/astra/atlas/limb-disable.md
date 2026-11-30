---
id: limb-disable
written: template
kind: new
name_ua: "Частина тіла на нулі вимикає функцію"
zone: entities/state
games: 8
coin: bronze
coin_seen: {"bronze": 2}
---
# Частина тіла на нулі вимикає функцію

## Суть
Частина тіла на нулі вимикає функцію. Один описаний варіант — «Тяжка травма вимикає функцію частини». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінює стан спорядження | Частина тіла на нулі вимикає функцію · «Ціль — частина тіла · Тяжка травма вимикає функцію частини | `roguelike/cataclysm-dark-days-ahead` · `tactics/phoenix-point` · `roguelike/stoneshard` |

Для чернетки можна взяти вісь «що змінює стан спорядження».

## Приклади
1. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Частина тіла (голова, торс, руки, ноги…) — голова/торс на нулі — смерть; кінцівка на нулі — перелом, потрібна шина. [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
2. **Phoenix Point** (`tactics/phoenix-point`) — «Ціль — частина тіла. [Джерело](<https://en.wikipedia.org/wiki/Phoenix_Point>)
3. **Stoneshard** (`roguelike/stoneshard`) — Тяжка травма вимикає функцію частини. [Джерело](<https://stoneshard.com/wiki/Injuries_%26_Pain>)
4. **GearHead (GearHead: Arena)** (`roguelike/gearhead`) — «Прицільний постріл у модуль. [Джерело](<https://www.roguebasin.com/index.php/GearHead>)
5. **Captive** · **Для першого прототипу** (`roguelike/captive`) — Частина тіла — захищає; на 0 — непридатна; потрібен рівень навички Robotics. [Джерело](<https://en.wikipedia.org/wiki/Captive_(video_game)>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`body-part-targeting` — Удар влучає в частину тіла.

## Непевне
—

## Чернетка картки
```yaml
- limb-disable: "🥉 Частина тіла на нулі вимикає функцію ✍️ — Частина тіла на нулі вимикає функцію."
```
