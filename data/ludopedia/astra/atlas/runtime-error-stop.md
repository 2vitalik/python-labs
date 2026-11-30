---
id: runtime-error-stop
written: template
kind: new
name_ua: "Помилка виконання зупиняє програму"
zone: game-logic/lose
games: 11
coin: tin
coin_seen: {"wood": 1, "tin": 4}
---
# Помилка виконання зупиняє програму

## Суть
Помилка виконання зупиняє програму. Один описаний варіант — «Зупинка програми з поясненням помилки». Перевір умову поразки відразу після дії, що може її спричинити. Окремий приклад має показати останній стан, у якому ще можна грати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан завершує участь у грі | Помилка виконання зупиняє програму · Зупинка програми з поясненням помилки · Помилка зупиняє програму й показує рядок | `program-robots/karel` · `program-robots/human-resource-machine` · `program-robots/kingdom-py` |

Для чернетки можна взяти вісь «який стан завершує участь у грі».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Помилка виконання зупиняє програму. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Human Resource Machine** (`program-robots/human-resource-machine`) — Зупинка програми з поясненням помилки. [Джерело](<https://store.steampowered.com/app/375820/Human_Resource_Machine/>)
3. **Kingdom.py** (`program-robots/kingdom-py`) — Помилка зупиняє програму й показує рядок. [Джерело](<https://store.steampowered.com/app/5430920/Kingdompy/>)
4. **Untrusted — or the Continuing Adventures of Dr. Eval** (`program-robots/untrusted`) — Виняток → рівень не стартує. [Джерело](<https://untrustedgame.com/>)
5. **TIS-100** · **Для першого прототипу** (`program-robots/tis-100`) — Кнопки внизу: STOP, STEP (один цикл), RUN, FAST; ! на початку рядка — точка зупинки. [Джерело](<https://en.wikipedia.org/wiki/TIS-100>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 4. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «який стан завершує участь у грі».

## Сусіди
`mistake-counter` — Помилка рахується, а не вбиває.

## Непевне
—

## Чернетка картки
```yaml
- runtime-error-stop: "🌳 Помилка виконання зупиняє програму ✍️ — Помилка виконання зупиняє програму."
```
