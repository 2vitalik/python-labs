---
id: collision-fail
written: template
kind: new
name_ua: "Зіткнення зупиняє симуляцію"
zone: game-logic/lose
games: 10
coin: tin
coin_seen: {"wood": 1, "tin": 3}
---
# Зіткнення зупиняє симуляцію

## Суть
Зіткнення зупиняє симуляцію. Один описаний варіант — «Зіткнення/сходження зупиняє симуляцію». Перевір умову поразки відразу після дії, що може її спричинити. Окремий приклад має показати останній стан, у якому ще можна грати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якої умови контакт завдає шкоди | Зіткнення зупиняє симуляцію · Зіткнення/сходження зупиняє симуляцію · Повний детермінізм | `program-robots/opus-magnum` · `connect-rotate/railbound` · `program-robots/kaizen-a-factory-story` |

Для чернетки можна взяти вісь «за якої умови контакт завдає шкоди».

## Приклади
1. **Opus Magnum** (`program-robots/opus-magnum`) — Поразка: нема — зіткнення лише зупиняє симуляцію. [Джерело](<https://en.wikipedia.org/wiki/Opus_Magnum_(video_game)>)
2. **Railbound** (`connect-rotate/railbound`) — Зіткнення/сходження зупиняє симуляцію. [Джерело](<https://en.wikipedia.org/wiki/Railbound>)
3. **Great Permutator** (`program-robots/great-permutator`) — Зіткнення зупиняє симуляцію. [Джерело](<https://store.steampowered.com/app/319270/Great_Permutator/>)
4. **Kaizen: A Factory Story** (`program-robots/kaizen-a-factory-story`) — Повний детермінізм; помилка (зіткнення, недопустима дія) зупиняє лінію, а таймлайн підсвічує невалідний крок червоним. [Джерело](<https://en.wikipedia.org/wiki/Kaizen:_A_Factory_Story>)
5. **RUSH (Two Tribes)** · **Для першого прототипу** (`program-robots/rush-two-tribes`) — Поразка: зіткнення кубів або падіння за край — запуск зупиняється. [Джерело](<https://store.steampowered.com/app/38720/RUSH/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 3. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «за якої умови контакт завдає шкоди».

## Сусіди
`runtime-error-stop` — Помилка виконання зупиняє програму.

## Непевне
—

## Чернетка картки
```yaml
- collision-fail: "🌳 Зіткнення зупиняє симуляцію ✍️ — Зіткнення зупиняє симуляцію."
```
