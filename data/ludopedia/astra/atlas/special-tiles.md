---
id: special-tiles
written: template
kind: new
name_ua: "Спецплитки з форми збігу"
zone: entities/interact
games: 9
coin: tin
coin_seen: {"tin": 2, "silver": 1}
---
# Спецплитки з форми збігу

## Суть
Спецплитки з форми збігу. Один описаний варіант — «Плитки поля з ефектом у бою». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки клітин очищає одна дія | Спецплитки з форми збігу · Плитки поля з ефектом у бою · wildcard, +5-череп | `falling-match/bejeweled` · `tower-lanes/merge-tactics` · `falling-match/puzzle-quest` |

Для чернетки можна взяти вісь «скільки клітин очищає одна дія».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Спецплитки з форми збігу. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Merge Tactics (Clash Royale)** (`tower-lanes/merge-tactics`) — Плитки поля з ефектом у бою. [Джерело](<https://supercell.com/en/games/clashroyale/blog/release-notes/merge-tactics-season-11-november-changes/>)
3. **Puzzle Quest: Challenge of the Warlords** (`falling-match/puzzle-quest`) — Wildcard, +5-череп. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>)
4. **Homescapes / Gardenscapes / Royal Match (мета-шар ремонту)** (`falling-match/match3-meta-renovation`) — Спецплитка, що активується дотиком без збігу (витрачає хід). [Джерело](<https://en.wikipedia.org/wiki/Royal_Match>)
5. **Gems of War (і Marvel Puzzle Quest)** · **Для першого прототипу** (`falling-match/gems-of-war`) — Мана від збігу йде першому за порядком бійцю, якому потрібен цей колір; черепи б'ють ворожого бійця на першій позиції силою атаки твого першого бійця. [Джерело](<https://en.wikipedia.org/wiki/Gems_of_War>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «скільки клітин очищає одна дія».

## Сусіди
`special-combos` — Комбінації двох спецплиток.

## Непевне
—

## Чернетка картки
```yaml
- special-tiles: "🌳 Спецплитки з форми збігу ✍️ — Спецплитки з форми збігу."
```
