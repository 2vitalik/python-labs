---
id: multi-state-cell
written: template
kind: new
name_ua: "Клітина з циклом станів (голова → хвіст → провідник)"
zone: entities/roles
games: 8
coin: tin
coin_seen: {"tin": 1}
---
# Клітина з циклом станів (голова → хвіст → провідник)

## Суть
Клітина з циклом станів (голова → хвіст → провідник). Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | Клітина з циклом станів (голова → хвіст → провідник) · Варіанти правил одним параметром: шаблон, тор, Lit-only, 3 стани · Узагальнений двіжок Generations (N станів, рядок правила) | `build-sim/wireworld` · `connect-rotate/lights-out` · `build-sim/brians-brain-seeds` |

Для чернетки можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Wireworld** (`build-sim/wireworld`) — 4 стани: 0 — порожньо (чорний), 1 — голова (синій), 2 — хвіст (червоний), 3 — провідник (жовтий). [Джерело](<https://en.wikipedia.org/wiki/Wireworld>)
2. **Lights Out** (`connect-rotate/lights-out`) — Варіанти правил одним параметром: шаблон, тор, Lit-only, 3 стани. [Джерело](<https://en.wikipedia.org/wiki/Lights_Out_(game)>)
3. **Brian's Brain і Seeds** (`build-sim/brians-brain-seeds`) — Узагальнений двіжок Generations (N станів, рядок правила). [Джерело](<https://en.wikipedia.org/wiki/Brian%27s_Brain>)
4. **Greenberg–Hastings cellular automaton (модель Ґрінберга — Гастінгса)** (`build-sim/greenberg-hastings`) — Класична GH на 3 стани з тором і спіраллю з півпрямої (той самий двіжок, що Life, інше правило). [Джерело](<https://en.wikipedia.org/wiki/Greenberg%E2%80%93Hastings_cellular_automaton>)
5. **Cyclic cellular automaton (циклічний клітинний автомат Гріффіта)** · **Для першого прототипу** (`build-sim/cyclic-cellular-automaton`) — Легенда кольорів-станів по колу з порядком переходів (CCA, GH, камінь-ножиці-папір). [Джерело](<https://en.wikipedia.org/wiki/Cyclic_cellular_automaton>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`goal-state-check` — Кінцевий стан проти цілі.

## Непевне
—

## Чернетка картки
```yaml
- multi-state-cell: "🌳 Клітина з циклом станів (голова → хвіст → провідник) ✍️ — Клітина з циклом станів (голова → хвіст → провідник)."
```
