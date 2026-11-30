---
id: fast-travel
written: template
kind: new
name_ua: "Точки швидкого переміщення"
zone: levels/progression
games: 10
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Точки швидкого переміщення

## Суть
Точки швидкого переміщення. Один описаний варіант — «Швидка подорож між точками». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкриває або блокує доступ до частини світу | Точки швидкого переміщення · Швидка подорож між точками · Миттєве переміщення між відвіданими вузлами мапи світу | `thinky/a-monsters-expedition` · `grid-platformer/toki-tori-2` · `push-slide/kikos-apple-adventure` |

Для чернетки можна взяти вісь «що відкриває або блокує доступ до частини світу».

## Приклади
1. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Reset острова/кімнати замість рівня; +feature:fast-travel — переміщення між відкритими точками. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
2. **Toki Tori 2 / Toki Tori 2+** (`grid-platformer/toki-tori-2`) — Точка швидкої подорожі — ціль пісні fast travel. [Джерело](<https://en.wikipedia.org/wiki/Toki_Tori_2>)
3. **Kiko's Apple Adventure** (`push-slide/kikos-apple-adventure`) — Миттєве переміщення між відвіданими вузлами мапи світу. [Джерело](<https://store.steampowered.com/app/2916300/Kikos_Apple_Adventure/>)
4. **Deep Rune** (`roguelike/deep-rune`) — Телепорт між відкритими точками світу. [Джерело](<https://store.steampowered.com/app/1631780/Deep_Rune/>)
5. **Wilderplace** · **Для першого прототипу** (`thinky/wilderplace`) — Монумент на краю Dreamer's Grounds відкриває швидке переміщення. [Джерело](<https://store.steampowered.com/app/1769640/Wilderplace/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що відкриває або блокує доступ до частини світу».

## Сусіди
`overworld-travel` — Карта світу як окремий масштаб, вхід у локації.

## Непевне
—

## Чернетка картки
```yaml
- fast-travel: "☘️ Точки швидкого переміщення ✍️ — Точки швидкого переміщення."
```
