---
id: class-promotion
written: template
kind: new
name_ua: "Підвищення класу предметом"
zone: entities/state
games: 5
coin: tin
coin_seen: {"wood": 1, "tin": 2}
---
# Підвищення класу предметом

## Суть
Підвищення класу предметом. Один описаний варіант — «Промоція класу з ресетом рівня». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості дає розвиток персонажа | Промоція класу з ресетом рівня · Підвищення класу за рівнем · промоція з вибором гілки | `tactics/shining-force` · `tactics/vandal-hearts` · `tactics/langrisser` |

Для чернетки можна взяти вісь «які властивості дає розвиток персонажа».

## Приклади
1. **Shining Force** (`tactics/shining-force`) — Промоція класу з ресетом рівня і зниженням статів. [Джерело](<https://en.wikipedia.org/wiki/Shining_Force>)
2. **Vandal Hearts** (`tactics/vandal-hearts`) — Прогресія юнітів (рівні, підвищення класів), магазини, save-slots. [Джерело](<https://en.wikipedia.org/wiki/Vandal_Hearts>)
3. **Langrisser** (`tactics/langrisser`) — Class-change — дерево промоції класів. [Джерело](<https://en.wikipedia.org/wiki/Langrisser>)
4. **Fire Emblem (GBA, The Blazing Blade як база)** (`tactics/fire-emblem`) — Трикутник зброї як матриця переваг (таблиця 3×3), разом з ефективністю зброї проти класу. [Джерело](<https://en.wikipedia.org/wiki/Fire_Emblem:_The_Blazing_Blade>)
5. **Rondo of Swords** · **Для першого прототипу** (`tactics/rondo-of-swords`) — Trials → промоція класу на 15-му і 30-му рівнях (Proofs + печатка); рівень не скидається. [Джерело](<https://en.wikipedia.org/wiki/Rondo_of_Swords>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які властивості дає розвиток персонажа».

## Сусіди
`xp-level-up` — Підвищення рівня за накопичений досвід.

## Непевне
—

## Чернетка картки
```yaml
- class-promotion: "🌳 Підвищення класу предметом ✍️ — Підвищення класу предметом."
```
