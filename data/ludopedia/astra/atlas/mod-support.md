---
id: mod-support
written: template
kind: new
name_ua: "Модулі й аддони на скриптовій мові"
zone: interface/settings
games: 6
coin: tin
coin_seen: {"tin": 1, "gold": 1}
---
# Модулі й аддони на скриптовій мові

## Суть
Модулі й аддони на скриптовій мові. Один описаний варіант — «Моди: правила в зовнішніх файлах». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що можна змінити в налаштуваннях | Модулі й аддони на скриптовій мові · Моди: правила в зовнішніх файлах · Mod-support: JSON-файли будівель (умови, апгрейди, ресурси, моделі), власні 3D-моделі | `roguelike/tales-of-maj-eyal` · `tactics/jagged-alliance-2` · `build-sim/urbek-city-builder` |

Для чернетки можна взяти вісь «що можна змінити в налаштуваннях».

## Приклади
1. **Tales of Maj'Eyal** (`roguelike/tales-of-maj-eyal`) — Mod-support: T-Engine 4 (C), модулі на Lua; аддони міняють графіку, інтерфейс, баланс і контент; рушій GPLv3. [Джерело](<https://en.wikipedia.org/wiki/Tales_of_Maj%27Eyal>)
2. **Jagged Alliance 2** (`tactics/jagged-alliance-2`) — Моди: правила в зовнішніх файлах. [Джерело](<https://en.wikipedia.org/wiki/Jagged_Alliance_2>)
3. **Urbek City Builder** (`build-sim/urbek-city-builder`) — Mod-support: JSON-файли будівель (умови, апгрейди, ресурси, моделі), власні 3D-моделі. [Джерело](<https://store.steampowered.com/app/1411740/Urbek_City_Builder/>)
4. **Warp Factory** (`program-robots/warp-factory`) — Mod-support: рівні спільноти через Steam Workshop — Lua-скрипти + бінарний start_save; редактор «для розробника» (консоль, текстові файли). [Джерело](<https://store.steampowered.com/app/1601860/Warp_Factory/>)
5. **Shotgun King: The Final Checkmate** · **Для першого прототипу** (`chess-abstract/shotgun-king`) — Mode-endless, Chase (орди фігур), Charnier (рейд королівства), Story; mod-support; localization (18 мов). [Джерело](<https://store.steampowered.com/app/1972440>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥇 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що можна змінити в налаштуваннях».

## Сусіди
`volume-control` — Повзунок чи кнопки «тихіше / голосніше» в налаштуваннях, і гучність справді змінюється ступенями, а не лише вмик/вимик, — ефекти й музика (за бажанням окремо).

## Непевне
—

## Чернетка картки
```yaml
- mod-support: "🌳 Модулі й аддони на скриптовій мові ✍️ — Модулі й аддони на скриптовій мові."
```
