---
id: wildcard-clue
written: template
kind: new
name_ua: "Підказка \"?\" — будь-яке значення"
zone: game-logic/constraints
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Підказка "?" — будь-яке значення

## Суть
Підказка "?" — будь-яке значення. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які значення треба зіставити | кружок без числа, ≥ 1 · порожній кружок · Підказка "?" — будь-яке значення | `pencil-logic/ichimaga` · `pencil-logic/scrin` · `pencil-logic/araf` |

Для чернетки можна взяти вісь «які значення треба зіставити».

## Приклади
1. **Ichimaga (イチマガ)** (`pencil-logic/ichimaga`) — Кружок без числа — будь-яка кількість ліній, але ≥ 1 (Janko). [Джерело](<https://www.janko.at/Raetsel/Ichimaga/index.htm>)
2. **Scrin (スクリン, «Екран»)** (`pencil-logic/scrin`) — Порожній кружок — лежить у прямокутнику будь-якої площі. [Джерело](<https://www.janko.at/Raetsel/Scrin/index.htm>)
3. **Araf (相ダ部屋, Aidabeya)** (`pencil-logic/araf`) — Підказка "?" — будь-яке значення. [Джерело](<https://www.janko.at/Raetsel/Araf/index.htm>)
4. **Molekularis (Молекуляріс)** (`pencil-logic/molekularis`) — Дірка. [Джерело](<https://www.janko.at/Raetsel/Molekularis/index.htm>)
5. **Creek (クリーク)** · **Для першого прототипу** (`pencil-logic/creek`) — Чорні клітинки — можуть стояти поруч і утворювати будь-які групи. [Джерело](<https://www.janko.at/Raetsel/Creek/index.htm>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`one-clue-per-region` — Кожна ділянка містить рівно одну підказку.

## Непевне
—

## Чернетка картки
```yaml
- wildcard-clue: "☘️ Підказка \"?\" — будь-яке значення ✍️ — Підказка \"?\" — будь-яке значення."
```
