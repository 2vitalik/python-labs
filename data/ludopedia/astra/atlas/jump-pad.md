---
id: jump-pad
written: template
kind: new
name_ua: "Плита, що підкидає"
zone: entities/move
games: 8
coin: wood
coin_seen: {"wood": 3, "tin": 2}
---
# Плита, що підкидає

## Суть
Плита, що підкидає. Один описаний варіант — «Батут: стрибок на N клітин, менше з ношею». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що задає довжину переміщення | Батут: стрибок на N клітин, менше з ношею · Стрибун через N клітин · Плита, що підкидає | `grid-platformer/mystic-balloon` · `connect-rotate/trackastrophe` · `dig-gravity/infiniminer` |

Для чернетки можна взяти вісь «що задає довжину переміщення».

## Приклади
1. **Mystic Balloon (みすてぃっく☆ばる〜ん)** (`grid-platformer/mystic-balloon`) — Батут: стрибок на N клітин, менше з ношею. [Джерело](<https://ja.wikipedia.org/wiki/%E3%81%BF%E3%81%99%E3%81%A6%E3%81%83%E3%81%A3%E3%81%8F%E2%98%86%E3%81%B0%E3%82%8B%E3%80%9C%E3%82%93>)
2. **Trackastrophe!** (`connect-rotate/trackastrophe`) — Стрибун (Jumper) — потяг з вагонами перестрибує N клітин (переважно урвищ). [Джерело](<https://store.steampowered.com/app/3419850/Trackastrophe/>)
3. **Infiniminer** (`dig-gravity/infiniminer`) — Плита, що підкидає. [Джерело](<https://en.wikipedia.org/wiki/Infiniminer>)
4. **Echochrome** (`thinky/echochrome`) — Трамплін (біла площадка) — підкидає манекена; приземлення — на шлях, що на екрані під ним (Perspective Jump). [Джерело](<https://en.wikipedia.org/wiki/Echochrome>)
5. **Stackrobats** · **Для першого прототипу** (`grid-platformer/stackrobats`) — Батути й канат як slide групи до упору з прохідними для польоту клітинами. [Джерело](<https://beepyeah.itch.io/stackrobats>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 3 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що задає довжину переміщення».

## Сусіди
`jump-fixed-height` — Стрибок на N клітин.

## Непевне
—

## Чернетка картки
```yaml
- jump-pad: "☘️ Плита, що підкидає ✍️ — Батут кидає до упору."
```
