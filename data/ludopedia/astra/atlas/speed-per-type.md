---
id: speed-per-type
written: template
kind: catalog
name_ua: "Швидкість за типом"
zone: entities/state
games: 58
coin: tin
coin_seen: {"tin": 1}
---
# Швидкість за типом

## Суть
Різний темп сутностей (тіки через раз). Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як тип сутності визначає частоту кроку | кожен корабель має свою швидкість у тіках-імпульсах · швидкі Fire Bug/Bee · піхота/човни/летючі | `tactics/star-fleet-battles` · `maze-arcade/motos` · `tower-lanes/hexguardian` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як тип сутності визначає частоту кроку».

## Приклади
1. **Star Fleet Battles** (`tactics/star-fleet-battles`) — Кожен корабель має свою швидкість у тіках-імпульсах. [Джерело](<https://en.wikipedia.org/wiki/Star_Fleet_Battles>)
2. **Motos** (`maze-arcade/motos`) — Fire Bug (1300) — великі червоні очі. [Джерело](<https://ja.wikipedia.org/wiki/モトス>)
3. **Hexguardian** (`tower-lanes/hexguardian`) — Окремі графи для піхоти (дороги), човнів (ріки) і летючих (прямо). [Джерело](<https://store.steampowered.com/app/2381740/Hexguardian/>)
4. **Hyper Chinese Chess (即时象棋：旧棋新弈, сянці в реальному часі)** (`chess-abstract/hyper-chinese-chess`) — Хід фігури триває в часі; швидкість залежить від типу (патчі: кінь +20 %, слон +100 %, радник −20 %). [Джерело](<https://store.steampowered.com/app/4059530/>)
5. **Mario & Wario** · **Для першого прототипу** (`grid-platformer/mario-and-wario`) — Character-select — вибір героя: Пітч / Маріо / Йоші (швидкість = складність). [Джерело](<https://www.mariowiki.com/Mario_%26_Wario>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`equipment-slots` — Лялька-слоти за типом предмета.

## Непевне
Каталог позначає цю картку як архівну.
