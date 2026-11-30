---
id: one-clue-per-region
written: template
kind: new
name_ua: "Кожна ділянка містить рівно одну підказку"
zone: game-logic/constraints
games: 8
coin: wood
coin_seen: {"wood": 1}
---
# Кожна ділянка містить рівно одну підказку

## Суть
Кожна ділянка містить рівно одну підказку. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка властивість об’єднує групу клітин | рівно одне око · Обмеження: region_size(field_of_clue, n) — розмір поля дорівнює числу · У кожній області рівно одна клітинка з числом, і це число | `pencil-logic/deddoanguru` · `pencil-logic/inkwell-fields` · `pencil-logic/knossos` |

Для чернетки можна взяти вісь «яка властивість об’єднує групу клітин».

## Приклади
1. **Deddoanguru (Dead Angle, «Мертвий кут»)** (`pencil-logic/deddoanguru`) — У кожній області рівно одне «око» — клітинка з числом. [Джерело](<https://www.janko.at/Raetsel/Deddoanguru/index.htm>)
2. **Fields (Inkwell Games)** (`pencil-logic/inkwell-fields`) — Обмеження: region_size(field_of_clue, n) — розмір поля дорівнює числу. [Джерело](<https://daverupert.com/2025/11/inkwell-games/>)
3. **Knossos** (`pencil-logic/knossos`) — У кожній області рівно одна клітинка з числом, і це число — периметр області: скільки одиничних ребер іде по її межі. [Джерело](<https://www.janko.at/Raetsel/Knossos/index.htm>)
4. **Curve Data** (`pencil-logic/curve-data`) — Кожна фігура проходить рівно через одну клітинку-підказку, а в підказці намальовано схему фігури: де кінці, кути, розгалуження. [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000LJL>)
5. **Chained Block** · **Для першого прототипу** (`pencil-logic/chained-block`) — Прямокутна сітка без регіонів; підказки — числа й «?» у клітинках. [Джерело](<https://www.nikoli.co.jp/en/puzzles/chained-block/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`region-quota` — Рівно N обʼєктів у кожній зоні.

## Непевне
—

## Чернетка картки
```yaml
- one-clue-per-region: "☘️ Кожна ділянка містить рівно одну підказку ✍️ — Кожна ділянка містить рівно одну підказку."
```
