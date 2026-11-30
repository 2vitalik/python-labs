---
id: meta-unlocks
written: template
kind: new
name_ua: "Відкриття нових можливостей між забігами"
zone: levels/progression
games: 27
coin: tin
coin_seen: {"wood": 1, "tin": 2, "bronze": 2}
---
# Відкриття нових можливостей між забігами

## Суть
Після забігу онови набір доступних елементів і збережи його окремо від поточного поля. На старті наступної спроби побудуй вибір із цього набору.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкривається для наступної спроби | Meta-progression: герої, тайли, навички відкриваються незалежно від результату забігу · Meta-progression: мета-валюта відкриває Omens, зброю, броню, будівлі · Meta-progression: постійні апгрейди | `roguelike/shogun-showdown` · `tactics/the-last-spell` · `thinky/blue-prince` |

Для чернетки можна взяти вісь «що відкривається для наступної спроби».

## Приклади
1. **Shogun Showdown** (`roguelike/shogun-showdown`) — Meta-progression: герої, тайли, навички відкриваються незалежно від результату забігу. [Джерело](<https://en.wikipedia.org/wiki/Shogun_Showdown>)
2. **The Last Spell** (`tactics/the-last-spell`) — Meta-progression: мета-валюта відкриває Omens, зброю, броню, будівлі; постійні бафи всім героям. [Джерело](<https://en.wikipedia.org/wiki/The_Last_Spell>)
3. **Blue Prince** (`thinky/blue-prince`) — Meta-progression: постійні апгрейди (+кроки/самоцвіти/монети на старті), частина предметів переходить між днями; Drafting Studio додає нові плани в пул; знайдені плани (Found Floorplans). [Джерело](<https://en.wikipedia.org/wiki/Blue_Prince_(video_game)>)
4. **One Step From Eden** (`tower-lanes/one-step-from-eden`) — Meta-progression: шкала завершення після кожного забігу відкриває персонажів і заклинання. [Джерело](<https://en.wikipedia.org/wiki/One_Step_From_Eden>)
5. **Dig Dig Boom** · **Для першого прототипу** (`dig-gravity/dig-dig-boom`) — Meta-progression: між забігами відкриваються нові предмети й косметика; предмети забігу губляться зі смертю. [Джерело](<https://store.steampowered.com/app/2026040/Dig_Dig_Boom/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2 · 🥉 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що відкривається для наступної спроби».

## Сусіди
`run-meta-carry` — Познач, які дані переживають кінець спроби.

## Непевне
—

## Чернетка картки
```yaml
- meta-unlocks: "🌳 Відкриття нових можливостей між забігами ✍️ — Після забігу онови набір доступних елементів і збережи його окремо від поточного поля."
```
