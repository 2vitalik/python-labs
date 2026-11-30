---
id: orientation-state
written: template
kind: catalog
name_ua: "Орієнтація як стан"
zone: entities/state
games: 89
coin: silver
coin_seen: {"tin": 1, "bronze": 1}
---
# Орієнтація як стан

## Суть
Сутність перекочується, і з кожним кроком міняється, яким боком вона лежить: кубик з різними гранями, брусок у Bloxorz (стоїть чи лежить), сосиска в Sausage Roll; від боку залежить правило — чи пройде, що підсмажено, чи зараховано. Рух бруска на кілька клітин входить сюди, «Розмір понад клітину» за нього не заявляється; куди дивиться танк — «Іконка за напрямом руху».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як фігура може змінити орієнтацію | Обʼєкт перекочується, боки різні (Sausage Roll) · лежить/стоїть · відкритий бік — сторони коробки різні | `thinky/stephens-sausage-roll` · `thinky/a-monsters-expedition` · `push-slide/boxup` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як фігура може змінити орієнтацію». Серед тегів є кандидати у слоти: «Перекочування бруска» (10), «Котити або перекидати» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Stephen's Sausage Roll** (`thinky/stephens-sausage-roll`) — Обʼєкт 1×2 з 4 гранями й станом кожної, перекочування vs ковзання (orientation-state + multi-cell-size одночасно). [Джерело](<https://en.wikipedia.org/wiki/Stephen%27s_Sausage_Roll>)
2. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Лежить/стоїть. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
3. **BoxUp (Clickmazes BoxUp)** (`push-slide/boxup`) — Відкритий бік — сторони коробки різні. [Джерело](<https://clickmazes.itch.io/original-boxup>)
4. **Star Fleet Battles** (`tactics/star-fleet-battles`) — Напрям корабля визначає щит і дуги. [Джерело](<https://en.wikipedia.org/wiki/Star_Fleet_Battles>)
5. **Riko** · **Для першого прототипу** (`push-slide/riko`) — Ріко — крок уздовж гармати вперед / назад; поворот на 90°; постріл. [Джерело](<https://spyr.itch.io/riko>)

## Ціна
Каталог — 🥈. У файлах ігор — 🌳 1 · 🥉 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`facing-icon` — Сутність виглядає по-різному залежно від того, куди дивиться: танк, повернутий ліворуч, і танк, повернутий угору, — різні спрайти чи символи (Battle City).

## Непевне
—
