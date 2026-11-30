---
id: crafting-recipes
written: template
kind: new
name_ua: "Крафт предметів за рецептами"
zone: game-logic/economy
games: 9
coin: bronze
coin_seen: {"bronze": 4}
---
# Крафт предметів за рецептами

## Суть
Крафт предметів за рецептами. Один описаний варіант — «Рецепт: інструменти + компоненти + навичка». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які складники потрібні для результату | Рецепт: інструменти + компоненти + навичка · Крафт предметів за рецептами · Кампанія сезонами з ростером п'яти акторів | `roguelike/cataclysm-dark-days-ahead` · `dig-gravity/mine-blocks` · `tactics/chroma-squad` |

Для чернетки можна взяти вісь «які складники потрібні для результату».

## Приклади
1. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Крафт: рецепт + інструменти + компоненти + навичка ≈ 1.5 × складність, штрафи за світло й мораль (таблиця рецептів, перевірка вимог). [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
2. **Mine Blocks** (`dig-gravity/mine-blocks`) — Крафт предметів за рецептами. [Джерело](<https://mineblocks.com/>)
3. **Chroma Squad** (`tactics/chroma-squad`) — Кампанія сезонами з ростером п'яти акторів; дерева навичок, випадкове спорядження, крафт, три кінцівки (+multiple-endings). [Джерело](<https://en.wikipedia.org/wiki/Chroma_Squad>)
4. **Cross Blitz** (`tower-lanes/cross-blitz`) — Колекція: купівля карт за гроші й Dawn Dollars, крафт (Meld) із матеріалів боїв. [Джерело](<https://en.wikipedia.org/wiki/Cross_Blitz>)
5. **Requiem of Reuinis (列乌尼斯的挽歌)** · **Для першого прототипу** (`roguelike/requiem-of-reuinis`) — Відкрити рецепт / слот спорядження / постійний стат. [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`core-deposit` — Склад-ядро: предмет у ядро = валюта.

## Непевне
—

## Чернетка картки
```yaml
- crafting-recipes: "🥉 Крафт предметів за рецептами ✍️ — Крафт предметів за рецептами."
```
