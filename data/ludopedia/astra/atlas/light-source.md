---
id: light-source
written: template
kind: new
name_ua: "Смолоскип вигорає, темрява"
zone: interface/render
games: 10
coin: tin
coin_seen: {"wood": 1, "tin": 3}
---
# Смолоскип вигорає, темрява

## Суть
Смолоскип вигорає, темрява. Один описаний варіант — «Факел світить лише в руці й догорає». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини видно з позиції спостерігача | Факел світить лише в руці й догорає · лампа як джерело зони · Смолоскип (світло) — яскраво — менше стресу, частіше заскочиш ворога; темно — більше луту й критів | `roguelike/dungeon-master` · `push-slide/prince-of-darkness-jr` · `tower-lanes/darkest-dungeon` |

Для чернетки можна взяти вісь «які клітини видно з позиції спостерігача».

## Приклади
1. **Dungeon Master** (`roguelike/dungeon-master`) — Факел світить лише в руці й догорає. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Master_(video_game)>)
2. **Prince of Darkness Jr.** (`push-slide/prince-of-darkness-jr`) — Лампа як джерело зони. [Джерело](<https://store.steampowered.com/app/3716870/>)
3. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Смолоскип (світло) — яскраво — менше стресу, частіше заскочиш ворога; темно — більше луту й критів. [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
4. **The Night Cage** (`board-digital/the-night-cage`) — Темрява розʼєднала вʼязнів назавжди. [Джерело](<https://en.wikipedia.org/wiki/The_Night_Cage>)
5. **Dungeons of Daggorath** · **Для першого прототипу** (`roguelike/dungeons-of-daggorath`) — Факел з таймером, тип світла відкриває різне. [Джерело](<https://en.wikipedia.org/wiki/Dungeons_of_Daggorath>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 3. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які клітини видно з позиції спостерігача».

## Сусіди
`gui-render` — Партія йде у вікні (pygame, tkinter, arcade): кожен тип клітини — свій спрайт чи фігура.

## Непевне
—

## Чернетка картки
```yaml
- light-source: "🌳 Смолоскип вигорає, темрява ✍️ — Факел з таймером, тип світла відкриває різне."
```
