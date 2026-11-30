---
id: path-trace-word
written: template
kind: new
name_ua: "Слово трасуванням по суміжних клітинах"
zone: interface/input
games: 15
coin: bronze
coin_seen: {"bronze": 1}
---
# Слово трасуванням по суміжних клітинах

## Суть
Слово трасуванням по суміжних клітинах. Один описаний варіант — «слово шляхом по сусідах». Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | Слово трасуванням по суміжних клітинах · слово шляхом по сусідах · Word-challenge — оскарження слова за узгодженим словником | `word-number/nyt-connections` · `word-number/can-of-words` · `word-number/boggle` |

Для чернетки можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **NYT Connections (+ Strands)** (`word-number/nyt-connections`) — Strands: трасування слова по 8-суміжних клітинах без повтору клітини. [Джерело](<https://en.wikipedia.org/wiki/The_New_York_Times_Strands>)
2. **Can of Words** (`word-number/can-of-words`) — Розвʼязувач «усі слова в сітці»: DFS по сусідах із обрізанням за префіксом у trie (класика Boggle, основа «Total Words» і Word List). [Джерело](<https://werxzy.itch.io/can-of-words>)
3. **Boggle** (`word-number/boggle`) — Word-challenge — оскарження слова за узгодженим словником. [Джерело](<https://en.wikipedia.org/wiki/Boggle>)
4. **SpellTower** (`word-number/spelltower`) — Word-lookup: визначення слова (iOS — словник Merriam-Webster з 2017; Android-версія 2013 не мала lookup). [Джерело](<https://en.wikipedia.org/wiki/SpellTower>)
5. **Squaredle** · **Для першого прототипу** (`word-number/squaredle`) — Bonus Word of the Day — знайти — отримати безплатне розкриття слова. [Джерело](<https://squaredle.app>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`path-cut` — Намальований шлях можна вкоротити: повернення по ньому стирає хвіст, а перетин чужої лінії обриває її (Flow Free).

## Непевне
—

## Чернетка картки
```yaml
- path-trace-word: "🥉 Слово трасуванням по суміжних клітинах ✍️ — Слово трасуванням по суміжних клітинах."
```
