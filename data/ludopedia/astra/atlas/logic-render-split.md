---
id: logic-render-split
written: template
kind: catalog
name_ua: "Двіжок окремо від виводу"
zone: code/architecture
games: 34
coin: tin
coin_seen: {"silver": 1, "gold": 1}
---
# Двіжок окремо від виводу

## Суть
Обовʼязкове в лабі 3. Клас гри нічого не друкує й не читає клавіш: print, input, pygame — лише в модулі виводу, а двіжок віддає стан і приймає команди. Показати: модуль двіжка без print та input і де вивід бере з нього стан; два виводи на одному двіжку — «Два фронтенди».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан і яку дію передають через інтерфейс | WASM-симуляція / WebGL-рендер · але на сотні жанрів) · інверсія ролей | `dig-gravity/sandspiel` · `pencil-logic/puzz-link` · `tower-lanes/pvz-puzzle-modes` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан і яку дію передають через інтерфейс».

## Приклади
1. **Sandspiel** (`dig-gravity/sandspiel`) — Два шари: частинки (Rust/WASM) і поле вітру/тиску (WebGL, float-сітки: тиск, адвекція, дифузія); дані ходять між ними щокадру. [Джерело](<https://maxbittker.com/making-sandspiel>)
2. **puzz.link (pzprjs / pzprv3)** (`pencil-logic/puzz-link`) — Жанр = модуль із 5 частин (ввід, дошка, рендер, кодування, перевірка) поверх спільного ядра (та сама архітектура, що logic-render-split, але на сотні жанрів). [Джерело](<https://puzz.link/list.html>)
3. **Plants vs. Zombies: Vasebreaker і I, Zombie (режим Puzzle)** (`tower-lanes/pvz-puzzle-modes`) — I, Zombie — інверсія ролей на тому самому двіжку: зомбі стають юнітами гравця, рослини — ворогами без економіки (перевірка logic-render-split і даних-сторін). [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
4. **Sliding-tile permutation puzzles (пʼятнашки й родичі)** (`push-slide/sliding-tile-permutation`) — Мід-енд Tatham. [Джерело](<https://en.wikipedia.org/wiki/15_puzzle>)
5. **Brian's Brain і Seeds** · **Для першого прототипу** (`build-sim/brians-brain-seeds`) — Узагальнений двіжок Generations (N станів, рядок правила). [Джерело](<https://en.wikipedia.org/wiki/Brian%27s_Brain>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥈 1 · 🥇 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`game-loop` — Ігровий цикл розкладено на три кроки — прочитати ввід, оновити стан, намалювати, — кожен своєю функцією чи методом (handle_input, update, render), і вороги з таймерами оновлюються в тому ж update, і в покроковій грі теж.

## Непевне
—
