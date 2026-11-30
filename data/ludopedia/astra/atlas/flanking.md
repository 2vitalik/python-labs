---
id: flanking
written: template
kind: new
name_ua: "Обхід укриття"
zone: entities/combat
games: 9
coin: bronze
coin_seen: {"bronze": 1}
---
# Обхід укриття

## Суть
Обхід укриття. Один описаний варіант — «тут бонус за сусідніх своїх при атаці міста». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| З якого боку атака змінює результат | тут бонус за сусідніх своїх при атаці міста · Обхід укриття · атака ззаду/збоку | `tactics/civilization` · `tactics/xcom` · `thinky/euclidean-skies` |

Для чернетки можна взяти вісь «з якого боку атака змінює результат».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Тут бонус за сусідніх своїх при атаці міста. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Ядро — позиційна гра: укриття знижує шанс по тобі, обхід із флангу знімає його повністю, Overwatch караючи стріляє по тому, хто рухається. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
3. **Euclidean Skies** (`thinky/euclidean-skies`) — Атака ззаду/збоку. [Джерело](<https://store.steampowered.com/app/983980/Euclidean_Skies/>)
4. **Warhammer Underworlds** (`tactics/warhammer-underworlds`) — 5 жетонів місцевості: двосторонні — скарб / укриття; кожна територія має ≥ 1; не ближче 2 гексів один до одного й не на краю (якщо можна інакше). [Джерело](<https://rulespal.com/warhammer-underworlds/rulebook>)
5. **D&D grid combat (Dungeons & Dragons 5e)** · **Для першого прототипу** (`tactics/dnd-grid-combat`) — Флангування за протилежними сторонами простору. [Джерело](<https://www.dndbeyond.com/sources/dnd/basic-rules-2014/combat>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`cover-system` — Під час розрахунку атаки врахуй укриття біля цілі.

## Непевне
—

## Чернетка картки
```yaml
- flanking: "🥉 Обхід укриття ✍️ — Обхід укриття."
```
