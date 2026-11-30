---
id: trial-mode
written: template
kind: new
name_ua: "Шар припущень: увійти / прийняти / відкинути"
zone: game-logic/history
games: 11
coin: bronze
coin_seen: {"bronze": 1}
---
# Шар припущень: увійти / прийняти / відкинути

## Суть
Шар припущень: увійти / прийняти / відкинути. Збережи стан до дії та перевір, які значення повертаються після відновлення. До прикладу варто включити хід, що змінює кілька клітин.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| До якого стану можна повернутися | Шар припущень: увійти / прийняти / відкинути · кольорові групи · Undo ∞ / redo; +feature:trial-mode — шар припущень з прийняттям чи відкатом | `pencil-logic/puzz-link` · `pencil-logic/trilogik` · `pencil-logic/angle-loop` |

Для чернетки можна взяти вісь «до якого стану можна повернутися».

## Приклади
1. **puzz.link (pzprjs / pzprv3)** (`pencil-logic/puzz-link`) — Undo ∞ + redo; +feature:trial-mode — шар припущень з прийняттям/відкатом (з 0.4.0, 2016). [Джерело](<https://puzz.link/list.html>)
2. **Trilogik (Trilogic, Trilogy)** (`pencil-logic/trilogik`) — Кольорова позначка ходу — група ходів-гіпотези, приймається чи скидається разом (Janko). [Джерело](<https://www.janko.at/Raetsel/Trilogik/index.htm>)
3. **Angle Loop (鋭直鈍ループ)** (`pencil-logic/angle-loop`) — Undo ∞ / redo; +feature:trial-mode — шар припущень з прийняттям чи відкатом. [Джерело](<https://mathequalslove.net/angle-loop-puzzles/>)
4. **Scrin (スクリン, «Екран»)** (`pencil-logic/scrin`) — Undo ∞ / redo, +feature:trial-mode (шар припущень; у коді scrin.js клітинки спроби сірі). [Джерело](<https://www.janko.at/Raetsel/Scrin/index.htm>)
5. **Tenner Grid (Zehnergitter, Числобус)** · **Для першого прототипу** (`pencil-logic/tenner-grid`) — Колірні гіпотези: ходи одного кольору приймаються (F8) або стираються (F9) разом — аналог trial-режиму puzz.link. [Джерело](<https://www.janko.at/Raetsel/Zehnergitter/index.htm>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`undo-redo` — Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу».

## Непевне
—

## Чернетка картки
```yaml
- trial-mode: "🥉 Шар припущень: увійти / прийняти / відкинути ✍️ — Шар припущень: увійти / прийняти / відкинути."
```
