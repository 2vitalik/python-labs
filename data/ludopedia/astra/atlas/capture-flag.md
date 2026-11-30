---
id: capture-flag
written: template
kind: new
name_ua: "Захопити прапор"
zone: game-logic/win
games: 7
coin: wood
coin_seen: {"wood": 1, "bronze": 1}
---
# Захопити прапор

## Суть
Захопити прапор. Один описаний варіант — «Привези ворожий прапор». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які фігури та куди треба доставити | Захопити прапор · Привези ворожий прапор · Прапор (Capture the Flag) — видно лише зі скану ≤8 клітин; падає, якщо носія знищено | `hidden-deduction/stratego` · `maze-arcade/armagetron-advanced` · `tactics/robosport` |

Для чернетки можна взяти вісь «які фігури та куди треба доставити».

## Приклади
1. **Stratego (Стратего)** (`hidden-deduction/stratego`) — Перемога: захопити прапор або лишити суперника без ходів. [Джерело](<https://en.wikipedia.org/wiki/Stratego>)
2. **Armagetron Advanced** (`maze-arcade/armagetron-advanced`) — Прапор — привезти ворожий у свою зону (CTF). [Джерело](<https://en.wikipedia.org/wiki/Armagetron_Advanced>)
3. **RoboSport** (`tactics/robosport`) — Прапор (Capture the Flag) — видно лише зі скану ≤8 клітин; падає, якщо носія знищено. [Джерело](<https://en.wikipedia.org/wiki/RoboSport>)
4. **Liero** (`dig-gravity/liero`) — Прапор падає, роль колектора — супернику. [Джерело](<https://www.liero.be/THE_OFFICIAL_LIERO_FAQ.txt>)
5. **Luzhanqi (Лучжаньці, китайські армійські шахи)** · **Для першого прототипу** (`hidden-deduction/luzhanqi`) — Перемога: захопити прапор. [Джерело](<https://en.wikipedia.org/wiki/Luzhanqi>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які фігури та куди треба доставити».

## Сусіди
`king-capture-win` — Перемога взяттям короля (без шаху).

## Непевне
—

## Чернетка картки
```yaml
- capture-flag: "☘️ Захопити прапор ✍️ — Захопити прапор."
```
