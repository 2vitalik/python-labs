---
id: stamina-energy
written: template
kind: new
name_ua: "Енергія на вхід, відновлюється в реальному часі"
zone: game-logic/economy
games: 11
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Енергія на вхід, відновлюється в реальному часі

## Суть
Енергія на вхід, відновлюється в реальному часі. Один описаний варіант — «Puzzle & Dragons — енергія з часом». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який ресурс витрачається й відновлюється | Енергія на вхід, відновлюється в реальному часі · Puzzle & Dragons — енергія з часом · є пропозиція | `falling-match/puzzle-and-dragons` · `dig-gravity/diggys-adventure` · `maze-arcade/the-last-guy` |

Для чернетки можна взяти вісь «який ресурс витрачається й відновлюється».

## Приклади
1. **Puzzle & Dragons (PAD, Пазли і Дракони)** (`falling-match/puzzle-and-dragons`) — Енергія stamina, що відновлюється в реальному часі; round-currency (coins, pal points, monster points) + преміум magic stones. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_%26_Dragons>)
2. **Diggy's Adventure** (`dig-gravity/diggys-adventure`) — Puzzle & Dragons — енергія з часом. [Джерело](<https://www.touchtapplay.com/diggys-adventure-cheats-tips-strategy-guide/>)
3. **The Last Guy** (`maze-arcade/the-last-guy`) — Є пропозиція. [Джерело](<https://en.wikipedia.org/wiki/The_Last_Guy>)
4. **Necrosweeper** (`hidden-deduction/necrosweeper`) — Stamina відновлюється повністю. [Джерело](<https://studio-ahn.itch.io/necrosweeper>)
5. **Pocket Mine** · **Для першого прототипу** (`dig-gravity/pocket-mine`) — Максимум енергії з 8 до 10 через апгрейд. [Джерело](<https://www.148apps.com/reviews/pocket-review/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «який ресурс витрачається й відновлюється».

## Сусіди
`pre-level-boosters` — Бустери перед рівнем.

## Непевне
—

## Чернетка картки
```yaml
- stamina-energy: "☘️ Енергія на вхід, відновлюється в реальному часі ✍️ — Енергія на вхід, відновлюється в реальному часі."
```
