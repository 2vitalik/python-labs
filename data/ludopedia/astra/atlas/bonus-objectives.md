---
id: bonus-objectives
written: template
kind: new
name_ua: "Бонус-цілі рівня"
zone: game-logic/win
games: 8
coin: tin
coin_seen: {"tin": 3}
---
# Бонус-цілі рівня

## Суть
Бонус-цілі рівня. Один описаний варіант — «Додаткові цілі рівня з нагородою». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який підсумок дає перемогу або наступну мету | Додаткові цілі рівня · Бонус-цілі рівня · є пропозиція | `tactics/tactical-breach-wizards` · `push-slide/hitman-go` · `maze-arcade/pix-the-cat` |

Для чернетки можна взяти вісь «який підсумок дає перемогу або наступну мету».

## Приклади
1. **Tactical Breach Wizards** (`tactics/tactical-breach-wizards`) — Додаткові цілі рівня (ворог у вікно, усе за 2 ходи) → косметичні нагороди. [Джерело](<https://en.wikipedia.org/wiki/Tactical_Breach_Wizards>)
2. **Hitman GO (+ Lara Croft GO)** (`push-slide/hitman-go`) — Бонус-цілі рівня. [Джерело](<https://en.wikipedia.org/wiki/Hitman_Go>)
3. **Pix the Cat** (`maze-arcade/pix-the-cat`) — Є пропозиція. [Джерело](<https://store.steampowered.com/app/330180/>)
4. **Fights in Tight Spaces** (`tactics/fights-in-tight-spaces`) — Додаткові цілі рівня з нагородою. [Джерело](<https://steamah.com/fights-in-tight-spaces-tips-tricks-core-mechanics/>)
5. **Zero Orders Tactics** · **Для першого прототипу** (`tactics/zero-orders-tactics`) — Роглайт-забіг: колода юнітів і заклять росте за забіг (meta-progression: рівні героя дають стартові бонуси й навички назавжди; квести відкривають героїв, юнітів, заклять). [Джерело](<https://store.steampowered.com/app/1877650/Zero_Orders_Tactics/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`typed-targets` — Цілі свого типу для кожного виду.

## Непевне
—

## Чернетка картки
```yaml
- bonus-objectives: "🌳 Бонус-цілі рівня ✍️ — Бонус-цілі рівня."
```
