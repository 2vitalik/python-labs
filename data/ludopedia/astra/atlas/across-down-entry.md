---
id: across-down-entry
written: template
kind: new
name_ua: "Ввід по словах Across/Down з перемиканням"
zone: interface/input
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Ввід по словах Across/Down з перемиканням

## Суть
Ввід по словах Across/Down з перемиканням. Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | Стрілка біля означення задає початкову клітину відповіді й напрямок запису — праворуч або вниз. · Ввід по словах Across/Down з перемиканням · Стратегія: починати з 1-Across | `word-number/arrowword` · `word-number/cryptic-crossword` · `word-number/diagramless-crossword` |

Для чернетки можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **Arrowword (Сканворд)** (`word-number/arrowword`) — Стрілка біля означення задає початкову клітину відповіді й напрямок запису — праворуч або вниз. [Джерело](<https://en.wiktionary.org/wiki/arrowword>)
2. **Cryptic crossword (Криптичний кросворд)** (`word-number/cryptic-crossword`) — Модель сітки: номери з білих клітин, слова Across/Down, checked/unchecked. [Джерело](<https://en.wikipedia.org/wiki/Cryptic_crossword>)
3. **Diagramless crossword (Кросворд без сітки)** (`word-number/diagramless-crossword`) — Стратегія: починати з 1-Across (довжина відома), далі Down-слова за їхніми першими літерами, потім ранні Across, що перетинають 2–3 ряд. [Джерело](<https://content.puzzazz.com/how-to/diagramless-crosswords>)
4. **Tiled Words** (`word-number/tiled-words`) — Гравець перетягує плитки й обертає їх тапом, щоб у рядках і стовпцях прочитались відповіді на підказки Across/Down (у кожної — довжина слова). [Джерело](<https://tiledwords.com/how-to-play>)
5. **Cross-figure (Crossnumber)** · **Для першого прототипу** (`word-number/cross-figure`) — Модель: сітка → автоматичний пошук записів (горизонталь / вертикаль, номери в першій клітині) (той самий код, що для кросворду). [Джерело](<https://en.wikipedia.org/wiki/Cross-figure>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`path-trace-word` — Слово трасуванням по суміжних клітинах.

## Непевне
—

## Чернетка картки
```yaml
- across-down-entry: "🌳 Ввід по словах Across/Down з перемиканням ✍️ — Ввід по словах Across/Down з перемиканням."
```
