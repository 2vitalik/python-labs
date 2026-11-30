---
id: leader-death-lose
written: template
kind: new
name_ua: "Загибель лідера"
zone: game-logic/lose
games: 19
coin: wood
coin_seen: {"wood": 6}
---
# Загибель лідера

## Суть
Познач сутність, від якої залежить поразка сторони. Коли вона гине, заверши партію, навіть якщо інші її фігури ще можуть ходити.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чия загибель завершує партію | Перемога: destroyed(enemy_boss) / all_gone(enemy) / захист персонажа N ходів · Артефакт — позиційні/групові бафи, шанс воскресіння, трансформація при смерті, ефекти на… · Смерть лідера знищує всю його армію | `tactics/langrisser` · `tower-lanes/legend-of-keepers` · `tactics/chaos-battle-of-wizards` |

Для чернетки можна взяти вісь «чия загибель завершує партію».

## Приклади
1. **Langrisser** (`tactics/langrisser`) — Перемога: destroyed(enemy_boss) / all_gone(enemy) / захист персонажа N ходів. Поразка: смерть головного героя або захищуваного. [Джерело](<https://en.wikipedia.org/wiki/Langrisser>)
2. **Legend of Keepers** (`tower-lanes/legend-of-keepers`) — Артефакт — позиційні/групові бафи, шанс воскресіння, трансформація при смерті, ефекти на все підземелля. [Джерело](<https://fingerguns.net/reviews/2021/04/29/legend-of-keepers-review-pc-a-reverse-dungeon-crawler/>)
3. **Chaos: The Battle of Wizards (+ Chaos Reborn)** (`tactics/chaos-battle-of-wizards`) — Смерть лідера знищує всю його армію. [Джерело](<https://en.wikipedia.org/wiki/Chaos:_The_Battle_of_Wizards>)
4. **Sunken Stones** (`tactics/sunken-stones`) — Фігура-лідер: її смерть = поразка, на неї цілять вороги. [Джерело](<https://store.steampowered.com/app/2601810/Sunken_Stones/>)
5. **Bokosuka Wars** · **Для першого прототипу** (`tactics/bokosuka-wars`) — End-screen — поразка (повідомлення про смерть Сурена) або перемога. [Джерело](<https://en.wikipedia.org/wiki/Bokosuka_Wars>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 6. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`player-death` — Життя скінчились (лічильник «життя» = 0) — гра закінчується.

## Непевне
—

## Чернетка картки
```yaml
- leader-death-lose: "☘️ Загибель лідера ✍️ — Познач сутність, від якої залежить поразка сторони."
```
