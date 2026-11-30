---
id: zone-of-control
written: template
kind: new
name_ua: "Рух зупиняється біля ворога"
zone: entities/legality
games: 10
coin: tin
coin_seen: {"wood": 1, "tin": 3}
---
# Рух зупиняється біля ворога

## Суть
Рух зупиняється біля ворога. Один описаний варіант — «тут варіант Civ V зі штрафом «усі MP». Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку дію забороняє стан фігури | тут варіант Civ V зі штрафом «усі MP» · Зона контролю: зупинка руху поруч з ворогом · Provoke: сусіди не рухаються | `tactics/civilization` · `tactics/nectaris` · `tactics/duelyst` |

Для чернетки можна взяти вісь «яку дію забороняє стан фігури».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Тут варіант Civ V зі штрафом «усі MP». [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **Nectaris (Military Madness)** (`tactics/nectaris`) — Зона контролю: зупинка руху поруч з ворогом. [Джерело](<https://en.wikipedia.org/wiki/Nectaris>)
3. **Duelyst** (`tactics/duelyst`) — Юніти рухаються й атакують сусідів, ціль бʼє у відповідь (контратака); ключові слова (Provoke, Zeal, Flying, Ranged, Backstab…) змінюють правила руху й атаки. [Джерело](<https://en.wikipedia.org/wiki/Duelyst>)
4. **HeroClix** (`tactics/heroclix`) — Рух зупиняється біля ворога. [Джерело](<https://en.wikipedia.org/wiki/HeroClix>)
5. **Rondo of Swords** · **Для першого прототипу** (`tactics/rondo-of-swords`) — Юніт із ZOC — крізь нього не пройти: рух зупиняється. [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 3. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яку дію забороняє стан фігури».

## Сусіди
`grid-line-field` — Поле-граф ліній: рух по ребрах, захоплення граней.

## Непевне
—

## Чернетка картки
```yaml
- zone-of-control: "🌳 Рух зупиняється біля ворога ✍️ — Рух зупиняється біля ворога."
```
