---
id: ascension-levels
written: template
kind: new
name_ua: "Рівні складності, що відкриваються перемогами"
zone: game-logic/difficulty
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Рівні складності, що відкриваються перемогами

## Суть
Рівні складності, що відкриваються перемогами. Один описаний варіант — «Кожна перемога додає накопичувальний модифікатор складності». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку умову або правило змінює режим | Кожна перемога додає накопичувальний модифікатор складності · Накопичувальні щаблі складності, що відкриваються перемогами (корони) · Режими: mode-classic з difficulty-presets | `tower-lanes/legend-of-keepers` · `word-number/cursed-words` · `falling-match/drop-duchy` |

Для чернетки можна взяти вісь «яку умову або правило змінює режим».

## Приклади
1. **Legend of Keepers** (`tower-lanes/legend-of-keepers`) — Режими: місії (5 на Майстра, ≈ 40 тижнів кожна) · mode-endless · +feature:ascension-levels — кожна перемога додає накопичувальний дебаф. [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)
2. **Cursed Words** (`word-number/cursed-words`) — Накопичувальні щаблі складності, що відкриваються перемогами (корони). [Джерело](<https://store.steampowered.com/app/3856460/>)
3. **Drop Duchy** (`falling-match/drop-duchy`) — Режими: mode-classic з difficulty-presets (5 рівнів), Trials, mode-endless (з 08.2025: четвертий акт, недобиті вороги шкодять напряму), Ascension — 10 щаблів модифікаторів (1.2). [Джерело](<https://store.steampowered.com/app/2525310/>)
4. **BroomSweeper** (`hidden-deduction/broomsweeper`) — Difficulty-select: 16 рівнів ascension. [Джерело](<https://store.steampowered.com/app/3473250/BroomSweeper/>)
5. **Necronator: Dead Wrong** · **Для першого прототипу** (`tower-lanes/necronator-dead-wrong`) — Рівні складності, що відкриваються перемогами. [Джерело](<https://store.steampowered.com/app/1144970/Necronator_Dead_Wrong/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`difficulty-levels` — Перед грою обираєш одну з щонайменше трьох складностей (сапер Beginner–Expert, швидкість 1–9 у Snake), і вона справді міняє гру: розмір поля, кількість мін чи ворогів, швидкість, силу AI-суперника.

## Непевне
—

## Чернетка картки
```yaml
- ascension-levels: "☘️ Рівні складності, що відкриваються перемогами ✍️ — Рівні складності, що відкриваються перемогами."
```
