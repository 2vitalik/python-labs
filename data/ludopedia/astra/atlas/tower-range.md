---
id: tower-range
written: template
kind: catalog
name_ua: "Радіус/форма дії вежі"
zone: entities/combat
games: 39
coin: tin
coin_seen: {"bronze": 1}
---
# Радіус/форма дії вежі

## Суть
Радіус/форма дії вежі. Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | Радіус і вибір цілі · вежі лучників · Дальність — евклідова: ціль у радіусі range + getHitRadius (0.01) | `tower-lanes/fieldrunners` · `build-sim/kingdoms-and-castles` · `program-robots/terminal-correlation-one` |

У картці вже є `shape` (Форма зони).

## Приклади
1. **Fieldrunners** (`tower-lanes/fieldrunners`) — Вежа: радіус, вибір цілі (перший / найближчий / найслабший), cooldown. [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)
2. **Kingdoms and Castles** (`build-sim/kingdoms-and-castles`) — Оборона будується як «конструктор»: блоки замку можна класти будь-де, стіни й вежі формуються автоматично з того, як їх складено, а вежі лучників бʼють далі, коли вищі. [Джерело](<https://en.wikipedia.org/wiki/Kingdoms_and_Castles>)
3. **Terminal (Correlation One)** (`program-robots/terminal-correlation-one`) — Дальність — евклідова: ціль у радіусі range + getHitRadius (0.01). [Джерело](<https://github.com/correlation-one/C1GamesStarterKit>)
4. **Random Dice (+ Rush Royale)** (`tower-lanes/random-dice`) — Крапки = кількість снарядів, вибір цілі «передній на доріжці» (позиція по довжині шляху). [Джерело](<https://en.wikipedia.org/wiki/Rush_Royale>)
5. **Orcs Must Die!** · **Для першого прототипу** (`tower-lanes/orcs-must-die`) — Стіна стріл (arrow wall) — стріляє вздовж коридору перед собою. [Джерело](<https://en.wikipedia.org/wiki/Orcs_Must_Die!>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`tower-placement` — Вежа займає клітини, має вартість, часом формує лабіринт (Fieldrunners).

## Непевне
Каталог позначає цю картку як архівну.
