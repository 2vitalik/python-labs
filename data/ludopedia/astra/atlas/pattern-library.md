---
id: pattern-library
written: template
kind: new
name_ua: "Бібліотека патернів"
zone: levels/bank
games: 11
coin: tin
coin_seen: {"tin": 1}
---
# Бібліотека патернів

## Суть
Бібліотека патернів. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як обирається та коли змінюється завдання | Бібліотека патернів · Генератор: патерн блоків × поворот + розкладка трьох фігур без накладань і з фіксованими місцями… · Бібліотека форм із параметрами правила (на відміну від pattern-library Life, де правило одне) | `build-sim/game-of-life` · `hidden-deduction/faux-hollows` · `build-sim/lenia` |

Для чернетки можна взяти вісь «як обирається та коли змінюється завдання».

## Приклади
1. **Conway's Game of Life (Гра «Життя»)** (`build-sim/game-of-life`) — Pattern-library (custom-window): список/дерево патернів за категоріями (still lifes, oscillators, spaceships, guns, methuselahs), опис і автор. [Джерело](<https://copy.sh/life/>)
2. **Faux Hollows (Final Fantasy XIV)** (`hidden-deduction/faux-hollows`) — Генератор: патерн блоків × поворот + розкладка трьох фігур без накладань і з фіксованими місцями лиса. [Джерело](<https://ffxiv.consolegameswiki.com/wiki/Faux_Hollows>)
3. **Lenia** (`build-sim/lenia`) — Бібліотека форм із параметрами правила (на відміну від pattern-library Life, де правило одне). [Джерело](<https://en.wikipedia.org/wiki/Lenia>)
4. **3D Life (тривимірне «Життя» Картера Бейза)** (`build-sim/3d-life`) — Бібліотека патернів (puzzle-bank-подібно); VR — 20 млн+ клітин. [Джерело](<https://store.steampowered.com/app/1089890/3D_Life/>)
5. **Cyclic cellular automaton (циклічний клітинний автомат Гріффіта)** · **Для першого прототипу** (`build-sim/cyclic-cellular-automaton`) — Custom-window бібліотеки структур (SPO, багатонитковий центр) для вставки. [Джерело](<https://en.wikipedia.org/wiki/Cyclic_cellular_automaton>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`level-rating` — Кожен рівень банку має позначку складності («легкий / середній / важкий» чи 1–5), і список рівнів сортується й фільтрується за нею.

## Непевне
—

## Чернетка картки
```yaml
- pattern-library: "🌳 Бібліотека патернів ✍️ — Бібліотека патернів."
```
