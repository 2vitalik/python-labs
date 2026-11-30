---
id: color-clear-special
written: template
kind: new
name_ua: "Спецблок стирає колір"
zone: entities/interact
games: 9
coin: wood
coin_seen: {"wood": 4}
---
# Спецблок стирає колір

## Суть
Спецблок стирає колір. Один описаний варіант — «Спецблок стирає всі блоки одного типу». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки клітин очищає одна дія | Спецблок стирає всі блоки одного типу · Спецблок стирає колір · Спецплитка знищує весь колір | `falling-match/cleopatra-fortune` · `falling-match/emeraldia` · `falling-match/columns` |

Для чернетки можна взяти вісь «скільки клітин очищає одна дія».

## Приклади
1. **Cleopatra Fortune** (`falling-match/cleopatra-fortune`) — Спецблок стирає всі блоки одного типу. [Джерело](<https://ja.wikipedia.org/wiki/クレオパトラフォーチュン>)
2. **Emeraldia** (`falling-match/emeraldia`) — Спецблок стирає колір. [Джерело](<https://ja.wikipedia.org/wiki/エメラルディア>)
3. **Columns (Колонки)** (`falling-match/columns`) — Спецплитка знищує весь колір. [Джерело](<https://en.wikipedia.org/wiki/Columns_(video_game)>)
4. **Mad Blocker Alpha** (`falling-match/mad-blocker-alpha`) — Clear_color — зникають усі блоки кольору, на який упав. [Джерело](<https://en.wikipedia.org/wiki/Mad_Blocker_Alpha>)
5. **Wario's Woods** · **Для першого прототипу** (`falling-match/warios-woods`) — Clear_color — усі монстри кольору діаманта зникають. [Джерело](<https://en.wikipedia.org/wiki/Wario%27s_Woods>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-match-clear` — Після кожного ходу гра шукає ряди з N однакових — по горизонталі, вертикалі, за потреби й діагоналі — і прибирає їх (Lines — 5 кульок, Dr.

## Непевне
—

## Чернетка картки
```yaml
- color-clear-special: "☘️ Спецблок стирає колір ✍️ — Спецблок стирає колір."
```
