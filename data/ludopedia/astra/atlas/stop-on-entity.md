---
id: stop-on-entity
written: template
kind: new
name_ua: "Ковзання зупиняється об іншу фігуру"
zone: entities/move
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Ковзання зупиняється об іншу фігуру

## Суть
Ковзання зупиняється об іншу фігуру. Один описаний варіант — «ковзання до першої фігури на лінії як окрема картка». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Де сутність змінює напрямок або зупиняється | інший брейні як упор · ковзання до першої фігури на лінії як окрема картка · родичі | `push-slide/the-brainies` · `push-slide/humbug` · `push-slide/ice-sliding-puzzles` |

Для чернетки можна взяти вісь «де сутність змінює напрямок або зупиняється».

## Приклади
1. **The Brainies (Tiny Skweeks)** (`push-slide/the-brainies`) — Брейні — отримавши напрям, іде до упору; сам є упором для інших. [Джерело](<https://en.wikipedia.org/wiki/The_Brainies>)
2. **Humbug** (`push-slide/humbug`) — Ковзання до першої фігури на лінії як окрема картка. [Джерело](<https://www.pocketgamer.com/humbug/review/>)
3. **Ice-sliding puzzles (Inertia і жанр «ковзай до упору»)** (`push-slide/ice-sliding-puzzles`) — Родичі. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/inertia.html>)
4. **Ricochet Robots (Rasende Roboter)** (`push-slide/ricochet-robots`) — Ковзання зупиняється об іншу фігуру. [Джерело](<https://en.wikipedia.org/wiki/Ricochet_Robots>)
5. **Klotski (Хуажунський шлях) + Lunar Lockout** · **Для першого прототипу** (`push-slide/klotski`) — Червоний корабель (Lunar Lockout) — ковзає по прямій до першого робота; зупиняється перед ним. [Джерело](<https://en.wikipedia.org/wiki/Klotski>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`split-on-landing` — Фігура розколюється, коли частина вперлась.

## Непевне
—

## Чернетка картки
```yaml
- stop-on-entity: "☘️ Ковзання зупиняється об іншу фігуру ✍️ — Ковзання зупиняється об іншу фігуру."
```
