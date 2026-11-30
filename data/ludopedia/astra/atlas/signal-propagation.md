---
id: signal-propagation
written: template
kind: new
name_ua: "Сигнал іде провідною мережею"
zone: entities/interact
games: 15
coin: bronze
coin_seen: {"bronze": 1, "silver": 1}
---
# Сигнал іде провідною мережею

## Суть
Сигнал іде провідною мережею. Один описаний варіант — «провід від кнопки до дверей». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як зв’язано джерело й приймач | провід від кнопки до дверей · Сигнал іде провідною мережею · Позаду ядром іде сигнал s | `push-slide/vertebrae` · `program-robots/kohctpyktop` · `build-sim/langtons-loops` |

Для чернетки можна взяти вісь «як зв’язано джерело й приймач».

## Приклади
1. **Vertebrae** (`push-slide/vertebrae`) — Провід — передає сигнал від кнопки до суміжних дверей. [Джерело](<https://draxes.itch.io/vertebrae>)
2. **KOHCTPYKTOP: Engineer of the People** (`program-robots/kohctpyktop`) — Сигнал іде провідною мережею. [Джерело](<https://www.zachtronics.com/kohctpyktop-engineer-of-the-people/>)
3. **Langton's loops (петлі Ленгтона) і Byl's loop** (`build-sim/langtons-loops`) — Позаду ядром іде сигнал s. [Джерело](<https://en.wikipedia.org/wiki/Langton%27s_loops>)
4. **Transmission: Information Age** (`connect-rotate/transmission-information-age`) — На екрані — вузли: кола можуть передавати, квадрати лише приймають; гравець проводить звʼязки між ними, і «кубики» інформації течуть мережею. [Джерело](<https://loju.co.uk/transmission.html>)
5. **Von Neumann cellular automaton (автомат фон Неймана, 29 станів) і Codd's CA** · **Для першого прототипу** (`build-sim/von-neumann-ca`) — Codd: генератор поїздів сигналів (extend, retract…) з вставкою пауз. [Джерело](<https://en.wikipedia.org/wiki/Von_Neumann_cellular_automaton>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як зв’язано джерело й приймач».

## Сусіди
`electric-signal` — Сигнал провідниками з затримкою.

## Непевне
—

## Чернетка картки
```yaml
- signal-propagation: "🥉 Сигнал іде провідною мережею ✍️ — Сигнал іде провідною мережею."
```
