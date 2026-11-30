---
id: shrinking-arena
written: template
kind: new
name_ua: "Звуження арени"
zone: game-logic/waves
games: 8
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Звуження арени

## Суть
Звуження арени. Один описаний варіант — «Поле стискається від країв після N раундів». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає чергову хвилю або зміну темпу | Звуження арени · Поле стискається від країв після N раундів · тут від кроків, а не від таймера, і стіна штовхає | `maze-arcade/bomberman` · `tactics/inkulinati` · `push-slide/shrink-rooms` |

Для чернетки можна взяти вісь «що запускає чергову хвилю або зміну темпу».

## Приклади
1. **Bomberman** (`maze-arcade/bomberman`) — Battle mode зі звуженням арени спіраллю — розклад set_cell по спіралі + кілька гравців + CPU, що тікає з ліній вогню. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
2. **Inkulinati** (`tactics/inkulinati`) — Поле, що стискається вогнем від країв після N раундів. [Джерело](<https://news.xbox.com/en-us/2023/01/31/seven-tips-to-become-the-best-inkulinati-master/amp>)
3. **Shrink Rooms** (`push-slide/shrink-rooms`) — Тут від кроків, а не від таймера, і стіна штовхає. [Джерело](<https://store.steampowered.com/app/3409430/Shrink_Rooms/>)
4. **Babble Royale** (`word-number/babble-royale`) — Хто першим зіграє слово, що зʼєднує своє активне слово з активним словом суперника, той його вибиває; гаряча зона звужує поле й шкодить тим, чиє слово лишилося зовні. [Джерело](<https://store.steampowered.com/app/1759440/Babble_Royale/>)
5. **Bomberman — battle mode (Super Bomberman, Super Bomberman R / R Online / R 2)** · **Для першого прототипу** (`maze-arcade/bomberman-battle-mode`) — Сучасні частини розширюють формат: R Online/R 2 — battle royale на 64 гравці, що зливаються з 16 арен у одну, а R 2 — асиметрична облога замку (1 захисник проти 15 атакувальників із ключами). [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що запускає чергову хвилю або зміну темпу».

## Сусіди
`reinforcements` — Знищив ворога — з точки появи виходить наступний, доки не скінчиться запас (Battle City).

## Непевне
—

## Чернетка картки
```yaml
- shrinking-arena: "🌳 Звуження арени ✍️ — Звуження арени."
```
