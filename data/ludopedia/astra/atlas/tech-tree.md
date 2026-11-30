---
id: tech-tree
written: template
kind: new
name_ua: "Дерево досліджень"
zone: game-logic/economy
games: 16
coin: bronze
coin_seen: {"tin": 1, "bronze": 5, "silver": 1}
---
# Дерево досліджень

## Суть
Дерево досліджень. Один описаний варіант — «Дерево технологій з передумовами». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості дає розвиток персонажа | Дерево технологій з передумовами · Дерево досліджень за токени · Дерево технологій | `tower-lanes/revenge-of-the-titans` · `connect-rotate/rail-route` · `tactics/polytopia` |

Для чернетки можна взяти вісь «які властивості дає розвиток персонажа».

## Приклади
1. **Revenge of the Titans** (`tower-lanes/revenge-of-the-titans`) — Дерево технологій з передумовами (DAG, до 7 батьків) і незворотним вибором. [Джерело](<https://en.wikipedia.org/wiki/Revenge_of_the_Titans>)
2. **Rail Route** (`connect-rotate/rail-route`) — Токени → дерево досліджень з порогами. [Джерело](<https://store.steampowered.com/app/1124180/Rail_Route/>)
3. **The Battle of Polytopia** (`tactics/polytopia`) — Tech-tree — радіальне дерево з 5 гілок з цінами. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_of_Polytopia>)
4. **Big Pharma** (`build-sim/big-pharma`) — Дерево досліджень відкриває будівлі. [Джерело](<https://en.wikipedia.org/wiki/Big_Pharma_(video_game)>)
5. **Requiem of Reuinis (列乌尼斯的挽歌)** · **Для першого прототипу** (`roguelike/requiem-of-reuinis`) — Дерево досліджень з ціною в матеріалах, що накопичуються кілька днів. [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🌳 1 · 🥉 5 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які властивості дає розвиток персонажа».

## Сусіди
`skill-tree` — Дерево вмінь за валюту.

## Непевне
—

## Чернетка картки
```yaml
- tech-tree: "🥉 Дерево досліджень ✍️ — Дерево досліджень."
```
