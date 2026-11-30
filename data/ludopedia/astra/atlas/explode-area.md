---
id: explode-area
written: template
kind: catalog
name_ua: "Вибух площею"
zone: entities/combat
games: 150
coin: bronze
coin_seen: {"tin": 1}
---
# Вибух площею

## Суть
Сімʼя з blast-wave (хрест): тут — квадрат 3×3 / радіус; слот — форма; продукт вибуху — окремий слот.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | Вигризти форму рельєфу в напрямку (басер, шахтар, копач; вибух — explode) · вибух порталів (ромб радіуса 3) · вибух хрестом, ударна хвиля | `dig-gravity/lemmings` · `thinky/give-up-the-ghost` · `board-digital/flash-point-fire-rescue` |

У картці вже є `shape` (Форма), `into` (Що лишається). Серед тегів є кандидати у слоти: «Вибух за патерном шахової фігури» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Вигризти форму рельєфу в напрямку (басер, шахтар, копач; вибух — explode). [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Give Up the Ghost: a puzzle checklist** (`thinky/give-up-the-ghost`) — Вибух від заштовхування порталу в його пару (ромб радіуса 3). [Джерело](<https://gate.itch.io/ghost>)
3. **Flash Point: Fire Rescue** (`board-digital/flash-point-fire-rescue`) — Вибух хрестом + ударна хвиля, що летить крізь клітини вогню й зупиняється на першій «не-вогняній» / стіні / дверях. [Джерело](<https://store.steampowered.com/app/654220/Flash_Point_Fire_Rescue/>)
4. **Minesweeper Sonar** (`hidden-deduction/minesweeper-sonar`) — Radius Blast — вибух, що відкриває всі небомбові непозначені клітини в радіусі зі 100 %. [Джерело](<https://store.steampowered.com/app/3133120/Minesweeper_Sonar/>)
5. **The Snake That Eats Puzzle Game Mechanics (Thinky Collective)** · **Для першого прототипу** (`thinky/the-snake-that-eats-puzzle-game-mechanics`) — Оболонка-збірка: список пазлів, автори, прогрес у localStorage. [Джерело](<https://thinkycollective.itch.io/the-snake>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`explode-3x3` — Вибух 3×3 з результатом.

## Непевне
Каталог позначає цю картку як архівну.
