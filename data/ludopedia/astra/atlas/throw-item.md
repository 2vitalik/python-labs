---
id: throw-item
written: template
kind: new
name_ua: "Кинути предмет з рук"
zone: entities/combat
games: 14
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Кинути предмет з рук

## Суть
Кинути предмет з рук. Один описаний варіант — «Кинути будь-який предмет». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чим визначається уражена ціль | Кинути будь-який предмет · сковорідка · «Кинути предмет | `roguelike/mystery-dungeon` · `connect-rotate/feed-all-monsters` · `dig-gravity/flappy` |

Для чернетки можна взяти вісь «чим визначається уражена ціль».

## Приклади
1. **Mystery Dungeon (Shiren the Wanderer, Pokémon Mystery Dungeon)** (`roguelike/mystery-dungeon`) — Throw-item універсальний: будь-який предмет летить по прямій, ефект визначається класом предмета на цілі (таблиця «клас предмета × ціль»). [Джерело](<https://en.wikipedia.org/wiki/Mystery_Dungeon>)
2. **Feed All Monsters** (`connect-rotate/feed-all-monsters`) — Сковорідка. [Джерело](<https://store.steampowered.com/app/1597720/Feed_All_Monsters/>)
3. **Flappy (フラッピー)** (`dig-gravity/flappy`) — «Кинути предмет. [Джерело](<https://ja.wikipedia.org/wiki/フラッピー>)
4. **AmaZoo** (`grid-platformer/amazoo`) — Нести-покласти-кинути ящик у світі збоку з гравітацією (стан carrying + падіння після дії). [Джерело](<https://store.steampowered.com/app/3066360/AmaZoo/>)
5. **Fatal Labyrinth (死の迷宮)** · **Для першого прототипу** (`roguelike/fatal-labyrinth`) — Будь-який предмет можна вдягнути або кинути; кидок — дистанційна атака. [Джерело](<https://en.wikipedia.org/wiki/Fatal_Labyrinth>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «чим визначається уражена ціль».

## Сусіди
`item-identification` — Предмети одного виду спершу невідомі («синє зілля», «дивний сувій»): що вони роблять, гравець дізнається, лише використавши, — далі всі такі показуються під справжньою назвою (Rogue, NetHack).

## Непевне
—

## Чернетка картки
```yaml
- throw-item: "🌳 Кинути предмет з рук ✍️ — Кинути предмет з рук."
```
