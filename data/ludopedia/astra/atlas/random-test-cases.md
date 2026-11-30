---
id: random-test-cases
written: template
kind: new
name_ua: "Перевірка розвʼязку на N випадкових варіантах"
zone: levels/solvability
games: 7
coin: bronze
coin_seen: {"tin": 1, "bronze": 3}
---
# Перевірка розвʼязку на N випадкових варіантах

## Суть
Перевірка розвʼязку на N випадкових варіантах. Один описаний варіант — «спільна з 7 Billion Humans». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан перевіряють і як отримують очікуваний результат | Перевірка розвʼязку на N випадкових варіантах · спільна з 7 Billion Humans · Random-test-cases: 100 сценаріїв на розвʼязок | `program-robots/7-billion-humans` · `program-robots/manufactoria` · `program-robots/exapunks` |

Для чернетки можна взяти вісь «який стан перевіряють і як отримують очікуваний результат».

## Приклади
1. **7 Billion Humans** (`program-robots/7-billion-humans`) — Перевірка розвʼязку на 25 випадкових наборах. [Джерело](<https://en.wikipedia.org/wiki/7_Billion_Humans>)
2. **Manufactoria** (`program-robots/manufactoria`) — Random-test-cases: набір тестових стрічок, у тому числі згенерованих; рішення не можна «підігнати» під один приклад. [Джерело](<https://www.jayisgames.com/review/manufactoria.php>)
3. **EXAPUNKS** (`program-robots/exapunks`) — Random-test-cases: 100 сценаріїв на розвʼязок. [Джерело](<https://en.wikipedia.org/wiki/Exapunks>)
4. **Human Resource Machine** (`program-robots/human-resource-machine`) — Random-test-cases — перевірка на рандомізованих входах. [Джерело](<https://store.steampowered.com/app/375820/Human_Resource_Machine/>)
5. **TIS-100** · **Для першого прототипу** (`program-robots/tis-100`) — Після розвʼязку — оптимізація за трьома метриками й гістограми. [Джерело](<https://en.wikipedia.org/wiki/TIS-100>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🌳 1 · 🥉 3. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «який стан перевіряють і як отримують очікуваний результат».

## Сусіди
`hint-sequence` — Підказка — наступний крок розвʼязку.

## Непевне
—

## Чернетка картки
```yaml
- random-test-cases: "🥉 Перевірка розвʼязку на N випадкових варіантах ✍️ — Перевірка розвʼязку на N випадкових варіантах."
```
